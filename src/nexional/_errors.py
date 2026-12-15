from __future__ import annotations

import email.utils
import time
from typing import Any, Dict, List, Optional

import httpx

__all__ = [
    "NexionalError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "PermissionDeniedError",
    "NotFoundError",
    "ConflictError",
    "UnprocessableEntityError",
    "RateLimitError",
    "InternalServerError",
    "APIConnectionError",
    "APITimeoutError",
    "WebhookVerificationError",
]


class NexionalError(Exception):
    """Clase base de todos los errores del SDK."""


class APIError(NexionalError):
    """La API respondió con un estado de error (4xx o 5xx)."""

    status_code: int
    code: str
    """Código estable del error, p. ej. ``contact.not_found``. Compara este, no ``message``."""
    category: str
    message: str
    retryable: bool
    fields: Optional[Dict[str, Any]]
    errors: List[Dict[str, Any]]
    request_id: Optional[str]
    """Identificador de la petición. Inclúyelo si escribes a soporte."""
    retry_after: Optional[float]
    """Segundos de ``Retry-After``, si la respuesta lo trae."""
    detail: Optional[Dict[str, Any]]
    response: httpx.Response

    def __init__(self, response: httpx.Response, detail: Optional[Dict[str, Any]], fallback: Optional[str] = None) -> None:
        status = response.status_code
        self.response = response
        self.status_code = status
        self.detail = detail
        d = detail or {}
        self.message = d.get("message") or fallback or f"Error HTTP {status}"
        self.code = d.get("code") or f"http.{status}"
        self.category = d.get("category") or ("internal" if status >= 500 else "unknown")
        retryable = d.get("retryable")
        self.retryable = bool(retryable) if retryable is not None else (status == 429 or status >= 500)
        self.fields = d.get("fields")
        self.errors = d.get("errors") or []
        self.request_id = d.get("request_id") or response.headers.get("x-request-id")
        self.retry_after = parse_retry_after(response.headers.get("retry-after"))
        super().__init__(f"{self.message} ({status} {self.code})")

    @staticmethod
    def from_response(response: httpx.Response) -> APIError:
        detail: Optional[Dict[str, Any]] = None
        fallback: Optional[str] = None
        try:
            parsed = response.json()
            if isinstance(parsed, dict) and isinstance(parsed.get("detail"), dict):
                detail = parsed["detail"]
            elif isinstance(parsed, dict) and isinstance(parsed.get("detail"), str):
                fallback = parsed["detail"]
        except ValueError:
            fallback = response.text[:500] or None
        status = response.status_code
        cls = _BY_STATUS.get(status) or (InternalServerError if status >= 500 else APIError)
        return cls(response, detail, fallback)


class BadRequestError(APIError):
    pass


class AuthenticationError(APIError):
    """Falta la API key o no es válida (revocada, caducada o mal copiada)."""


class PermissionDeniedError(APIError):
    """Falta un scope, el plan no incluye la API o la empresa no está operativa."""


class NotFoundError(APIError):
    pass


class ConflictError(APIError):
    """El estado cambió entretanto (versión, idempotencia en curso...)."""


class UnprocessableEntityError(APIError):
    """Entrada no válida. Mira ``fields`` y ``errors``."""


class RateLimitError(APIError):
    """Límite por minuto, cupo mensual o límite de las claves de prueba. Mira ``retry_after``."""


class InternalServerError(APIError):
    pass


class APIConnectionError(NexionalError):
    """No se pudo hablar con la API (DNS, red, TLS...)."""


class APITimeoutError(APIConnectionError):
    """La petición superó el tiempo de espera."""


class WebhookVerificationError(NexionalError):
    """La firma de un webhook no es válida o el evento es demasiado antiguo."""


_BY_STATUS = {
    400: BadRequestError,
    401: AuthenticationError,
    403: PermissionDeniedError,
    404: NotFoundError,
    409: ConflictError,
    422: UnprocessableEntityError,
    429: RateLimitError,
}


def parse_retry_after(value: Optional[str]) -> Optional[float]:
    if not value:
        return None
    try:
        return max(0.0, float(value))
    except ValueError:
        pass
    parsed = email.utils.parsedate_tz(value)
    if parsed is None:
        return None
    return max(0.0, email.utils.mktime_tz(parsed) - time.time())
