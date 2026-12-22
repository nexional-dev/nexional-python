# Generado por scripts/generate.py desde openapi/openapi-v1.json. No editar a mano.
# ruff: noqa: E501
from __future__ import annotations

from datetime import date, datetime
from typing import TYPE_CHECKING, Any, Dict, List, Literal, Optional, Union
from urllib.parse import quote

from .._pagination import AsyncPageRequest, PageSpec, SyncPage
from .._types import NOT_GIVEN, NotGiven, RequestOptions
from .models import *  # noqa: F403

if TYPE_CHECKING:
    from .._base import AsyncAPI, SyncAPI

__all__ = ["SyncOperations", "AsyncOperations"]


def _p(value: str) -> str:
    return quote(str(value), safe="")

class SyncOperations:
    """Métodos de la API REST v1. Cada nombre es el ``operationId`` en snake_case."""

    _api: SyncAPI

    def add_contact_note(self, contact_id: str, *, text: str, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ContactOut:
        """
        Añadir una nota

        Scopes: ``contacts:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /contacts/{contact_id}/notes``
        """
        return self._api.request('POST', f"/contacts/{_p(contact_id)}/notes", ContactOut, query=None, body={'text': text}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def add_knowledge_text(self, *, text: str, title: Union[str, NotGiven] = NOT_GIVEN, channel_types: Union[List[str], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> KBDocumentCreated:
        """
        Añadir un documento de texto

        Scopes: ``kb:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /kb/documents``

        Args:
            text: Información confirmada de tu negocio (precios, horarios, políticas...). El Bot la usará al responder.
            title: Si se omite, se genera a partir del texto.
            channel_types: Limita el documento a estos tipos de canal (p. ej. whatsapp, webchat). Vacío: todos.
        """
        return self._api.request('POST', f"/kb/documents", KBDocumentCreated, query=None, body={'text': text, 'title': title, 'channel_types': channel_types}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def assign_conversation(self, conversation_id: str, *, member_id: Optional[str], idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ConversationStateOut:
        """
        Asignar una conversación

        Scopes: ``inbox:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /conversations/{conversation_id}/assign``

        Args:
            member_id: Id de miembro del equipo, o null para quitar la asignación.
        """
        return self._api.request('POST', f"/conversations/{_p(conversation_id)}/assign", ConversationStateOut, query=None, body={'member_id': member_id}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def cancel_reservation(self, reservation_id: str, *, request_options: Optional[RequestOptions] = None) -> ReservationOut:
        """
        Cancelar una reserva

        Scopes: ``reservations:write``.

        ``POST /reservations/{reservation_id}/cancel``
        """
        return self._api.request('POST', f"/reservations/{_p(reservation_id)}/cancel", ReservationOut, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def change_contact_tags(self, contact_id: str, *, add: Union[List[str], NotGiven] = NOT_GIVEN, remove: Union[List[str], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ContactOut:
        """
        Añadir o quitar etiquetas

        Scopes: ``contacts:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /contacts/{contact_id}/tags``
        """
        return self._api.request('POST', f"/contacts/{_p(contact_id)}/tags", ContactOut, query=None, body={'add': add, 'remove': remove}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def comment_incident(self, incident_id: str, *, text: str, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> IncidentDetail:
        """
        Comentar una incidencia

        Scopes: ``incidents:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /incidents/{incident_id}/comments``
        """
        return self._api.request('POST', f"/incidents/{_p(incident_id)}/comments", IncidentDetail, query=None, body={'text': text}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def create_contact(self, *, name: Union[Optional[str], NotGiven] = NOT_GIVEN, email: Union[Optional[str], NotGiven] = NOT_GIVEN, phone: Union[Optional[str], NotGiven] = NOT_GIVEN, external_ref: Union[Optional[str], NotGiven] = NOT_GIVEN, tags: Union[List[str], NotGiven] = NOT_GIVEN, notes: Union[Optional[str], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ContactOut:
        """
        Crear un contacto

        Scopes: ``contacts:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /contacts``
        """
        return self._api.request('POST', f"/contacts", ContactOut, query=None, body={'name': name, 'email': email, 'phone': phone, 'external_ref': external_ref, 'tags': tags, 'notes': notes}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def create_opportunity(self, *, title: str, pipeline_id: Union[Optional[str], NotGiven] = NOT_GIVEN, stage_id: Union[Optional[str], NotGiven] = NOT_GIVEN, contact_id: Union[Optional[str], NotGiven] = NOT_GIVEN, owner_member_id: Union[Optional[str], NotGiven] = NOT_GIVEN, value: Union[Union[float, str], NotGiven] = NOT_GIVEN, currency: Union[str, NotGiven] = NOT_GIVEN, expected_close_date: Union[Optional[Union[date, str]], NotGiven] = NOT_GIVEN, notes: Union[str, NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> OpportunityOut:
        """
        Crear una oportunidad

        Scopes: ``crm:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /crm/opportunities``
        """
        return self._api.request('POST', f"/crm/opportunities", OpportunityOut, query=None, body={'title': title, 'pipeline_id': pipeline_id, 'stage_id': stage_id, 'contact_id': contact_id, 'owner_member_id': owner_member_id, 'value': value, 'currency': currency, 'expected_close_date': expected_close_date, 'notes': notes}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def create_post_draft(self, *, body: str, networks: List[Literal['facebook_page', 'instagram', 'linkedin', 'threads', 'tiktok']], title: Union[str, NotGiven] = NOT_GIVEN, desired_at: Union[Optional[Union[datetime, str]], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> PostDraftOut:
        """
        Crear un borrador de publicación

        Scopes: ``marketing:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /marketing/posts``

        Args:
            desired_at: Fecha deseada; se programa al aprobarla en el Panel.
        """
        return self._api.request('POST', f"/marketing/posts", PostDraftOut, query=None, body={'title': title, 'body': body, 'networks': networks, 'desired_at': desired_at}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def create_quote(self, *, template_id: str, answers: Dict[str, Any], contact_id: Union[Optional[str], NotGiven] = NOT_GIVEN, language: Union[str, NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> QuoteCreatedOut:
        """
        Crear un presupuesto calculado (no se envía)

        Scopes: ``quotes:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /quotes``

        Args:
            template_id: Plantilla activa de quotes.templates.
            answers: Respuestas por clave de pregunta. Las obligatorias son necesarias.
        """
        return self._api.request('POST', f"/quotes", QuoteCreatedOut, query=None, body={'template_id': template_id, 'answers': answers, 'contact_id': contact_id, 'language': language}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def create_reservation(self, *, service_id: str, contact_id: str, start_at: Union[datetime, str], party_size: Union[Optional[int], NotGiven] = NOT_GIVEN, resource_id: Union[Optional[str], NotGiven] = NOT_GIVEN, customer_name: Union[Optional[str], NotGiven] = NOT_GIVEN, customer_notes: Union[Optional[str], NotGiven] = NOT_GIVEN, status: Union[Optional[Literal['pending', 'confirmed']], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ReservationOut:
        """
        Crear una reserva

        Scopes: ``reservations:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /reservations``

        Args:
            start_at: Inicio con zona horaria (ISO 8601).
            status: Por defecto, el estado inicial configurado por la empresa en Reservas.
        """
        return self._api.request('POST', f"/reservations", ReservationOut, query=None, body={'service_id': service_id, 'contact_id': contact_id, 'start_at': start_at, 'party_size': party_size, 'resource_id': resource_id, 'customer_name': customer_name, 'customer_notes': customer_notes, 'status': status}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def get_availability(self, *, service_id: str, date: Union[date, str], party_size: Union[Optional[int], NotGiven] = NOT_GIVEN, resource_id: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AvailabilityOut:
        """
        Huecos libres de un día

        Scopes: ``reservations:read``.

        ``GET /reservations/availability``

        Args:
            date: Día (AAAA-MM-DD) en la zona horaria de la empresa.
        """
        return self._api.request('GET', f"/reservations/availability", AvailabilityOut, query={'service_id': service_id, 'date': date, 'party_size': party_size, 'resource_id': resource_id}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_contact(self, contact_id: str, *, request_options: Optional[RequestOptions] = None) -> ContactOut:
        """
        Consultar un contacto

        Scopes: ``contacts:read``.

        ``GET /contacts/{contact_id}``
        """
        return self._api.request('GET', f"/contacts/{_p(contact_id)}", ContactOut, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_conversation(self, conversation_id: str, *, request_options: Optional[RequestOptions] = None) -> ConversationDetail:
        """
        Consultar una conversación

        Scopes: ``inbox:read``.

        ``GET /conversations/{conversation_id}``
        """
        return self._api.request('GET', f"/conversations/{_p(conversation_id)}", ConversationDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_incident(self, incident_id: str, *, request_options: Optional[RequestOptions] = None) -> IncidentDetail:
        """
        Consultar una incidencia

        Scopes: ``incidents:read``.

        ``GET /incidents/{incident_id}``
        """
        return self._api.request('GET', f"/incidents/{_p(incident_id)}", IncidentDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_marketing_metrics(self, *, days: Union[int, NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> MetricsSummary:
        """
        Métricas de redes sociales

        Scopes: ``marketing:read``.

        ``GET /marketing/metrics``
        """
        return self._api.request('GET', f"/marketing/metrics", MetricsSummary, query={'days': days}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_module_stats(self, *, module: Union[Optional[str], NotGiven] = NOT_GIVEN, days: Union[Literal[7, 14, 30, 90], NotGiven] = NOT_GIVEN, date_from: Union[Optional[Union[date, str]], NotGiven] = NOT_GIVEN, date_to: Union[Optional[Union[date, str]], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> StatsResult:
        """
        Métricas por módulo

        Scopes: ``stats:read``.

        ``GET /stats/modules``

        Args:
            module: Clave del bloque. Omite para listar los disponibles.
            days: Últimos días hasta hoy. Se ignora si hay fechas.
            date_from: Primer día (AAAA-MM-DD), junto con date_to.
            date_to: Último día incluido (AAAA-MM-DD). Máximo un año.
        """
        return self._api.request('GET', f"/stats/modules", StatsResult, query={'module': module, 'days': days, 'date_from': date_from, 'date_to': date_to}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_opportunity(self, opportunity_id: str, *, request_options: Optional[RequestOptions] = None) -> OpportunityOut:
        """
        Consultar una oportunidad

        Scopes: ``crm:read``.

        ``GET /crm/opportunities/{opportunity_id}``
        """
        return self._api.request('GET', f"/crm/opportunities/{_p(opportunity_id)}", OpportunityOut, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_pipeline_summary(self, *, pipeline_id: Union[Optional[str], NotGiven] = NOT_GIVEN, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[StageTotal, PipelineSummary]:
        """
        Resumen de embudos del CRM

        Scopes: ``crm:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /crm/pipelines``

        Args:
            limit: Tamaño de página (1–100).
        """
        return self._api.page('GET', f"/crm/pipelines", PipelineSummary, PageSpec('items', 'next_offset', 'offset'), query={'pipeline_id': pipeline_id, 'limit': limit, 'offset': offset}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_post(self, post_id: str, *, request_options: Optional[RequestOptions] = None) -> PostDetail:
        """
        Consultar una publicación

        Scopes: ``marketing:read``.

        ``GET /marketing/posts/{post_id}``
        """
        return self._api.request('GET', f"/marketing/posts/{_p(post_id)}", PostDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_quote(self, quote_id: str, *, request_options: Optional[RequestOptions] = None) -> QuoteDetail:
        """
        Consultar un presupuesto

        Scopes: ``quotes:read``.

        ``GET /quotes/{quote_id}``
        """
        return self._api.request('GET', f"/quotes/{_p(quote_id)}", QuoteDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_reservation(self, reservation_id: str, *, request_options: Optional[RequestOptions] = None) -> ReservationOut:
        """
        Consultar una reserva

        Scopes: ``reservations:read``.

        ``GET /reservations/{reservation_id}``
        """
        return self._api.request('GET', f"/reservations/{_p(reservation_id)}", ReservationOut, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_reservation_settings(self, *, section: Union[Literal['schedule', 'closures', 'rules'], NotGiven] = NOT_GIVEN, day: Union[Optional[Literal['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun']], NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> ReservationSettings:
        """
        Configuración de reservas

        Scopes: ``reservations:read``.

        ``GET /reservations/settings``

        Args:
            day: Día concreto del horario, por ejemplo fri para viernes.
        """
        return self._api.request('GET', f"/reservations/settings", ReservationSettings, query={'section': section, 'day': day, 'offset': offset}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_workflow(self, workflow_id: str, *, request_options: Optional[RequestOptions] = None) -> FlowDetail:
        """
        Consultar un flujo

        Scopes: ``integrations:read``.

        ``GET /workflows/{workflow_id}``
        """
        return self._api.request('GET', f"/workflows/{_p(workflow_id)}", FlowDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_assignees(self, *, request_options: Optional[RequestOptions] = None) -> AssigneesList:
        """
        Personas que pueden recibir conversaciones (#772)

        Scopes: ``inbox:read``.

        ``GET /inbox/assignees``
        """
        return self._api.request('GET', f"/inbox/assignees", AssigneesList, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_connections(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[ConnectionStatus, QueryPageConnectionStatus]:
        """
        Estado de las conexiones

        Scopes: ``connections:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /connections``

        Args:
            limit: Tamaño de página (1–100).
        """
        return self._api.page('GET', f"/connections", QueryPageConnectionStatus, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_contact_leads(self, contact_id: str, *, request_options: Optional[RequestOptions] = None) -> ContactLeads:
        """
        Leads de un contacto (uno por conversación)

        Scopes: ``leads:read``.

        ``GET /contacts/{contact_id}/leads``
        """
        return self._api.request('GET', f"/contacts/{_p(contact_id)}/leads", ContactLeads, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_contacts(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, cursor: Union[Optional[str], NotGiven] = NOT_GIVEN, search: Union[Optional[str], NotGiven] = NOT_GIVEN, tag: Union[Optional[str], NotGiven] = NOT_GIVEN, status: Union[Optional[str], NotGiven] = NOT_GIVEN, lead_temperature: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[ContactOut, ContactPage]:
        """
        Listar contactos

        Scopes: ``contacts:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /contacts``

        Args:
            limit: Tamaño de página (1–100).
            cursor: `next_cursor` de la página anterior.
            tag: Etiqueta exacta (#770).
            status: Estado del contacto (#770).
            lead_temperature: Interés de lead (#770).
        """
        return self._api.page('GET', f"/contacts", ContactPage, PageSpec('data', 'next_cursor', 'cursor'), query={'limit': limit, 'cursor': cursor, 'search': search, 'tag': tag, 'status': status, 'lead_temperature': lead_temperature}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_conversations(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, cursor: Union[Optional[str], NotGiven] = NOT_GIVEN, status: Union[Optional[str], NotGiven] = NOT_GIVEN, contact_id: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[ConversationOut, ConversationPage]:
        """
        Listar conversaciones

        Scopes: ``inbox:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /conversations``

        Args:
            limit: Tamaño de página (1–100).
            cursor: `next_cursor` de la página anterior.
        """
        return self._api.page('GET', f"/conversations", ConversationPage, PageSpec('data', 'next_cursor', 'cursor'), query={'limit': limit, 'cursor': cursor, 'status': status, 'contact_id': contact_id}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_incidents(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, query: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[Incident, QueryPageIncident]:
        """
        Incidencias de clientes

        Scopes: ``incidents:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /incidents``

        Args:
            limit: Tamaño de página (1–100).
        """
        return self._api.page('GET', f"/incidents", QueryPageIncident, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset, 'query': query}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_knowledge_documents(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, query: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[Document, QueryPageDocument]:
        """
        Documentos de la base de conocimiento

        Scopes: ``kb:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /kb/documents``

        Args:
            limit: Tamaño de página (1–100).
        """
        return self._api.page('GET', f"/kb/documents", QueryPageDocument, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset, 'query': query}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_leads(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, query: Union[Optional[str], NotGiven] = NOT_GIVEN, temperature: Union[Optional[Literal['hot', 'warm', 'cold']], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[QualifiedContact, QueryPageQualifiedContact]:
        """
        Leads cualificados

        Scopes: ``leads:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /leads``

        Args:
            limit: Tamaño de página (1–100).
        """
        return self._api.page('GET', f"/leads", QueryPageQualifiedContact, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset, 'query': query, 'temperature': temperature}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_messages(self, conversation_id: str, *, limit: Union[int, NotGiven] = NOT_GIVEN, cursor: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[MessageOut, MessagePage]:
        """
        Mensajes de una conversación (más recientes primero)

        Scopes: ``inbox:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /conversations/{conversation_id}/messages``

        Args:
            limit: Tamaño de página (1–100).
            cursor: `next_cursor` de la página anterior.
        """
        return self._api.page('GET', f"/conversations/{_p(conversation_id)}/messages", MessagePage, PageSpec('data', 'next_cursor', 'cursor'), query={'limit': limit, 'cursor': cursor}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_modules(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[ActiveModule, QueryPageActiveModule]:
        """
        Módulos activos

        Scopes: ``stats:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /modules``

        Args:
            limit: Tamaño de página (1–100).
        """
        return self._api.page('GET', f"/modules", QueryPageActiveModule, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_opportunities(self, *, pipeline_id: Union[Optional[str], NotGiven] = NOT_GIVEN, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, query: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[PendingOpportunity, PendingOpportunities]:
        """
        Oportunidades abiertas del CRM

        Scopes: ``crm:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /crm/opportunities``

        Args:
            limit: Tamaño de página (1–100).
            query: Nombre de la oportunidad o del contacto.
        """
        return self._api.page('GET', f"/crm/opportunities", PendingOpportunities, PageSpec('items', 'next_offset', 'offset'), query={'pipeline_id': pipeline_id, 'limit': limit, 'offset': offset, 'query': query}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_pipelines(self, *, request_options: Optional[RequestOptions] = None) -> PipelinesList:
        """
        Embudos del CRM con sus etapas (ids)

        Scopes: ``crm:read``.

        ``GET /crm/pipelines/stages``
        """
        return self._api.request('GET', f"/crm/pipelines/stages", PipelinesList, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_posts(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, status: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> PostList:
        """
        Publicaciones de marketing

        Scopes: ``marketing:read``.

        ``GET /marketing/posts``

        Args:
            limit: Tamaño de página (1–100).
            status: Estado: draft, pending_approval, approved, scheduled, publishing, published, failed, needs_review
        """
        return self._api.request('GET', f"/marketing/posts", PostList, query={'limit': limit, 'offset': offset, 'status': status}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_quote_templates(self, *, request_options: Optional[RequestOptions] = None) -> TemplatesList:
        """
        Plantillas de presupuesto activas y sus preguntas

        Scopes: ``quotes:read``.

        ``GET /quotes/templates``
        """
        return self._api.request('GET', f"/quotes/templates", TemplatesList, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_quotes(self, *, status: Union[Optional[str], NotGiven] = NOT_GIVEN, contact_id: Union[Optional[str], NotGiven] = NOT_GIVEN, limit: Union[int, NotGiven] = NOT_GIVEN, cursor: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[QuoteItem, QuotesPage]:
        """
        Presupuestos

        Scopes: ``quotes:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /quotes``

        Args:
            status: collecting | needs_review | calculated | sent | accepted | rejected | expired | cancelled
            limit: Tamaño de página (1–100).
            cursor: `next_cursor` de la página anterior.
        """
        return self._api.page('GET', f"/quotes", QuotesPage, PageSpec('items', 'next_cursor', 'cursor'), query={'status': status, 'contact_id': contact_id, 'limit': limit, 'cursor': cursor}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_reservation_services(self, *, include_inactive: Union[bool, NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> ServicesList:
        """
        Servicios reservables y sus recursos

        Scopes: ``reservations:read``.

        ``GET /reservations/services``
        """
        return self._api.request('GET', f"/reservations/services", ServicesList, query={'include_inactive': include_inactive}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_reservations(self, *, status: Union[Optional[str], NotGiven] = NOT_GIVEN, contact_id: Union[Optional[str], NotGiven] = NOT_GIVEN, service_id: Union[Optional[str], NotGiven] = NOT_GIVEN, resource_id: Union[Optional[str], NotGiven] = NOT_GIVEN, start_from: Union[Optional[Union[datetime, str]], NotGiven] = NOT_GIVEN, start_to: Union[Optional[Union[datetime, str]], NotGiven] = NOT_GIVEN, limit: Union[int, NotGiven] = NOT_GIVEN, cursor: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[ReservationOut, ReservationPage]:
        """
        Listar reservas

        Scopes: ``reservations:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /reservations``

        Args:
            service_id: #770
            resource_id: #770: asignada a este recurso o pedida con él.
            start_from: Reservas que empiezan desde esta fecha (ISO 8601).
            limit: Tamaño de página (1–100).
            cursor: `next_cursor` de la página anterior.
        """
        return self._api.page('GET', f"/reservations", ReservationPage, PageSpec('data', 'next_cursor', 'cursor'), query={'status': status, 'contact_id': contact_id, 'service_id': service_id, 'resource_id': resource_id, 'start_from': start_from, 'start_to': start_to, 'limit': limit, 'cursor': cursor}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_supplier_invoices(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, query: Union[Optional[str], NotGiven] = NOT_GIVEN, review_required: Union[Optional[bool], NotGiven] = NOT_GIVEN, status: Union[Optional[str], NotGiven] = NOT_GIVEN, date_from: Union[Optional[Union[date, str]], NotGiven] = NOT_GIVEN, date_to: Union[Optional[Union[date, str]], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[SupplierInvoice, QueryPageSupplierInvoice]:
        """
        Facturas de proveedor (sin archivo ni NIF completo, #773)

        Scopes: ``invoices:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /supplier-invoices``

        Args:
            limit: Tamaño de página (1–100).
            status: Estado de registro, p. ej. pending o applied.
            date_from: Fecha de factura desde (incluida).
            date_to: Fecha de factura hasta (incluida).
        """
        return self._api.page('GET', f"/supplier-invoices", QueryPageSupplierInvoice, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset, 'query': query, 'review_required': review_required, 'status': status, 'date_from': date_from, 'date_to': date_to}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_workflow_runs(self, workflow_id: str, *, status: Union[Optional[str], NotGiven] = NOT_GIVEN, limit: Union[int, NotGiven] = NOT_GIVEN, cursor: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[RunItem, RunsPage]:
        """
        Ejecuciones de un flujo

        Scopes: ``integrations:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /workflows/{workflow_id}/runs``

        Args:
            status: queued | running | succeeded | failed | cancelled ...
            limit: Tamaño de página (1–100).
            cursor: `next_cursor` de la página anterior.
        """
        return self._api.page('GET', f"/workflows/{_p(workflow_id)}/runs", RunsPage, PageSpec('items', 'next_cursor', 'cursor'), query={'status': status, 'limit': limit, 'cursor': cursor}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_workflows(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, status: Union[Optional[Literal['draft', 'active', 'paused', 'archived']], NotGiven] = NOT_GIVEN, query: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> SyncPage[FlowSummary, QueryPageFlowSummary]:
        """
        Flujos de la empresa

        Scopes: ``integrations:read``.

        Devuelve la primera página; itera el resultado para recorrer todas.

        ``GET /workflows``

        Args:
            limit: Tamaño de página (1–100).
            query: Parte del nombre del flujo.
        """
        return self._api.page('GET', f"/workflows", QueryPageFlowSummary, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset, 'status': status, 'query': query}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def move_opportunity(self, opportunity_id: str, *, stage_id: str, position: Union[Optional[int], NotGiven] = NOT_GIVEN, version: Union[Optional[int], NotGiven] = NOT_GIVEN, lost_reason: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> OpportunityOut:
        """
        Mover una oportunidad de etapa (ganar o perder incluido)

        Scopes: ``crm:write``.

        ``POST /crm/opportunities/{opportunity_id}/move``
        """
        return self._api.request('POST', f"/crm/opportunities/{_p(opportunity_id)}/move", OpportunityOut, query=None, body={'stage_id': stage_id, 'position': position, 'version': version, 'lost_reason': lost_reason}, idempotent=False, idempotency_key=None, options=request_options)

    def open_incident(self, *, description: str, priority: Union[Literal['normal', 'alta', 'urgente'], NotGiven] = NOT_GIVEN, category: Union[Optional[str], NotGiven] = NOT_GIVEN, context: Union[Optional[str], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> IncidentDetail:
        """
        Abrir una incidencia

        Scopes: ``incidents:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /incidents``

        Args:
            description: Qué le pasa al cliente. Es el texto principal de la incidencia.
            category: Tipo de incidencia; se usa como título si se indica.
            context: Datos de contexto (pedido, cliente, canal...). Sin contraseñas ni datos de pago.
        """
        return self._api.request('POST', f"/incidents", IncidentDetail, query=None, body={'description': description, 'priority': priority, 'category': category, 'context': context}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def reschedule_reservation(self, reservation_id: str, *, start_at: Union[datetime, str], resource_id: Union[Optional[str], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ReservationOut:
        """
        Mover una reserva

        Scopes: ``reservations:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /reservations/{reservation_id}/reschedule``

        Args:
            start_at: Nuevo inicio con zona horaria (ISO 8601).
            resource_id: Cambiar el recurso. Si se omite, se conserva.
        """
        return self._api.request('POST', f"/reservations/{_p(reservation_id)}/reschedule", ReservationOut, query=None, body={'start_at': start_at, 'resource_id': resource_id}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def run_workflow(self, workflow_id: str, *, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> WorkflowRunOut:
        """
        Ejecutar un flujo con disparador «Ejecución manual»

        Scopes: ``workflows:run``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /workflows/{workflow_id}/runs``
        """
        return self._api.request('POST', f"/workflows/{_p(workflow_id)}/runs", WorkflowRunOut, query=None, body={}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def schedule_post(self, post_id: str, *, scheduled_at: Union[Optional[Union[datetime, str]], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> PostDetail:
        """
        Programar o publicar ya una publicación aprobada

        Scopes: ``marketing:publish``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /marketing/posts/{post_id}/schedule``

        Args:
            scheduled_at: Con zona horaria; máximo un año. Sin fecha: publicar ya.
        """
        return self._api.request('POST', f"/marketing/posts/{_p(post_id)}/schedule", PostDetail, query=None, body={'scheduled_at': scheduled_at}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def send_message(self, conversation_id: str, *, text: str, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> SentMessageOut:
        """
        Responder en una conversación

        Scopes: ``inbox:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /conversations/{conversation_id}/messages``
        """
        return self._api.request('POST', f"/conversations/{_p(conversation_id)}/messages", SentMessageOut, query=None, body={'text': text}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def send_quote(self, quote_id: str, *, conversation_id: str, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> QuoteSentOut:
        """
        Enviar un presupuesto al cliente

        Scopes: ``quotes:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /quotes/{quote_id}/send``

        Args:
            conversation_id: Conversación del cliente por la que se envía.
        """
        return self._api.request('POST', f"/quotes/{_p(quote_id)}/send", QuoteSentOut, query=None, body={'conversation_id': conversation_id}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def set_conversation_status(self, conversation_id: str, *, status: Literal['open', 'human', 'closed'], idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ConversationStateOut:
        """
        Cerrar, reabrir o pasar al Equipo

        Scopes: ``inbox:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /conversations/{conversation_id}/status``

        Args:
            status: open: atención automática; human: al Equipo; closed: cerrada.
        """
        return self._api.request('POST', f"/conversations/{_p(conversation_id)}/status", ConversationStateOut, query=None, body={'status': status}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def set_incident_status(self, incident_id: str, *, status: Literal['open', 'in_progress', 'resolved', 'closed'], priority: Union[Optional[Literal['normal', 'alta', 'urgente']], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> IncidentDetail:
        """
        Cambiar el estado de una incidencia

        Scopes: ``incidents:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /incidents/{incident_id}/status``
        """
        return self._api.request('POST', f"/incidents/{_p(incident_id)}/status", IncidentDetail, query=None, body={'status': status, 'priority': priority}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def set_lead_status(self, lead_id: str, *, status: Literal['open', 'qualified', 'closed'], idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> LeadStatusOut:
        """
        Cambiar el estado de un lead

        Scopes: ``leads:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /leads/{lead_id}/status``
        """
        return self._api.request('POST', f"/leads/{_p(lead_id)}/status", LeadStatusOut, query=None, body={'status': status}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    def submit_post(self, post_id: str, *, request_options: Optional[RequestOptions] = None) -> PostDetail:
        """
        Enviar un borrador a aprobación

        Scopes: ``marketing:write``.

        ``POST /marketing/posts/{post_id}/submit``
        """
        return self._api.request('POST', f"/marketing/posts/{_p(post_id)}/submit", PostDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def unschedule_post(self, post_id: str, *, request_options: Optional[RequestOptions] = None) -> PostDetail:
        """
        Desprogramar una publicación que aún no ha empezado a enviarse

        Scopes: ``marketing:publish``.

        ``POST /marketing/posts/{post_id}/unschedule``
        """
        return self._api.request('POST', f"/marketing/posts/{_p(post_id)}/unschedule", PostDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def update_contact(self, contact_id: str, *, name: Union[Optional[str], NotGiven] = NOT_GIVEN, email: Union[Optional[str], NotGiven] = NOT_GIVEN, phone: Union[Optional[str], NotGiven] = NOT_GIVEN, external_ref: Union[Optional[str], NotGiven] = NOT_GIVEN, tags: Union[Optional[List[str]], NotGiven] = NOT_GIVEN, notes: Union[Optional[str], NotGiven] = NOT_GIVEN, expected_updated_at: Union[Optional[Union[datetime, str]], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> ContactOut:
        """
        Actualizar un contacto

        Scopes: ``contacts:write``.

        ``PATCH /contacts/{contact_id}``

        Args:
            expected_updated_at: Concurrencia optimista: si el contacto cambió desde entonces, responde 409.
        """
        return self._api.request('PATCH', f"/contacts/{_p(contact_id)}", ContactOut, query=None, body={'name': name, 'email': email, 'phone': phone, 'external_ref': external_ref, 'tags': tags, 'notes': notes, 'expected_updated_at': expected_updated_at}, idempotent=False, idempotency_key=None, options=request_options)

    def update_opportunity(self, opportunity_id: str, *, version: Union[Optional[int], NotGiven] = NOT_GIVEN, title: Union[Optional[str], NotGiven] = NOT_GIVEN, contact_id: Union[Optional[str], NotGiven] = NOT_GIVEN, owner_member_id: Union[Optional[str], NotGiven] = NOT_GIVEN, value: Union[Optional[Union[float, str]], NotGiven] = NOT_GIVEN, currency: Union[Optional[str], NotGiven] = NOT_GIVEN, expected_close_date: Union[Optional[Union[date, str]], NotGiven] = NOT_GIVEN, notes: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> OpportunityOut:
        """
        Actualizar una oportunidad

        Scopes: ``crm:write``.

        ``PATCH /crm/opportunities/{opportunity_id}``

        Args:
            version: Versión leída; si cambió entretanto → 409.
        """
        return self._api.request('PATCH', f"/crm/opportunities/{_p(opportunity_id)}", OpportunityOut, query=None, body={'version': version, 'title': title, 'contact_id': contact_id, 'owner_member_id': owner_member_id, 'value': value, 'currency': currency, 'expected_close_date': expected_close_date, 'notes': notes}, idempotent=False, idempotency_key=None, options=request_options)

class AsyncOperations:
    """Métodos de la API REST v1. Cada nombre es el ``operationId`` en snake_case."""

    _api: AsyncAPI

    async def add_contact_note(self, contact_id: str, *, text: str, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ContactOut:
        """
        Añadir una nota

        Scopes: ``contacts:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /contacts/{contact_id}/notes``
        """
        return await self._api.request('POST', f"/contacts/{_p(contact_id)}/notes", ContactOut, query=None, body={'text': text}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def add_knowledge_text(self, *, text: str, title: Union[str, NotGiven] = NOT_GIVEN, channel_types: Union[List[str], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> KBDocumentCreated:
        """
        Añadir un documento de texto

        Scopes: ``kb:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /kb/documents``

        Args:
            text: Información confirmada de tu negocio (precios, horarios, políticas...). El Bot la usará al responder.
            title: Si se omite, se genera a partir del texto.
            channel_types: Limita el documento a estos tipos de canal (p. ej. whatsapp, webchat). Vacío: todos.
        """
        return await self._api.request('POST', f"/kb/documents", KBDocumentCreated, query=None, body={'text': text, 'title': title, 'channel_types': channel_types}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def assign_conversation(self, conversation_id: str, *, member_id: Optional[str], idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ConversationStateOut:
        """
        Asignar una conversación

        Scopes: ``inbox:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /conversations/{conversation_id}/assign``

        Args:
            member_id: Id de miembro del equipo, o null para quitar la asignación.
        """
        return await self._api.request('POST', f"/conversations/{_p(conversation_id)}/assign", ConversationStateOut, query=None, body={'member_id': member_id}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def cancel_reservation(self, reservation_id: str, *, request_options: Optional[RequestOptions] = None) -> ReservationOut:
        """
        Cancelar una reserva

        Scopes: ``reservations:write``.

        ``POST /reservations/{reservation_id}/cancel``
        """
        return await self._api.request('POST', f"/reservations/{_p(reservation_id)}/cancel", ReservationOut, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def change_contact_tags(self, contact_id: str, *, add: Union[List[str], NotGiven] = NOT_GIVEN, remove: Union[List[str], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ContactOut:
        """
        Añadir o quitar etiquetas

        Scopes: ``contacts:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /contacts/{contact_id}/tags``
        """
        return await self._api.request('POST', f"/contacts/{_p(contact_id)}/tags", ContactOut, query=None, body={'add': add, 'remove': remove}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def comment_incident(self, incident_id: str, *, text: str, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> IncidentDetail:
        """
        Comentar una incidencia

        Scopes: ``incidents:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /incidents/{incident_id}/comments``
        """
        return await self._api.request('POST', f"/incidents/{_p(incident_id)}/comments", IncidentDetail, query=None, body={'text': text}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def create_contact(self, *, name: Union[Optional[str], NotGiven] = NOT_GIVEN, email: Union[Optional[str], NotGiven] = NOT_GIVEN, phone: Union[Optional[str], NotGiven] = NOT_GIVEN, external_ref: Union[Optional[str], NotGiven] = NOT_GIVEN, tags: Union[List[str], NotGiven] = NOT_GIVEN, notes: Union[Optional[str], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ContactOut:
        """
        Crear un contacto

        Scopes: ``contacts:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /contacts``
        """
        return await self._api.request('POST', f"/contacts", ContactOut, query=None, body={'name': name, 'email': email, 'phone': phone, 'external_ref': external_ref, 'tags': tags, 'notes': notes}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def create_opportunity(self, *, title: str, pipeline_id: Union[Optional[str], NotGiven] = NOT_GIVEN, stage_id: Union[Optional[str], NotGiven] = NOT_GIVEN, contact_id: Union[Optional[str], NotGiven] = NOT_GIVEN, owner_member_id: Union[Optional[str], NotGiven] = NOT_GIVEN, value: Union[Union[float, str], NotGiven] = NOT_GIVEN, currency: Union[str, NotGiven] = NOT_GIVEN, expected_close_date: Union[Optional[Union[date, str]], NotGiven] = NOT_GIVEN, notes: Union[str, NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> OpportunityOut:
        """
        Crear una oportunidad

        Scopes: ``crm:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /crm/opportunities``
        """
        return await self._api.request('POST', f"/crm/opportunities", OpportunityOut, query=None, body={'title': title, 'pipeline_id': pipeline_id, 'stage_id': stage_id, 'contact_id': contact_id, 'owner_member_id': owner_member_id, 'value': value, 'currency': currency, 'expected_close_date': expected_close_date, 'notes': notes}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def create_post_draft(self, *, body: str, networks: List[Literal['facebook_page', 'instagram', 'linkedin', 'threads', 'tiktok']], title: Union[str, NotGiven] = NOT_GIVEN, desired_at: Union[Optional[Union[datetime, str]], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> PostDraftOut:
        """
        Crear un borrador de publicación

        Scopes: ``marketing:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /marketing/posts``

        Args:
            desired_at: Fecha deseada; se programa al aprobarla en el Panel.
        """
        return await self._api.request('POST', f"/marketing/posts", PostDraftOut, query=None, body={'title': title, 'body': body, 'networks': networks, 'desired_at': desired_at}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def create_quote(self, *, template_id: str, answers: Dict[str, Any], contact_id: Union[Optional[str], NotGiven] = NOT_GIVEN, language: Union[str, NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> QuoteCreatedOut:
        """
        Crear un presupuesto calculado (no se envía)

        Scopes: ``quotes:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /quotes``

        Args:
            template_id: Plantilla activa de quotes.templates.
            answers: Respuestas por clave de pregunta. Las obligatorias son necesarias.
        """
        return await self._api.request('POST', f"/quotes", QuoteCreatedOut, query=None, body={'template_id': template_id, 'answers': answers, 'contact_id': contact_id, 'language': language}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def create_reservation(self, *, service_id: str, contact_id: str, start_at: Union[datetime, str], party_size: Union[Optional[int], NotGiven] = NOT_GIVEN, resource_id: Union[Optional[str], NotGiven] = NOT_GIVEN, customer_name: Union[Optional[str], NotGiven] = NOT_GIVEN, customer_notes: Union[Optional[str], NotGiven] = NOT_GIVEN, status: Union[Optional[Literal['pending', 'confirmed']], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ReservationOut:
        """
        Crear una reserva

        Scopes: ``reservations:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /reservations``

        Args:
            start_at: Inicio con zona horaria (ISO 8601).
            status: Por defecto, el estado inicial configurado por la empresa en Reservas.
        """
        return await self._api.request('POST', f"/reservations", ReservationOut, query=None, body={'service_id': service_id, 'contact_id': contact_id, 'start_at': start_at, 'party_size': party_size, 'resource_id': resource_id, 'customer_name': customer_name, 'customer_notes': customer_notes, 'status': status}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def get_availability(self, *, service_id: str, date: Union[date, str], party_size: Union[Optional[int], NotGiven] = NOT_GIVEN, resource_id: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AvailabilityOut:
        """
        Huecos libres de un día

        Scopes: ``reservations:read``.

        ``GET /reservations/availability``

        Args:
            date: Día (AAAA-MM-DD) en la zona horaria de la empresa.
        """
        return await self._api.request('GET', f"/reservations/availability", AvailabilityOut, query={'service_id': service_id, 'date': date, 'party_size': party_size, 'resource_id': resource_id}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def get_contact(self, contact_id: str, *, request_options: Optional[RequestOptions] = None) -> ContactOut:
        """
        Consultar un contacto

        Scopes: ``contacts:read``.

        ``GET /contacts/{contact_id}``
        """
        return await self._api.request('GET', f"/contacts/{_p(contact_id)}", ContactOut, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def get_conversation(self, conversation_id: str, *, request_options: Optional[RequestOptions] = None) -> ConversationDetail:
        """
        Consultar una conversación

        Scopes: ``inbox:read``.

        ``GET /conversations/{conversation_id}``
        """
        return await self._api.request('GET', f"/conversations/{_p(conversation_id)}", ConversationDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def get_incident(self, incident_id: str, *, request_options: Optional[RequestOptions] = None) -> IncidentDetail:
        """
        Consultar una incidencia

        Scopes: ``incidents:read``.

        ``GET /incidents/{incident_id}``
        """
        return await self._api.request('GET', f"/incidents/{_p(incident_id)}", IncidentDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def get_marketing_metrics(self, *, days: Union[int, NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> MetricsSummary:
        """
        Métricas de redes sociales

        Scopes: ``marketing:read``.

        ``GET /marketing/metrics``
        """
        return await self._api.request('GET', f"/marketing/metrics", MetricsSummary, query={'days': days}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def get_module_stats(self, *, module: Union[Optional[str], NotGiven] = NOT_GIVEN, days: Union[Literal[7, 14, 30, 90], NotGiven] = NOT_GIVEN, date_from: Union[Optional[Union[date, str]], NotGiven] = NOT_GIVEN, date_to: Union[Optional[Union[date, str]], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> StatsResult:
        """
        Métricas por módulo

        Scopes: ``stats:read``.

        ``GET /stats/modules``

        Args:
            module: Clave del bloque. Omite para listar los disponibles.
            days: Últimos días hasta hoy. Se ignora si hay fechas.
            date_from: Primer día (AAAA-MM-DD), junto con date_to.
            date_to: Último día incluido (AAAA-MM-DD). Máximo un año.
        """
        return await self._api.request('GET', f"/stats/modules", StatsResult, query={'module': module, 'days': days, 'date_from': date_from, 'date_to': date_to}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def get_opportunity(self, opportunity_id: str, *, request_options: Optional[RequestOptions] = None) -> OpportunityOut:
        """
        Consultar una oportunidad

        Scopes: ``crm:read``.

        ``GET /crm/opportunities/{opportunity_id}``
        """
        return await self._api.request('GET', f"/crm/opportunities/{_p(opportunity_id)}", OpportunityOut, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def get_pipeline_summary(self, *, pipeline_id: Union[Optional[str], NotGiven] = NOT_GIVEN, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[StageTotal, PipelineSummary]:
        """
        Resumen de embudos del CRM

        Scopes: ``crm:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /crm/pipelines``

        Args:
            limit: Tamaño de página (1–100).
        """
        return self._api.page_async('GET', f"/crm/pipelines", PipelineSummary, PageSpec('items', 'next_offset', 'offset'), query={'pipeline_id': pipeline_id, 'limit': limit, 'offset': offset}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def get_post(self, post_id: str, *, request_options: Optional[RequestOptions] = None) -> PostDetail:
        """
        Consultar una publicación

        Scopes: ``marketing:read``.

        ``GET /marketing/posts/{post_id}``
        """
        return await self._api.request('GET', f"/marketing/posts/{_p(post_id)}", PostDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def get_quote(self, quote_id: str, *, request_options: Optional[RequestOptions] = None) -> QuoteDetail:
        """
        Consultar un presupuesto

        Scopes: ``quotes:read``.

        ``GET /quotes/{quote_id}``
        """
        return await self._api.request('GET', f"/quotes/{_p(quote_id)}", QuoteDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def get_reservation(self, reservation_id: str, *, request_options: Optional[RequestOptions] = None) -> ReservationOut:
        """
        Consultar una reserva

        Scopes: ``reservations:read``.

        ``GET /reservations/{reservation_id}``
        """
        return await self._api.request('GET', f"/reservations/{_p(reservation_id)}", ReservationOut, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def get_reservation_settings(self, *, section: Union[Literal['schedule', 'closures', 'rules'], NotGiven] = NOT_GIVEN, day: Union[Optional[Literal['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun']], NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> ReservationSettings:
        """
        Configuración de reservas

        Scopes: ``reservations:read``.

        ``GET /reservations/settings``

        Args:
            day: Día concreto del horario, por ejemplo fri para viernes.
        """
        return await self._api.request('GET', f"/reservations/settings", ReservationSettings, query={'section': section, 'day': day, 'offset': offset}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def get_workflow(self, workflow_id: str, *, request_options: Optional[RequestOptions] = None) -> FlowDetail:
        """
        Consultar un flujo

        Scopes: ``integrations:read``.

        ``GET /workflows/{workflow_id}``
        """
        return await self._api.request('GET', f"/workflows/{_p(workflow_id)}", FlowDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def list_assignees(self, *, request_options: Optional[RequestOptions] = None) -> AssigneesList:
        """
        Personas que pueden recibir conversaciones (#772)

        Scopes: ``inbox:read``.

        ``GET /inbox/assignees``
        """
        return await self._api.request('GET', f"/inbox/assignees", AssigneesList, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_connections(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[ConnectionStatus, QueryPageConnectionStatus]:
        """
        Estado de las conexiones

        Scopes: ``connections:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /connections``

        Args:
            limit: Tamaño de página (1–100).
        """
        return self._api.page_async('GET', f"/connections", QueryPageConnectionStatus, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def list_contact_leads(self, contact_id: str, *, request_options: Optional[RequestOptions] = None) -> ContactLeads:
        """
        Leads de un contacto (uno por conversación)

        Scopes: ``leads:read``.

        ``GET /contacts/{contact_id}/leads``
        """
        return await self._api.request('GET', f"/contacts/{_p(contact_id)}/leads", ContactLeads, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_contacts(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, cursor: Union[Optional[str], NotGiven] = NOT_GIVEN, search: Union[Optional[str], NotGiven] = NOT_GIVEN, tag: Union[Optional[str], NotGiven] = NOT_GIVEN, status: Union[Optional[str], NotGiven] = NOT_GIVEN, lead_temperature: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[ContactOut, ContactPage]:
        """
        Listar contactos

        Scopes: ``contacts:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /contacts``

        Args:
            limit: Tamaño de página (1–100).
            cursor: `next_cursor` de la página anterior.
            tag: Etiqueta exacta (#770).
            status: Estado del contacto (#770).
            lead_temperature: Interés de lead (#770).
        """
        return self._api.page_async('GET', f"/contacts", ContactPage, PageSpec('data', 'next_cursor', 'cursor'), query={'limit': limit, 'cursor': cursor, 'search': search, 'tag': tag, 'status': status, 'lead_temperature': lead_temperature}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_conversations(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, cursor: Union[Optional[str], NotGiven] = NOT_GIVEN, status: Union[Optional[str], NotGiven] = NOT_GIVEN, contact_id: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[ConversationOut, ConversationPage]:
        """
        Listar conversaciones

        Scopes: ``inbox:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /conversations``

        Args:
            limit: Tamaño de página (1–100).
            cursor: `next_cursor` de la página anterior.
        """
        return self._api.page_async('GET', f"/conversations", ConversationPage, PageSpec('data', 'next_cursor', 'cursor'), query={'limit': limit, 'cursor': cursor, 'status': status, 'contact_id': contact_id}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_incidents(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, query: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[Incident, QueryPageIncident]:
        """
        Incidencias de clientes

        Scopes: ``incidents:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /incidents``

        Args:
            limit: Tamaño de página (1–100).
        """
        return self._api.page_async('GET', f"/incidents", QueryPageIncident, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset, 'query': query}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_knowledge_documents(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, query: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[Document, QueryPageDocument]:
        """
        Documentos de la base de conocimiento

        Scopes: ``kb:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /kb/documents``

        Args:
            limit: Tamaño de página (1–100).
        """
        return self._api.page_async('GET', f"/kb/documents", QueryPageDocument, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset, 'query': query}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_leads(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, query: Union[Optional[str], NotGiven] = NOT_GIVEN, temperature: Union[Optional[Literal['hot', 'warm', 'cold']], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[QualifiedContact, QueryPageQualifiedContact]:
        """
        Leads cualificados

        Scopes: ``leads:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /leads``

        Args:
            limit: Tamaño de página (1–100).
        """
        return self._api.page_async('GET', f"/leads", QueryPageQualifiedContact, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset, 'query': query, 'temperature': temperature}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_messages(self, conversation_id: str, *, limit: Union[int, NotGiven] = NOT_GIVEN, cursor: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[MessageOut, MessagePage]:
        """
        Mensajes de una conversación (más recientes primero)

        Scopes: ``inbox:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /conversations/{conversation_id}/messages``

        Args:
            limit: Tamaño de página (1–100).
            cursor: `next_cursor` de la página anterior.
        """
        return self._api.page_async('GET', f"/conversations/{_p(conversation_id)}/messages", MessagePage, PageSpec('data', 'next_cursor', 'cursor'), query={'limit': limit, 'cursor': cursor}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_modules(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[ActiveModule, QueryPageActiveModule]:
        """
        Módulos activos

        Scopes: ``stats:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /modules``

        Args:
            limit: Tamaño de página (1–100).
        """
        return self._api.page_async('GET', f"/modules", QueryPageActiveModule, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_opportunities(self, *, pipeline_id: Union[Optional[str], NotGiven] = NOT_GIVEN, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, query: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[PendingOpportunity, PendingOpportunities]:
        """
        Oportunidades abiertas del CRM

        Scopes: ``crm:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /crm/opportunities``

        Args:
            limit: Tamaño de página (1–100).
            query: Nombre de la oportunidad o del contacto.
        """
        return self._api.page_async('GET', f"/crm/opportunities", PendingOpportunities, PageSpec('items', 'next_offset', 'offset'), query={'pipeline_id': pipeline_id, 'limit': limit, 'offset': offset, 'query': query}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def list_pipelines(self, *, request_options: Optional[RequestOptions] = None) -> PipelinesList:
        """
        Embudos del CRM con sus etapas (ids)

        Scopes: ``crm:read``.

        ``GET /crm/pipelines/stages``
        """
        return await self._api.request('GET', f"/crm/pipelines/stages", PipelinesList, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def list_posts(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, status: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> PostList:
        """
        Publicaciones de marketing

        Scopes: ``marketing:read``.

        ``GET /marketing/posts``

        Args:
            limit: Tamaño de página (1–100).
            status: Estado: draft, pending_approval, approved, scheduled, publishing, published, failed, needs_review
        """
        return await self._api.request('GET', f"/marketing/posts", PostList, query={'limit': limit, 'offset': offset, 'status': status}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def list_quote_templates(self, *, request_options: Optional[RequestOptions] = None) -> TemplatesList:
        """
        Plantillas de presupuesto activas y sus preguntas

        Scopes: ``quotes:read``.

        ``GET /quotes/templates``
        """
        return await self._api.request('GET', f"/quotes/templates", TemplatesList, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_quotes(self, *, status: Union[Optional[str], NotGiven] = NOT_GIVEN, contact_id: Union[Optional[str], NotGiven] = NOT_GIVEN, limit: Union[int, NotGiven] = NOT_GIVEN, cursor: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[QuoteItem, QuotesPage]:
        """
        Presupuestos

        Scopes: ``quotes:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /quotes``

        Args:
            status: collecting | needs_review | calculated | sent | accepted | rejected | expired | cancelled
            limit: Tamaño de página (1–100).
            cursor: `next_cursor` de la página anterior.
        """
        return self._api.page_async('GET', f"/quotes", QuotesPage, PageSpec('items', 'next_cursor', 'cursor'), query={'status': status, 'contact_id': contact_id, 'limit': limit, 'cursor': cursor}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def list_reservation_services(self, *, include_inactive: Union[bool, NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> ServicesList:
        """
        Servicios reservables y sus recursos

        Scopes: ``reservations:read``.

        ``GET /reservations/services``
        """
        return await self._api.request('GET', f"/reservations/services", ServicesList, query={'include_inactive': include_inactive}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_reservations(self, *, status: Union[Optional[str], NotGiven] = NOT_GIVEN, contact_id: Union[Optional[str], NotGiven] = NOT_GIVEN, service_id: Union[Optional[str], NotGiven] = NOT_GIVEN, resource_id: Union[Optional[str], NotGiven] = NOT_GIVEN, start_from: Union[Optional[Union[datetime, str]], NotGiven] = NOT_GIVEN, start_to: Union[Optional[Union[datetime, str]], NotGiven] = NOT_GIVEN, limit: Union[int, NotGiven] = NOT_GIVEN, cursor: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[ReservationOut, ReservationPage]:
        """
        Listar reservas

        Scopes: ``reservations:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /reservations``

        Args:
            service_id: #770
            resource_id: #770: asignada a este recurso o pedida con él.
            start_from: Reservas que empiezan desde esta fecha (ISO 8601).
            limit: Tamaño de página (1–100).
            cursor: `next_cursor` de la página anterior.
        """
        return self._api.page_async('GET', f"/reservations", ReservationPage, PageSpec('data', 'next_cursor', 'cursor'), query={'status': status, 'contact_id': contact_id, 'service_id': service_id, 'resource_id': resource_id, 'start_from': start_from, 'start_to': start_to, 'limit': limit, 'cursor': cursor}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_supplier_invoices(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, query: Union[Optional[str], NotGiven] = NOT_GIVEN, review_required: Union[Optional[bool], NotGiven] = NOT_GIVEN, status: Union[Optional[str], NotGiven] = NOT_GIVEN, date_from: Union[Optional[Union[date, str]], NotGiven] = NOT_GIVEN, date_to: Union[Optional[Union[date, str]], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[SupplierInvoice, QueryPageSupplierInvoice]:
        """
        Facturas de proveedor (sin archivo ni NIF completo, #773)

        Scopes: ``invoices:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /supplier-invoices``

        Args:
            limit: Tamaño de página (1–100).
            status: Estado de registro, p. ej. pending o applied.
            date_from: Fecha de factura desde (incluida).
            date_to: Fecha de factura hasta (incluida).
        """
        return self._api.page_async('GET', f"/supplier-invoices", QueryPageSupplierInvoice, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset, 'query': query, 'review_required': review_required, 'status': status, 'date_from': date_from, 'date_to': date_to}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_workflow_runs(self, workflow_id: str, *, status: Union[Optional[str], NotGiven] = NOT_GIVEN, limit: Union[int, NotGiven] = NOT_GIVEN, cursor: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[RunItem, RunsPage]:
        """
        Ejecuciones de un flujo

        Scopes: ``integrations:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /workflows/{workflow_id}/runs``

        Args:
            status: queued | running | succeeded | failed | cancelled ...
            limit: Tamaño de página (1–100).
            cursor: `next_cursor` de la página anterior.
        """
        return self._api.page_async('GET', f"/workflows/{_p(workflow_id)}/runs", RunsPage, PageSpec('items', 'next_cursor', 'cursor'), query={'status': status, 'limit': limit, 'cursor': cursor}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    def list_workflows(self, *, limit: Union[int, NotGiven] = NOT_GIVEN, offset: Union[int, NotGiven] = NOT_GIVEN, status: Union[Optional[Literal['draft', 'active', 'paused', 'archived']], NotGiven] = NOT_GIVEN, query: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> AsyncPageRequest[FlowSummary, QueryPageFlowSummary]:
        """
        Flujos de la empresa

        Scopes: ``integrations:read``.

        Con ``await`` devuelve la primera página; con ``async for`` recorre todas.

        ``GET /workflows``

        Args:
            limit: Tamaño de página (1–100).
            query: Parte del nombre del flujo.
        """
        return self._api.page_async('GET', f"/workflows", QueryPageFlowSummary, PageSpec('items', 'next_offset', 'offset'), query={'limit': limit, 'offset': offset, 'status': status, 'query': query}, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def move_opportunity(self, opportunity_id: str, *, stage_id: str, position: Union[Optional[int], NotGiven] = NOT_GIVEN, version: Union[Optional[int], NotGiven] = NOT_GIVEN, lost_reason: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> OpportunityOut:
        """
        Mover una oportunidad de etapa (ganar o perder incluido)

        Scopes: ``crm:write``.

        ``POST /crm/opportunities/{opportunity_id}/move``
        """
        return await self._api.request('POST', f"/crm/opportunities/{_p(opportunity_id)}/move", OpportunityOut, query=None, body={'stage_id': stage_id, 'position': position, 'version': version, 'lost_reason': lost_reason}, idempotent=False, idempotency_key=None, options=request_options)

    async def open_incident(self, *, description: str, priority: Union[Literal['normal', 'alta', 'urgente'], NotGiven] = NOT_GIVEN, category: Union[Optional[str], NotGiven] = NOT_GIVEN, context: Union[Optional[str], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> IncidentDetail:
        """
        Abrir una incidencia

        Scopes: ``incidents:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /incidents``

        Args:
            description: Qué le pasa al cliente. Es el texto principal de la incidencia.
            category: Tipo de incidencia; se usa como título si se indica.
            context: Datos de contexto (pedido, cliente, canal...). Sin contraseñas ni datos de pago.
        """
        return await self._api.request('POST', f"/incidents", IncidentDetail, query=None, body={'description': description, 'priority': priority, 'category': category, 'context': context}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def reschedule_reservation(self, reservation_id: str, *, start_at: Union[datetime, str], resource_id: Union[Optional[str], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ReservationOut:
        """
        Mover una reserva

        Scopes: ``reservations:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /reservations/{reservation_id}/reschedule``

        Args:
            start_at: Nuevo inicio con zona horaria (ISO 8601).
            resource_id: Cambiar el recurso. Si se omite, se conserva.
        """
        return await self._api.request('POST', f"/reservations/{_p(reservation_id)}/reschedule", ReservationOut, query=None, body={'start_at': start_at, 'resource_id': resource_id}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def run_workflow(self, workflow_id: str, *, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> WorkflowRunOut:
        """
        Ejecutar un flujo con disparador «Ejecución manual»

        Scopes: ``workflows:run``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /workflows/{workflow_id}/runs``
        """
        return await self._api.request('POST', f"/workflows/{_p(workflow_id)}/runs", WorkflowRunOut, query=None, body={}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def schedule_post(self, post_id: str, *, scheduled_at: Union[Optional[Union[datetime, str]], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> PostDetail:
        """
        Programar o publicar ya una publicación aprobada

        Scopes: ``marketing:publish``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /marketing/posts/{post_id}/schedule``

        Args:
            scheduled_at: Con zona horaria; máximo un año. Sin fecha: publicar ya.
        """
        return await self._api.request('POST', f"/marketing/posts/{_p(post_id)}/schedule", PostDetail, query=None, body={'scheduled_at': scheduled_at}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def send_message(self, conversation_id: str, *, text: str, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> SentMessageOut:
        """
        Responder en una conversación

        Scopes: ``inbox:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /conversations/{conversation_id}/messages``
        """
        return await self._api.request('POST', f"/conversations/{_p(conversation_id)}/messages", SentMessageOut, query=None, body={'text': text}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def send_quote(self, quote_id: str, *, conversation_id: str, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> QuoteSentOut:
        """
        Enviar un presupuesto al cliente

        Scopes: ``quotes:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /quotes/{quote_id}/send``

        Args:
            conversation_id: Conversación del cliente por la que se envía.
        """
        return await self._api.request('POST', f"/quotes/{_p(quote_id)}/send", QuoteSentOut, query=None, body={'conversation_id': conversation_id}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def set_conversation_status(self, conversation_id: str, *, status: Literal['open', 'human', 'closed'], idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> ConversationStateOut:
        """
        Cerrar, reabrir o pasar al Equipo

        Scopes: ``inbox:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /conversations/{conversation_id}/status``

        Args:
            status: open: atención automática; human: al Equipo; closed: cerrada.
        """
        return await self._api.request('POST', f"/conversations/{_p(conversation_id)}/status", ConversationStateOut, query=None, body={'status': status}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def set_incident_status(self, incident_id: str, *, status: Literal['open', 'in_progress', 'resolved', 'closed'], priority: Union[Optional[Literal['normal', 'alta', 'urgente']], NotGiven] = NOT_GIVEN, idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> IncidentDetail:
        """
        Cambiar el estado de una incidencia

        Scopes: ``incidents:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /incidents/{incident_id}/status``
        """
        return await self._api.request('POST', f"/incidents/{_p(incident_id)}/status", IncidentDetail, query=None, body={'status': status, 'priority': priority}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def set_lead_status(self, lead_id: str, *, status: Literal['open', 'qualified', 'closed'], idempotency_key: Optional[str] = None, request_options: Optional[RequestOptions] = None) -> LeadStatusOut:
        """
        Cambiar el estado de un lead

        Scopes: ``leads:write``.

        Envía una ``Idempotency-Key`` automática (o la tuya en ``idempotency_key``): reintentar es seguro.

        ``POST /leads/{lead_id}/status``
        """
        return await self._api.request('POST', f"/leads/{_p(lead_id)}/status", LeadStatusOut, query=None, body={'status': status}, idempotent=True, idempotency_key=idempotency_key, options=request_options)

    async def submit_post(self, post_id: str, *, request_options: Optional[RequestOptions] = None) -> PostDetail:
        """
        Enviar un borrador a aprobación

        Scopes: ``marketing:write``.

        ``POST /marketing/posts/{post_id}/submit``
        """
        return await self._api.request('POST', f"/marketing/posts/{_p(post_id)}/submit", PostDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def unschedule_post(self, post_id: str, *, request_options: Optional[RequestOptions] = None) -> PostDetail:
        """
        Desprogramar una publicación que aún no ha empezado a enviarse

        Scopes: ``marketing:publish``.

        ``POST /marketing/posts/{post_id}/unschedule``
        """
        return await self._api.request('POST', f"/marketing/posts/{_p(post_id)}/unschedule", PostDetail, query=None, body=None, idempotent=False, idempotency_key=None, options=request_options)

    async def update_contact(self, contact_id: str, *, name: Union[Optional[str], NotGiven] = NOT_GIVEN, email: Union[Optional[str], NotGiven] = NOT_GIVEN, phone: Union[Optional[str], NotGiven] = NOT_GIVEN, external_ref: Union[Optional[str], NotGiven] = NOT_GIVEN, tags: Union[Optional[List[str]], NotGiven] = NOT_GIVEN, notes: Union[Optional[str], NotGiven] = NOT_GIVEN, expected_updated_at: Union[Optional[Union[datetime, str]], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> ContactOut:
        """
        Actualizar un contacto

        Scopes: ``contacts:write``.

        ``PATCH /contacts/{contact_id}``

        Args:
            expected_updated_at: Concurrencia optimista: si el contacto cambió desde entonces, responde 409.
        """
        return await self._api.request('PATCH', f"/contacts/{_p(contact_id)}", ContactOut, query=None, body={'name': name, 'email': email, 'phone': phone, 'external_ref': external_ref, 'tags': tags, 'notes': notes, 'expected_updated_at': expected_updated_at}, idempotent=False, idempotency_key=None, options=request_options)

    async def update_opportunity(self, opportunity_id: str, *, version: Union[Optional[int], NotGiven] = NOT_GIVEN, title: Union[Optional[str], NotGiven] = NOT_GIVEN, contact_id: Union[Optional[str], NotGiven] = NOT_GIVEN, owner_member_id: Union[Optional[str], NotGiven] = NOT_GIVEN, value: Union[Optional[Union[float, str]], NotGiven] = NOT_GIVEN, currency: Union[Optional[str], NotGiven] = NOT_GIVEN, expected_close_date: Union[Optional[Union[date, str]], NotGiven] = NOT_GIVEN, notes: Union[Optional[str], NotGiven] = NOT_GIVEN, request_options: Optional[RequestOptions] = None) -> OpportunityOut:
        """
        Actualizar una oportunidad

        Scopes: ``crm:write``.

        ``PATCH /crm/opportunities/{opportunity_id}``

        Args:
            version: Versión leída; si cambió entretanto → 409.
        """
        return await self._api.request('PATCH', f"/crm/opportunities/{_p(opportunity_id)}", OpportunityOut, query=None, body={'version': version, 'title': title, 'contact_id': contact_id, 'owner_member_id': owner_member_id, 'value': value, 'currency': currency, 'expected_close_date': expected_close_date, 'notes': notes}, idempotent=False, idempotency_key=None, options=request_options)
