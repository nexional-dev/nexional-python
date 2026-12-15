# Nexional Python SDK

[![PyPI](https://img.shields.io/pypi/v/nexional)](https://pypi.org/project/nexional/)
[![CI](https://github.com/nexional-dev/nexional-python/actions/workflows/ci.yml/badge.svg)](https://github.com/nexional-dev/nexional-python/actions/workflows/ci.yml)

The official Python SDK for the [Nexional REST API](https://api.nexional.com/v1/openapi.json): contacts,
inbox (WhatsApp, Instagram, Messenger, Telegram, email, webchat), bookings, CRM, quotes, marketing,
workflows and signed webhooks. It has a sync and an async client, fully typed Pydantic models, and
automatic retries, pagination and idempotency. Python 3.10+.

```bash
pip install nexional
```

## Getting started

Create an API key in the Dashboard under **Empresa → Desarrolladores** (Business → Developers). An
`nxk_test_...` key works against a demo business, so no real data is touched.

```python
from nexional import Nexional

client = Nexional()  # reads NEXIONAL_API_KEY

contact = client.create_contact(name="Ana Pérez", email="ana@example.com", tags=["web"])

conversations = client.list_conversations(contact_id=contact.id, limit=1)
if conversations.items:
    client.send_message(conversations.items[0].id, text="Hi Ana! Your appointment for tomorrow is confirmed.")
```

Every method is the `operationId` from the [OpenAPI spec](https://api.nexional.com/v1/openapi.json) in
snake_case (`list_contacts`, `create_reservation`, `schedule_post`...). Path IDs are positional
arguments; filters and body fields are keyword arguments. An argument you leave out is not sent.
Passing `None` sends `null`, which is how you clear a field in the `update_*` methods.

> The API's human-readable texts (error `message`, field descriptions) are in Spanish. Compare the
> stable `code` values, never the messages.

### Async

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

## Pagination

List methods return the first page. Iterating over the result walks through every item and fetches the
next pages as needed.

```python
page = client.list_contacts(limit=50)
print(len(page.items), page.next_cursor)

for contact in client.list_contacts(tag="vip"):
    print(contact.name)

for page in client.list_contacts().iter_pages():
    ...
```

## Errors

```python
from nexional import APIError, RateLimitError, UnprocessableEntityError

try:
    client.create_reservation(service_id=service_id, contact_id=contact_id, start_at="2026-12-20T10:00:00+01:00")
except UnprocessableEntityError as e:
    print(e.fields)
except RateLimitError as e:
    print(f"Retry in {e.retry_after} s")
except APIError as e:
    print(e.status_code, e.code, e.request_id)
```

| Class | HTTP |
|---|---|
| `AuthenticationError` | 401: the key is missing or invalid |
| `PermissionDeniedError` | 403: a scope is missing, the plan doesn't include it or the business isn't active |
| `NotFoundError` | 404 |
| `ConflictError` | 409: the resource changed in the meantime |
| `UnprocessableEntityError` | 422: invalid input (`fields`, `errors`) |
| `RateLimitError` | 429: per-minute limit, monthly quota or test-key limit (`retry_after`) |
| `InternalServerError` | 5xx |
| `APIConnectionError` / `APITimeoutError` | network or timeout |

## Retries and idempotency

- The SDK retries twice, with exponential backoff and honouring `Retry-After`, in these cases:
  - a 429 or a 503;
  - a network error or a 5xx on a safe request: a read, or a create sent with an `Idempotency-Key`.
- If `Retry-After` is longer than 60 s (for example, when the monthly quota is used up), it doesn't wait:
  it raises the error.
- Creates send a generated `Idempotency-Key` and keep it across retries, so a retry never creates a
  duplicate. To also deduplicate across processes, pass your own key:

```python
client.send_message(conversation_id, text="Hi", idempotency_key=f"order-{order_id}")
```

Client options: `api_key`, `base_url` (or `NEXIONAL_BASE_URL`), `timeout` (seconds, 60 by default),
`max_retries`, `default_headers` and `http_client`. Each method also accepts
`request_options={"timeout": ..., "max_retries": ..., "headers": {...}}`.

## Webhooks

Verify the `Nexional-Signature` header using the **raw** body and the endpoint's secret:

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

Delivery is at least once: deduplicate on `event.id` (the `Nexional-Event-Id` header). If an event type
arrives that this version doesn't know yet, you get a `webhooks.UnknownWebhookEvent` instead of an error.

## Versioning

The SDK follows SemVer and is generated from the public OpenAPI spec (`openapi/openapi-v1.json`). Method
names only change in a major version.

## Development

```bash
python -m venv .venv && .venv/bin/pip install -e ".[dev]"
python scripts/sync_spec.py   # fetch the published OpenAPI and regenerate src/nexional/_generated
python scripts/check.py       # generate, ruff, mypy, pytest, build and test the wheel
```

Don't edit `src/nexional/_generated/` by hand. The handwritten core lives in `_base.py` (HTTP and
retries), `_pagination.py`, `_errors.py` and `webhooks.py`. When the API's spec changes, a pull request
with the regenerated code opens here automatically.

## License

MIT
