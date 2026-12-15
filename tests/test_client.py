from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any, Callable, Dict, List, Optional, Union

import httpx
import pytest

import nexional._base as base
from nexional import (
    NOT_GIVEN,
    APIConnectionError,
    AsyncNexional,
    AuthenticationError,
    ConflictError,
    InternalServerError,
    Nexional,
    NexionalError,
    RateLimitError,
    UnprocessableEntityError,
    WebhookVerificationError,
    webhooks,
)
from nexional.types import ContactOut, ReservationCreatedEvent

CONTACT = {
    "id": "c1",
    "name": "Ana",
    "email": None,
    "phone": None,
    "external_ref": None,
    "status": "active",
    "tags": [],
    "created_at": "2026-01-01T00:00:00Z",
    "updated_at": "2026-01-01T00:00:00Z",
}

RESERVATION = {
    "id": "r1",
    "status": "confirmed",
    "start_at": "2026-12-20T10:00:00Z",
    "end_at": "2026-12-20T11:00:00Z",
    "party_size": None,
    "customer_name": None,
    "customer_notes": None,
    "service_id": "s",
    "contact_id": "c",
    "conversation_id": None,
    "source": "api",
    "created_at": "2026-01-01T00:00:00Z",
    "updated_at": "2026-01-01T00:00:00Z",
}
SENT = {"id": "m1", "conversation_id": "conv1", "channel": "whatsapp", "status": "sent"}

Reply = Union[httpx.Response, Exception, Callable[[httpx.Request], httpx.Response]]


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch: pytest.MonkeyPatch) -> None:
    async def asleep(_: float) -> None:
        return None

    monkeypatch.setattr(base.time, "sleep", lambda _: None)
    monkeypatch.setattr(base.asyncio, "sleep", asleep)


