# Nexional SDK para Python

[![PyPI](https://img.shields.io/pypi/v/nexional)](https://pypi.org/project/nexional/)
[![CI](https://github.com/nexional-dev/nexional-python/actions/workflows/ci.yml/badge.svg)](https://github.com/nexional-dev/nexional-python/actions/workflows/ci.yml)

SDK oficial de la [API REST de Nexional](https://api.nexional.com/v1/openapi.json): contactos, Bandeja
(WhatsApp, Instagram, Messenger, Telegram, email, webchat), reservas, CRM, presupuestos, marketing,
flujos y webhooks firmados. Incluye un cliente síncrono y otro asíncrono, modelos Pydantic con tipos
completos, reintentos, paginación e idempotencia automáticas. Python 3.10+.

```bash
pip install nexional
```

## Primeros pasos

Crea una API key en el Panel (**Empresa → Desarrolladores**). Con una clave `nxk_test_...` trabajas
contra una empresa de demo, sin tocar datos reales.

```python
from nexional import Nexional

client = Nexional()  # lee NEXIONAL_API_KEY

contact = client.create_contact(name="Ana Pérez", email="ana@example.com", tags=["web"])

conversations = client.list_conversations(contact_id=contact.id, limit=1)
if conversations.items:
    client.send_message(conversations.items[0].id, text="¡Hola, Ana! Te confirmamos la cita de mañana.")
```

Cada método es el `operationId` del [OpenAPI](https://api.nexional.com/v1/openapi.json) en snake_case
(`list_contacts`, `create_reservation`, `schedule_post`...). Los identificadores de ruta van como
argumentos posicionales; los filtros y los campos del cuerpo, como argumentos con nombre. Si omites un
argumento, no se envía. Si pasas `None`, se envía `null`, y así se borra un campo en los `update_*`.

### Asíncrono

```python
import asyncio
from nexional import AsyncNexional

async def main() -> None:
    async with AsyncNexional() as client:
        contact = await client.get_contact("...")
        async for c in client.list_contacts(tag="vip"):
            print(c.name)

asyncio.run(main())
```

## Paginación

Los listados devuelven la primera página. Si iteras el resultado, recorres todos los elementos y el SDK
pide las páginas siguientes cuando hacen falta.

```python
page = client.list_contacts(limit=50)
print(len(page.items), page.next_cursor)

for contact in client.list_contacts(tag="vip"):
    print(contact.name)

for page in client.list_contacts().iter_pages():
    ...
```

## Errores

```python
from nexional import APIError, RateLimitError, UnprocessableEntityError

try:
    client.create_reservation(service_id=service_id, contact_id=contact_id, start_at="2026-12-20T10:00:00+01:00")
except UnprocessableEntityError as e:
    print(e.fields)
except RateLimitError as e:
    print(f"Reintenta en {e.retry_after} s")
except APIError as e:
    print(e.status_code, e.code, e.request_id)
```

| Clase | HTTP |
|---|---|
| `AuthenticationError` | 401: falta la key o no es válida |
| `PermissionDeniedError` | 403: falta un scope, el plan no lo incluye o la empresa no está operativa |
| `NotFoundError` | 404 |
| `ConflictError` | 409: el recurso cambió entretanto |
| `UnprocessableEntityError` | 422: entrada no válida (`fields`, `errors`) |
| `RateLimitError` | 429: límite por minuto, cupo mensual o límite de pruebas (`retry_after`) |
| `InternalServerError` | 5xx |
| `APIConnectionError` / `APITimeoutError` | red o tiempo de espera |

## Reintentos e idempotencia

- El SDK reintenta 2 veces, con espera exponencial y respetando `Retry-After`, en estos casos:
  - un 429 o un 503;
  - un error de red o un 5xx en una petición segura: una lectura o una alta con `Idempotency-Key`.
- Si el `Retry-After` supera los 60 s (por ejemplo, con el cupo mensual agotado), no espera: lanza el error.
- Las altas envían una `Idempotency-Key` generada y la mantienen en los reintentos, así que un reintento
  nunca duplica nada. Para deduplicar también entre procesos, pasa tu propia clave:

```python
client.send_message(conversation_id, text="Hola", idempotency_key=f"pedido-{order_id}")
```

Opciones del cliente: `api_key`, `base_url` (o `NEXIONAL_BASE_URL`), `timeout` (segundos, por defecto 60),
`max_retries`, `default_headers` y `http_client`. Cada método acepta además
`request_options={"timeout": ..., "max_retries": ..., "headers": {...}}`.

## Webhooks

Verifica la firma `Nexional-Signature` con el cuerpo **crudo** y el secreto del destino:

```python
import os

from flask import Flask, request
from nexional import WebhookVerificationError, webhooks
from nexional.types import ReservationCreatedEvent

app = Flask(__name__)

@app.post("/webhooks/nexional")
def nexional_webhook():
    try:
        event = webhooks.verify(request.get_data(), request.headers, os.environ["NEXIONAL_WEBHOOK_SECRET"])
    except WebhookVerificationError:
        return "", 400
    if isinstance(event, ReservationCreatedEvent):
        print(event.data.reservation)
    return "", 204
```

La entrega es "al menos una vez": deduplica por `event.id` (cabecera `Nexional-Event-Id`). Si llega un
tipo que esta versión aún no conoce, recibes un `webhooks.UnknownWebhookEvent` en lugar de un error.

## Versionado

El SDK sigue SemVer y se genera desde el OpenAPI público (`openapi/openapi-v1.json`). Ningún nombre de
método cambia sin una versión mayor.

## Desarrollo

```bash
python -m venv .venv && .venv/bin/pip install -e ".[dev]"
python scripts/sync_spec.py   # trae el OpenAPI publicado y regenera src/nexional/_generated
python scripts/check.py       # genera, ruff, mypy, pytest, build y prueba la wheel
```

No edites `src/nexional/_generated/` a mano. El núcleo escrito a mano está en `_base.py` (HTTP y
reintentos), `_pagination.py`, `_errors.py` y `webhooks.py`.

## Licencia

MIT
