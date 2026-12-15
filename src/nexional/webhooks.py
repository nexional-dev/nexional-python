"""Verificación de los webhooks firmados de Nexional.

```python
from nexional import webhooks

event = webhooks.verify(request.body, request.headers, secret)
if event.type == "reservation.created":
    ...
```
"""

from __future__ import annotations

import hashlib
import hmac
import json
import time
from datetime import datetime
from typing import Any, Dict, List, Mapping, Optional, Tuple, Union

from pydantic import TypeAdapter, ValidationError

from ._errors import WebhookVerificationError
from ._generated.webhooks import *  # noqa: F403
from ._generated.webhooks import WebhookEvent
from ._models import NexionalModel

__all__ = ["verify", "sign", "signature_header", "UnknownWebhookEvent", "WebhookEvent", "DEFAULT_TOLERANCE"]

DEFAULT_TOLERANCE = 300
_adapter: TypeAdapter[Any] = TypeAdapter(WebhookEvent)


class UnknownWebhookEvent(NexionalModel):
    """Evento de un tipo que esta versión del SDK aún no conoce. Actualiza el SDK para tener sus tipos."""

    id: str
    type: str
    created_at: datetime
    api_version: str
    data: Dict[str, Any]


Payload = Union[bytes, bytearray, str]
Headers = Union[Mapping[str, Any], str, None]


def verify(
    payload: Payload,
    headers: Headers,
    secret: str,
    *,
    tolerance: int = DEFAULT_TOLERANCE,
    now: Optional[int] = None,
) -> Union[WebhookEvent, UnknownWebhookEvent]:
    """Comprueba ``Nexional-Signature`` y devuelve el evento parseado.

    Usa el cuerpo **crudo**, tal como llegó (sin parsear y volver a serializar).

    Args:
        payload: Cuerpo de la petición (bytes o texto).
        headers: Cabeceras de la petición o el valor de ``Nexional-Signature``.
        secret: Secreto del destino (Panel → Desarrolladores → Webhooks).
        tolerance: Diferencia máxima en segundos entre ``t`` y la hora actual (0 la desactiva).

    Raises:
        WebhookVerificationError: si falta la firma, no coincide o ``t`` está fuera de la tolerancia.
    """
    body = _to_bytes(payload)
    header = _signature_header(headers)
    if not header:
        raise WebhookVerificationError("Falta la cabecera Nexional-Signature.")
    if not secret:
        raise WebhookVerificationError("Falta el secreto del destino.")
    timestamp, signatures = _parse(header)
    current = int(time.time()) if now is None else now
    if tolerance > 0 and abs(current - timestamp) > tolerance:
        raise WebhookVerificationError("El evento está fuera de la ventana de tolerancia (posible repetición).")
    expected = sign(secret, timestamp, body)
    if not any(hmac.compare_digest(expected, candidate) for candidate in signatures):
        raise WebhookVerificationError("La firma no coincide. Revisa el secreto y usa el cuerpo sin modificar.")
    try:
        data = json.loads(body)
    except ValueError as exc:
        raise WebhookVerificationError("El cuerpo no es JSON válido.") from exc
    try:
        return _adapter.validate_python(data)  # type: ignore[no-any-return]
    except ValidationError:
        return UnknownWebhookEvent.model_validate(data)


def sign(secret: str, timestamp: int, payload: Payload) -> str:
    """``v1`` = HMAC-SHA256(secreto, ``"<t>.<cuerpo>"``) en hexadecimal."""
    return hmac.new(secret.encode(), f"{timestamp}.".encode() + _to_bytes(payload), hashlib.sha256).hexdigest()


def signature_header(secret: str, payload: Payload, timestamp: Optional[int] = None) -> str:
    """Construye un valor de ``Nexional-Signature`` (para probar tu receptor)."""
    t = int(time.time()) if timestamp is None else timestamp
    return f"t={t},v1={sign(secret, t, payload)}"


def _parse(header: str) -> Tuple[int, List[str]]:
    timestamp: Optional[int] = None
    signatures: List[str] = []
    for part in header.split(","):
        key, _, value = part.strip().partition("=")
        if key == "t" and value.isdigit():
            timestamp = int(value)
        elif key == "v1" and value:
            signatures.append(value.lower())
    if timestamp is None or not signatures:
        raise WebhookVerificationError("Cabecera Nexional-Signature mal formada; se esperaba t=<unix>,v1=<hex>.")
    return timestamp, signatures


def _signature_header(headers: Headers) -> Optional[str]:
    if headers is None:
        return None
    if isinstance(headers, str):
        return headers
    getter = getattr(headers, "get", None)
    if getter is not None:
        value = getter("Nexional-Signature") or getter("nexional-signature")
        if value:
            return str(value[0] if isinstance(value, (list, tuple)) else value)
    for key, value in headers.items():
        if str(key).lower() == "nexional-signature":
            return str(value[0] if isinstance(value, (list, tuple)) else value)
    return None


def _to_bytes(payload: Payload) -> bytes:
    if isinstance(payload, str):
        return payload.encode("utf-8")
    return bytes(payload)
