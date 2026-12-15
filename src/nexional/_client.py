from __future__ import annotations

import os
from types import TracebackType
from typing import Mapping, Optional, Type

import httpx

from ._base import AsyncAPI, SyncAPI
from ._errors import NexionalError
from ._generated.client import AsyncOperations, SyncOperations
from ._generated.meta import DEFAULT_BASE_URL

__all__ = ["Nexional", "AsyncNexional"]

DEFAULT_TIMEOUT = 60.0
DEFAULT_MAX_RETRIES = 2


def _settings(api_key: Optional[str], base_url: Optional[str]) -> tuple[str, str]:
    key = api_key or os.environ.get("NEXIONAL_API_KEY", "").strip()
    if not key:
        raise NexionalError("Falta la API key. Pásala como Nexional(api_key=...) o define NEXIONAL_API_KEY. Créala en el Panel → Desarrolladores.")
    url = base_url or os.environ.get("NEXIONAL_BASE_URL", "").strip() or DEFAULT_BASE_URL
    return key, url


class Nexional(SyncOperations):
    """Cliente síncrono de la API REST de Nexional.

    ```python
    from nexional import Nexional

    client = Nexional()  # lee NEXIONAL_API_KEY
    page = client.list_contacts(limit=10)
    ```

    Args:
        api_key: ``nxk_live_...``, ``nxk_test_...`` o un token OAuth. Por defecto, ``NEXIONAL_API_KEY``.
        base_url: Por defecto, ``NEXIONAL_BASE_URL`` o ``https://api.nexional.com/v1``.
        timeout: Segundos por intento.
        max_retries: Reintentos automáticos (429, 503, errores de red en peticiones seguras).
        default_headers: Cabeceras que se envían en todas las peticiones.
        http_client: ``httpx.Client`` propio (proxies, pruebas).
    """

    def __init__(
        self,
        *,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Optional[Mapping[str, str]] = None,
        http_client: Optional[httpx.Client] = None,
    ) -> None:
        key, url = _settings(api_key, base_url)
        self._owns_http = http_client is None
        self._api = SyncAPI(
            http_client=http_client or httpx.Client(),
            api_key=key,
            base_url=url,
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
        )

    @property
    def base_url(self) -> str:
        return self._api.base_url

    @property
    def is_test_mode(self) -> bool:
        """``True`` con una clave ``nxk_test_``: trabajas contra la empresa de demo."""
        return self._api.api_key.startswith("nxk_test_")

    def close(self) -> None:
        if self._owns_http:
            self._api.http.close()

    def __enter__(self) -> Nexional:
        return self

    def __exit__(self, exc_type: Optional[Type[BaseException]], exc: Optional[BaseException], tb: Optional[TracebackType]) -> None:
        self.close()


class AsyncNexional(AsyncOperations):
    """Cliente asíncrono de la API REST de Nexional. Mismos argumentos que :class:`Nexional`.

    ```python
    async with AsyncNexional() as client:
        async for contact in client.list_contacts(tag="vip"):
            print(contact.name)
    ```
    """

    def __init__(
        self,
        *,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Optional[Mapping[str, str]] = None,
        http_client: Optional[httpx.AsyncClient] = None,
    ) -> None:
        key, url = _settings(api_key, base_url)
        self._owns_http = http_client is None
        self._api = AsyncAPI(
            http_client=http_client or httpx.AsyncClient(),
            api_key=key,
            base_url=url,
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
        )

    @property
    def base_url(self) -> str:
        return self._api.base_url

    @property
    def is_test_mode(self) -> bool:
        return self._api.api_key.startswith("nxk_test_")

    async def close(self) -> None:
        if self._owns_http:
            await self._api.http.aclose()

    async def __aenter__(self) -> AsyncNexional:
        return self

    async def __aexit__(self, exc_type: Optional[Type[BaseException]], exc: Optional[BaseException], tb: Optional[TracebackType]) -> None:
        await self.close()
