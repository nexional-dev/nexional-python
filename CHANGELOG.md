# Changelog

## 0.3.1

- Clearer descriptions for the contact and booking filters and other operations in the generated client. No API changes.

## 0.3.0

- Read module statistics for a date range with the optional `date_from` and `date_to` parameters.

## 0.2.0

- List supplier invoices and leads linked to a contact, and update lead status.
- Open, comment on, and update the status of incidents, and add text to the knowledge base.
- Add webhook types for quote readiness, CRM opportunity changes, and workflow run outcomes.

## 0.1.0

- First release: all 51 operations of REST API v1, with a sync (`Nexional`) and an async (`AsyncNexional`) client.
- Pydantic models generated from the OpenAPI spec that tolerate new fields.
- Retries that honour `Retry-After`, automatic `Idempotency-Key` on creates, and iterable pagination.
- Typed errors per HTTP status with `code`, `fields` and `request_id`.
- `webhooks.verify` with models for the 14 webhook events.
