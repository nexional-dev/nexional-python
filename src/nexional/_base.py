from __future__ import annotations

import asyncio
import json
import random
import time
import uuid
from datetime import date, datetime
from typing import Any, Dict, Mapping, Optional, Type, TypeVar

import httpx
from pydantic import BaseModel, TypeAdapter

from ._errors import APIConnectionError, APIError, APITimeoutError
from ._pagination import AsyncPageRequest, PageSpec, SyncPage
from ._types import NotGiven, RequestOptions
from ._version import __version__

T = TypeVar("T")
I = TypeVar("I")  # noqa: E741

#: No esperamos más de esto por un ``Retry-After``: más allá (cupo mensual, límite diario) se devuelve el error.
MAX_RETRY_AFTER_SECONDS = 60.0
SAFE_METHODS = frozenset({"GET", "HEAD", "OPTIONS"})

_adapters: Dict[Any, TypeAdapter[Any]] = {}


def _parse(cast_to: Any, data: Any) -> Any:
    if cast_to is type(None):
        return None
    adapter = _adapters.get(cast_to)
    if adapter is None:
        adapter = _adapters[cast_to] = TypeAdapter(cast_to)
    return adapter.validate_python(data)


def _clean(data: Optional[Mapping[str, Any]]) -> Optional[Dict[str, Any]]:
    if data is None:
        return None
    return {k: _jsonable(v) for k, v in data.items() if not isinstance(v, NotGiven)}


def _jsonable(value: Any) -> Any:
    if isinstance(value, BaseModel):
        return value.model_dump(mode="json", by_alias=True, exclude_unset=True)
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, dict):
        return {k: _jsonable(v) for k, v in value.items() if not isinstance(v, NotGiven)}
    if isinstance(value, (list, tuple)):
        return [_jsonable(v) for v in value]
    return value


