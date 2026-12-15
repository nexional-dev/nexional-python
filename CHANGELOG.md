# Changelog

## 0.1.0

- Primera versión: las 51 operaciones de la API REST v1, con clientes síncrono (`Nexional`) y asíncrono (`AsyncNexional`).
- Modelos Pydantic generados desde el OpenAPI, con tolerancia a campos nuevos.
- Reintentos con `Retry-After`, `Idempotency-Key` automática en las altas y paginación iterable.
- Errores tipados por código HTTP con `code`, `fields` y `request_id`.
- `webhooks.verify` con modelos de los 14 eventos.
