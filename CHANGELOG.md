# Changelog

## 0.1.0

- First release: all 51 operations of REST API v1, with a sync (`Nexional`) and an async (`AsyncNexional`) client.
- Pydantic models generated from the OpenAPI spec that tolerate new fields.
- Retries that honour `Retry-After`, automatic `Idempotency-Key` on creates, and iterable pagination.
- Typed errors per HTTP status with `code`, `fields` and `request_id`.
- `webhooks.verify` with models for the 14 webhook events.