def _query(data: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for key, value in (data or {}).items():
        if value is None:
            continue
        if isinstance(value, bool):
            value = "true" if value else "false"
        out[key] = value
    return out


def _backoff(attempt: int) -> float:
    return min(0.5 * 2.0**attempt, 8.0) * (0.75 + random.random() * 0.25)


def _retry_delay(error: APIError, safe: bool) -> Optional[float]:
    """Segundos a esperar antes de reintentar, o ``None`` si no se debe reintentar."""
    if error.detail is not None and error.detail.get("retryable") is False:
        return None
    wait = error.retry_after
    if wait is not None and wait > MAX_RETRY_AFTER_SECONDS:
        return None
    status = error.status_code
    retriable = (
        status == 429  # límite: la petición no se ejecutó
        or status == 503  # API desactivada o dependencia caída: no se escribió nada
        or (status == 409 and error.code == "developers.idempotency_in_progress")
        or (safe and (status == 408 or status >= 500))
    )
    if not retriable:
        return None
    return wait if wait is not None else -1.0  # -1: usa el backoff exponencial


class _Prepared:
    def __init__(
        self,
        base: _BaseAPI,
        method: str,
        path: str,
        query: Optional[Mapping[str, Any]],
        body: Optional[Mapping[str, Any]],
        idempotent: bool,
        idempotency_key: Optional[str],
        options: Optional[RequestOptions],
    ) -> None:
        options = options or {}
        key = idempotency_key or (str(uuid.uuid4()) if idempotent else None)
        self.method = method
        self.url = base.base_url.rstrip("/") + path
        self.params = _query(_clean(query))
        self.safe = method in SAFE_METHODS or key is not None
        self.max_retries = options.get("max_retries", base.max_retries)
        self.timeout = options.get("timeout", base.timeout)
        self.headers = {**base.default_headers(), **options.get("headers", {})}
        if key is not None:
            self.headers["Idempotency-Key"] = key
        cleaned = _clean(body)
        self.content: Optional[bytes] = None
        if body is not None:
            self.content = json.dumps(cleaned, ensure_ascii=False).encode("utf-8")
            self.headers["Content-Type"] = "application/json"

    def headers_for(self, attempt: int) -> Dict[str, str]:
        if attempt == 0:
            return self.headers
        return {**self.headers, "X-Nexional-Retry-Count": str(attempt)}


class _BaseAPI:
    def __init__(self, *, api_key: str, base_url: str, timeout: float, max_retries: int, default_headers: Optional[Mapping[str, str]]) -> None:
        self.api_key = api_key
        self.base_url = base_url
        self.timeout = timeout
        self.max_retries = max_retries
        self._default_headers = dict(default_headers or {})

    def default_headers(self) -> Dict[str, str]:
        return {
            "Accept": "application/json",
            "Authorization": f"Bearer {self.api_key}",
            "User-Agent": f"nexional-python/{__version__}",
            "X-Nexional-Client": f"nexional-python/{__version__}",
            **self._default_headers,
        }


def _decode(response: httpx.Response, cast_to: Any) -> Any:
    if response.status_code == 204 or not response.content:
        return None
    return _parse(cast_to, response.json())


class SyncAPI(_BaseAPI):
    def __init__(self, *, http_client: httpx.Client, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.http = http_client

    def request(
        self,
        method: str,
        path: str,
        cast_to: Type[T],
        *,
        query: Optional[Mapping[str, Any]] = None,
        body: Optional[Mapping[str, Any]] = None,
        idempotent: bool = False,
        idempotency_key: Optional[str] = None,
        options: Optional[RequestOptions] = None,
    ) -> T:
        req = _Prepared(self, method, path, query, body, idempotent, idempotency_key, options)
        attempt = 0
        while True:
            try:
                response = self.http.request(req.method, req.url, params=req.params, content=req.content, headers=req.headers_for(attempt), timeout=req.timeout)
            except httpx.TimeoutException as exc:
                if attempt < req.max_retries and req.safe:
                    time.sleep(_backoff(attempt))
                    attempt += 1
                    continue
                raise APITimeoutError(f"La petición superó {req.timeout} s.") from exc
            except httpx.TransportError as exc:
                if attempt < req.max_retries and req.safe:
                    time.sleep(_backoff(attempt))
                    attempt += 1
                    continue
                raise APIConnectionError(f"No se pudo conectar con la API de Nexional: {exc}") from exc
            if response.is_success:
                return _decode(response, cast_to)  # type: ignore[no-any-return]
            error = APIError.from_response(response)
            delay = _retry_delay(error, req.safe) if attempt < req.max_retries else None
            if delay is None:
                raise error
            time.sleep(delay if delay >= 0 else _backoff(attempt))
            attempt += 1

    def page(
        self,
        method: str,
        path: str,
        cast_to: Type[T],
        spec: PageSpec,
        *,
        query: Optional[Mapping[str, Any]] = None,
        body: Optional[Mapping[str, Any]] = None,
        idempotent: bool = False,
        idempotency_key: Optional[str] = None,
        options: Optional[RequestOptions] = None,
    ) -> SyncPage[Any, T]:
        base_query = dict(query or {})

        def fetch(q: Mapping[str, Any]) -> T:
            return self.request(method, path, cast_to, query=q, options=options)

        return SyncPage(fetch(base_query), fetch, base_query, spec)


class AsyncAPI(_BaseAPI):
    def __init__(self, *, http_client: httpx.AsyncClient, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.http = http_client

    async def request(
        self,
        method: str,
        path: str,
        cast_to: Type[T],
        *,
        query: Optional[Mapping[str, Any]] = None,
        body: Optional[Mapping[str, Any]] = None,
        idempotent: bool = False,
        idempotency_key: Optional[str] = None,
        options: Optional[RequestOptions] = None,
    ) -> T:
        req = _Prepared(self, method, path, query, body, idempotent, idempotency_key, options)
        attempt = 0
        while True:
            try:
                response = await self.http.request(req.method, req.url, params=req.params, content=req.content, headers=req.headers_for(attempt), timeout=req.timeout)
            except httpx.TimeoutException as exc:
                if attempt < req.max_retries and req.safe:
                    await asyncio.sleep(_backoff(attempt))
                    attempt += 1
                    continue
                raise APITimeoutError(f"La petición superó {req.timeout} s.") from exc
            except httpx.TransportError as exc:
                if attempt < req.max_retries and req.safe:
                    await asyncio.sleep(_backoff(attempt))
                    attempt += 1
                    continue
                raise APIConnectionError(f"No se pudo conectar con la API de Nexional: {exc}") from exc
            if response.is_success:
                return _decode(response, cast_to)  # type: ignore[no-any-return]
            error = APIError.from_response(response)
            delay = _retry_delay(error, req.safe) if attempt < req.max_retries else None
            if delay is None:
                raise error
            await asyncio.sleep(delay if delay >= 0 else _backoff(attempt))
            attempt += 1

    def page_async(
        self,
        method: str,
        path: str,
        cast_to: Type[T],
        spec: PageSpec,
        *,
        query: Optional[Mapping[str, Any]] = None,
        body: Optional[Mapping[str, Any]] = None,
        idempotent: bool = False,
        idempotency_key: Optional[str] = None,
        options: Optional[RequestOptions] = None,
    ) -> AsyncPageRequest[Any, T]:
        base_query = dict(query or {})

        async def fetch(q: Mapping[str, Any]) -> T:
            return await self.request(method, path, cast_to, query=q, options=options)

        return AsyncPageRequest(fetch, base_query, spec)