class Recorder:
    def __init__(self, replies: List[Reply]) -> None:
        self.replies = list(replies)
        self.requests: List[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply(request) if callable(reply) else reply

    def body(self, i: int) -> Any:
        return json.loads(self.requests[i].content)


def ok(status: int, body: Any, headers: Optional[Dict[str, str]] = None) -> httpx.Response:
    return httpx.Response(status, json=body, headers=headers)


def err(status: int, code: str, headers: Optional[Dict[str, str]] = None, **extra: Any) -> httpx.Response:
    return ok(status, {"detail": {"code": code, "category": "x", "message": f"msg {code}", "request_id": "req_1", **extra}}, headers)


def client(rec: Recorder, **kw: Any) -> Nexional:
    return Nexional(api_key="nxk_test_a_b", base_url="https://api.test/v1", http_client=httpx.Client(transport=httpx.MockTransport(rec)), **kw)


def aclient(rec: Recorder, **kw: Any) -> AsyncNexional:
    return AsyncNexional(api_key="nxk_test_a_b", base_url="https://api.test/v1", http_client=httpx.AsyncClient(transport=httpx.MockTransport(rec)), **kw)


# ---- configuración ----


def test_requires_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("NEXIONAL_API_KEY", raising=False)
    with pytest.raises(NexionalError):
        Nexional()


def test_reads_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("NEXIONAL_API_KEY", "nxk_live_x_y")
    monkeypatch.delenv("NEXIONAL_BASE_URL", raising=False)
    c = Nexional()
    assert c.base_url == "https://api.nexional.com/v1"
    assert not c.is_test_mode


# ---- peticiones ----


def test_auth_query_body_and_models() -> None:
    rec = Recorder([ok(200, {"data": [CONTACT], "next_cursor": None}), ok(201, CONTACT)])
    c = client(rec)
    assert c.is_test_mode
    page = c.list_contacts(limit=10, search="ana", tag=None)
    contact = c.create_contact(name="Ana", email=None)

    r0 = rec.requests[0]
    assert r0.url.path == "/v1/contacts"
    assert list(r0.url.params.multi_items()) == [("limit", "10"), ("search", "ana")]
    assert r0.headers["authorization"] == "Bearer nxk_test_a_b"
    assert "idempotency-key" not in r0.headers
    assert isinstance(page.items[0], ContactOut)
    assert page.items[0].created_at == datetime(2026, 1, 1, tzinfo=timezone.utc)
    assert page.next_cursor is None  # delega en el modelo

    assert rec.requests[1].method == "POST"
    assert rec.body(1) == {"name": "Ana", "email": None}  # None se envía; NOT_GIVEN no
    assert len(rec.requests[1].headers["idempotency-key"]) == 36
    assert isinstance(contact, ContactOut) and contact.name == "Ana"


def test_path_params_are_encoded() -> None:
    rec = Recorder([ok(200, CONTACT)])
    client(rec).get_contact("a/b")
    assert rec.requests[0].url.raw_path == b"/v1/contacts/a%2Fb"


def test_datetimes_and_nested_models_serialize() -> None:
    rec = Recorder([ok(201, RESERVATION)])
    client(rec).create_reservation(service_id="s", contact_id="c", start_at=datetime(2026, 12, 20, 10, tzinfo=timezone.utc))
    assert rec.body(0)["start_at"] == "2026-12-20T10:00:00+00:00"


def test_own_idempotency_key_survives_retries() -> None:
    rec = Recorder([err(503, "developers.api_unavailable"), ok(201, SENT)])
    client(rec).send_message("conv1", text="hola", idempotency_key="mi-clave")
    assert [r.headers["idempotency-key"] for r in rec.requests] == ["mi-clave", "mi-clave"]
    assert rec.requests[1].headers["x-nexional-retry-count"] == "1"


def test_not_given_is_falsy_singleton() -> None:
    assert not NOT_GIVEN and repr(NOT_GIVEN) == "NOT_GIVEN"


# ---- errores y reintentos ----


def test_typed_error() -> None:
    rec = Recorder([err(401, "developers.invalid_api_key", retryable=False)])
    with pytest.raises(AuthenticationError) as exc:
        client(rec).get_contact("x")
    assert exc.value.code == "developers.invalid_api_key"
    assert exc.value.status_code == 401
    assert exc.value.request_id == "req_1"
    assert len(rec.requests) == 1


def test_validation_fields() -> None:
    rec = Recorder([err(422, "validation.invalid_input", fields={"email": "No es válido"})])
    with pytest.raises(UnprocessableEntityError) as exc:
        client(rec).create_contact(email="x")
    assert exc.value.fields == {"email": "No es válido"}


def test_retries_429_with_retry_after() -> None:
    rec = Recorder([err(429, "developers.rate_limited", {"retry-after": "1"}), ok(200, CONTACT)])
    assert client(rec).get_contact("c").id == "c1"
    assert len(rec.requests) == 2


def test_does_not_wait_long_retry_after() -> None:
    rec = Recorder([err(429, "developers.quota_exceeded", {"retry-after": "86400"})])
    with pytest.raises(RateLimitError) as exc:
        client(rec).get_contact("c")
    assert exc.value.retry_after == 86400
    assert len(rec.requests) == 1


def test_no_retry_500_on_unsafe_write() -> None:
    rec = Recorder([err(500, "internal.error")])
    with pytest.raises(InternalServerError):
        client(rec).cancel_reservation("r1")
    assert len(rec.requests) == 1


def test_retries_reads_until_exhausted() -> None:
    rec = Recorder([err(502, "e"), err(502, "e")])
    with pytest.raises(InternalServerError) as exc:
        client(rec, max_retries=1).get_contact("c")
    assert getattr(exc.value, "status_code", None) == 502
    assert len(rec.requests) == 2


def test_idempotency_in_progress_is_retried_conflict_is_not() -> None:
    rec = Recorder([err(409, "developers.idempotency_in_progress", {"retry-after": "0"}), ok(201, CONTACT)])
    client(rec).create_contact(name="x")
    assert len(rec.requests) == 2
    rec2 = Recorder([err(409, "contact.conflict")])
    with pytest.raises(ConflictError):
        client(rec2).create_contact(name="x")
    assert len(rec2.requests) == 1


def test_connection_error_wrapped() -> None:
    rec = Recorder([httpx.ConnectError("boom")])
    with pytest.raises(APIConnectionError):
        client(rec, max_retries=0).get_contact("c")


def test_request_options_override() -> None:
    rec = Recorder([err(500, "e")])
    with pytest.raises(InternalServerError):
        client(rec).get_contact("c", request_options={"max_retries": 0, "headers": {"X-Trace": "1"}})
    assert len(rec.requests) == 1
    assert rec.requests[0].headers["x-trace"] == "1"


# ---- paginación ----


def test_iterates_cursor_pages() -> None:
    rec = Recorder(
        [
            ok(200, {"data": [{**CONTACT, "id": "1"}, {**CONTACT, "id": "2"}], "next_cursor": "abc"}),
            ok(200, {"data": [{**CONTACT, "id": "3"}], "next_cursor": None}),
        ]
    )
    ids = [c.id for c in client(rec).list_contacts(tag="vip")]
    assert ids == ["1", "2", "3"]
    assert rec.requests[1].url.params["cursor"] == "abc"
    assert rec.requests[1].url.params["tag"] == "vip"


def test_iterates_offset_pages() -> None:
    inc = {"id": "a", "title": "t", "status": "open", "priority": "high", "created_at": "2026-01-01T00:00:00Z"}
    rec = Recorder([ok(200, {"items": [inc], "next_offset": 1}), ok(200, {"items": [{**inc, "id": "b"}], "next_offset": None})])
    pages = list(client(rec).list_incidents().iter_pages())
    assert [len(p) for p in pages] == [1, 1]
    assert rec.requests[1].url.params["offset"] == "1"


# ---- asíncrono ----


async def test_async_client_and_pagination() -> None:
    rec = Recorder(
        [
            ok(200, CONTACT),
            ok(200, {"data": [{**CONTACT, "id": "1"}], "next_cursor": "n"}),
            ok(200, {"data": [{**CONTACT, "id": "2"}], "next_cursor": None}),
            ok(200, {"data": [{**CONTACT, "id": "1"}], "next_cursor": "n"}),
        ]
    )
    async with aclient(rec) as c:
        assert (await c.get_contact("c1")).id == "c1"
        ids = [x.id async for x in c.list_contacts()]
        assert ids == ["1", "2"]
        page = await c.list_contacts(limit=1)
        assert page.next == "n" and len(page.items) == 1


async def test_async_retries_and_errors() -> None:
    rec = Recorder([err(503, "developers.api_unavailable"), err(401, "developers.invalid_api_key")])
    async with aclient(rec) as c:
        with pytest.raises(AuthenticationError):
            await c.create_contact(name="x")
    assert len(rec.requests) == 2


# ---- webhooks ----

SECRET = "whsec_test"
EVENT = json.dumps(
    {
        "id": "e1",
        "type": "reservation.created",
        "created_at": "2026-01-01T00:00:00Z",
        "api_version": "v1",
        "data": {"reservation": {"status": "confirmed"}},
    }
)


def test_webhook_matches_server_vector() -> None:
    # Mismo vector que en el SDK de TypeScript y app/platform/developers/webhooks.py:sign
    assert webhooks.signature_header("s3cr3t", '{"a":1}', 1700000000) == ("t=1700000000,v1=8dbbbbf4523b10bbb793e74d854144c45acccc2d233667b1c06b805b6ded8a84")


def test_webhook_verify_returns_typed_event() -> None:
    header = webhooks.signature_header(SECRET, EVENT, 1_700_000_000)
    event = webhooks.verify(EVENT.encode(), {"Nexional-Signature": header}, SECRET, now=1_700_000_100)
    assert isinstance(event, ReservationCreatedEvent)
    assert event.data.reservation is not None and event.data.reservation.status == "confirmed"


def test_webhook_unknown_type_does_not_break() -> None:
    body = json.dumps({"id": "e", "type": "future.event", "created_at": "2026-01-01T00:00:00Z", "api_version": "v1", "data": {"x": 1}})
    event = webhooks.verify(body, webhooks.signature_header(SECRET, body, 10), SECRET, now=10)
    assert isinstance(event, webhooks.UnknownWebhookEvent) and event.data == {"x": 1}


@pytest.mark.parametrize(
    "payload,secret,now,match",
    [
        (EVENT, "otro", 1_700_000_000, "no coincide"),
        (EVENT + " ", SECRET, 1_700_000_000, "no coincide"),
        (EVENT, SECRET, 1_700_000_301, "tolerancia"),
    ],
)
def test_webhook_rejects(payload: str, secret: str, now: int, match: str) -> None:
    header = webhooks.signature_header(SECRET, EVENT, 1_700_000_000)
    with pytest.raises(WebhookVerificationError, match=match):
        webhooks.verify(payload, header, secret, now=now)


def test_webhook_header_errors() -> None:
    with pytest.raises(WebhookVerificationError, match="Falta"):
        webhooks.verify(EVENT, None, SECRET)
    with pytest.raises(WebhookVerificationError, match="mal formada"):
        webhooks.verify(EVENT, "v1=abc", SECRET)
