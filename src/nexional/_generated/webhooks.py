# Generado por scripts/generate.py desde openapi/openapi-v1.json. No editar a mano.
# ruff: noqa: F405
from __future__ import annotations

from datetime import date, datetime
from typing import Any, Dict, List, Literal, Optional, Union

from pydantic import Field
from typing_extensions import Annotated

from .._models import NexionalModel
from .models import *  # noqa: F403

class ContactCreatedEventDataContact(NexionalModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    id: Optional[str] = None
    tags: Optional[List[str]] = None


class ContactCreatedEventData(NexionalModel):
    contact: Optional[ContactCreatedEventDataContact] = None


class ContactCreatedEvent(NexionalModel):
    """Contacto creado"""
    id: str
    type: Literal['contact.created']
    created_at: datetime
    api_version: Literal['v1']
    data: ContactCreatedEventData


class ContactUpdatedEventDataContact(NexionalModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    id: Optional[str] = None
    tags: Optional[List[str]] = None


class ContactUpdatedEventData(NexionalModel):
    contact: Optional[ContactUpdatedEventDataContact] = None


class ContactUpdatedEvent(NexionalModel):
    """Contacto actualizado"""
    id: str
    type: Literal['contact.updated']
    created_at: datetime
    api_version: Literal['v1']
    data: ContactUpdatedEventData


class MessageReceivedEventDataContact(NexionalModel):
    id: Optional[str] = None
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    external_ref: Optional[str] = None


class MessageReceivedEventDataChannel(NexionalModel):
    id: Optional[str] = None
    type: Optional[str] = None


class MessageReceivedEventDataConversation(NexionalModel):
    id: Optional[str] = None


class MessageReceivedEventDataMessage(NexionalModel):
    id: Optional[str] = None
    text_preview: Optional[str] = None
    """Primeros 280 caracteres del mensaje."""


class MessageReceivedEventData(NexionalModel):
    contact: Optional[MessageReceivedEventDataContact] = None
    channel: Optional[MessageReceivedEventDataChannel] = None
    conversation: Optional[MessageReceivedEventDataConversation] = None
    message: Optional[MessageReceivedEventDataMessage] = None


class MessageReceivedEvent(NexionalModel):
    """Mensaje recibido en la Bandeja"""
    id: str
    type: Literal['message.received']
    created_at: datetime
    api_version: Literal['v1']
    data: MessageReceivedEventData


class ReservationCreatedEventDataReservation(NexionalModel):
    status: Optional[str] = None
    previous_status: Optional[str] = None
    service_name: Optional[str] = None
    location: Optional[str] = None
    source: Optional[str] = None
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None
    customer_phone: Optional[str] = None
    customer_notes: Optional[str] = None
    id: Optional[str] = None
    service_id: Optional[str] = None
    start_at: Optional[datetime] = None
    end_at: Optional[datetime] = None
    party_size: Optional[int] = None
    contact_id: Optional[str] = None
    conversation_id: Optional[str] = None


class ReservationCreatedEventData(NexionalModel):
    reservation: Optional[ReservationCreatedEventDataReservation] = None


class ReservationCreatedEvent(NexionalModel):
    """Reserva creada"""
    id: str
    type: Literal['reservation.created']
    created_at: datetime
    api_version: Literal['v1']
    data: ReservationCreatedEventData


class ReservationUpdatedEventDataReservation(NexionalModel):
    status: Optional[str] = None
    previous_status: Optional[str] = None
    service_name: Optional[str] = None
    location: Optional[str] = None
    source: Optional[str] = None
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None
    customer_phone: Optional[str] = None
    customer_notes: Optional[str] = None
    id: Optional[str] = None
    service_id: Optional[str] = None
    start_at: Optional[datetime] = None
    end_at: Optional[datetime] = None
    party_size: Optional[int] = None
    contact_id: Optional[str] = None
    conversation_id: Optional[str] = None


class ReservationUpdatedEventData(NexionalModel):
    reservation: Optional[ReservationUpdatedEventDataReservation] = None


class ReservationUpdatedEvent(NexionalModel):
    """Reserva modificada"""
    id: str
    type: Literal['reservation.updated']
    created_at: datetime
    api_version: Literal['v1']
    data: ReservationUpdatedEventData


class ReservationConfirmedEventDataReservation(NexionalModel):
    status: Optional[str] = None
    previous_status: Optional[str] = None
    service_name: Optional[str] = None
    location: Optional[str] = None
    source: Optional[str] = None
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None
    customer_phone: Optional[str] = None
    customer_notes: Optional[str] = None
    id: Optional[str] = None
    service_id: Optional[str] = None
    start_at: Optional[datetime] = None
    end_at: Optional[datetime] = None
    party_size: Optional[int] = None
    contact_id: Optional[str] = None
    conversation_id: Optional[str] = None


class ReservationConfirmedEventData(NexionalModel):
    reservation: Optional[ReservationConfirmedEventDataReservation] = None


class ReservationConfirmedEvent(NexionalModel):
    """Reserva confirmada"""
    id: str
    type: Literal['reservation.confirmed']
    created_at: datetime
    api_version: Literal['v1']
    data: ReservationConfirmedEventData


class ReservationCancelledEventDataReservation(NexionalModel):
    status: Optional[str] = None
    previous_status: Optional[str] = None
    service_name: Optional[str] = None
    location: Optional[str] = None
    source: Optional[str] = None
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None
    customer_phone: Optional[str] = None
    customer_notes: Optional[str] = None
    id: Optional[str] = None
    service_id: Optional[str] = None
    start_at: Optional[datetime] = None
    end_at: Optional[datetime] = None
    party_size: Optional[int] = None
    contact_id: Optional[str] = None
    conversation_id: Optional[str] = None


class ReservationCancelledEventData(NexionalModel):
    reservation: Optional[ReservationCancelledEventDataReservation] = None


class ReservationCancelledEvent(NexionalModel):
    """Reserva cancelada"""
    id: str
    type: Literal['reservation.cancelled']
    created_at: datetime
    api_version: Literal['v1']
    data: ReservationCancelledEventData


class ReservationNoShowEventDataReservation(NexionalModel):
    status: Optional[str] = None
    previous_status: Optional[str] = None
    service_name: Optional[str] = None
    location: Optional[str] = None
    source: Optional[str] = None
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None
    customer_phone: Optional[str] = None
    customer_notes: Optional[str] = None
    id: Optional[str] = None
    service_id: Optional[str] = None
    start_at: Optional[datetime] = None
    end_at: Optional[datetime] = None
    party_size: Optional[int] = None
    contact_id: Optional[str] = None
    conversation_id: Optional[str] = None


class ReservationNoShowEventData(NexionalModel):
    reservation: Optional[ReservationNoShowEventDataReservation] = None


class ReservationNoShowEvent(NexionalModel):
    """Cliente no presentado"""
    id: str
    type: Literal['reservation.no_show']
    created_at: datetime
    api_version: Literal['v1']
    data: ReservationNoShowEventData


class IncidentCreatedEventDataIncident(NexionalModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    status: Optional[str] = None
    id: Optional[str] = None


class IncidentCreatedEventData(NexionalModel):
    incident: Optional[IncidentCreatedEventDataIncident] = None


class IncidentCreatedEvent(NexionalModel):
    """Incidencia creada"""
    id: str
    type: Literal['incident.created']
    created_at: datetime
    api_version: Literal['v1']
    data: IncidentCreatedEventData


class IncidentClosedEventDataIncident(NexionalModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    status: Optional[str] = None
    id: Optional[str] = None


class IncidentClosedEventData(NexionalModel):
    incident: Optional[IncidentClosedEventDataIncident] = None


class IncidentClosedEvent(NexionalModel):
    """Incidencia cerrada"""
    id: str
    type: Literal['incident.closed']
    created_at: datetime
    api_version: Literal['v1']
    data: IncidentClosedEventData


class LeadQualifiedEventDataLead(NexionalModel):
    id: Optional[str] = None


class LeadQualifiedEventData(NexionalModel):
    lead: Optional[LeadQualifiedEventDataLead] = None


class LeadQualifiedEvent(NexionalModel):
    """Lead cualificado"""
    id: str
    type: Literal['lead.qualified']
    created_at: datetime
    api_version: Literal['v1']
    data: LeadQualifiedEventData


class MarketingPostPublishedEventDataPost(NexionalModel):
    title: Optional[str] = None
    status: Optional[str] = None
    id: Optional[str] = None


class MarketingPostPublishedEventDataTarget(NexionalModel):
    network: Optional[str] = None
    status: Optional[str] = None
    external_url: Optional[str] = None
    error: Optional[str] = None
    published_at: Optional[datetime] = None


class MarketingPostPublishedEventData(NexionalModel):
    post: Optional[MarketingPostPublishedEventDataPost] = None
    target: Optional[MarketingPostPublishedEventDataTarget] = None


class MarketingPostPublishedEvent(NexionalModel):
    """Publicación publicada en una red"""
    id: str
    type: Literal['marketing.post.published']
    created_at: datetime
    api_version: Literal['v1']
    data: MarketingPostPublishedEventData


class MarketingPostFailedEventDataPost(NexionalModel):
    title: Optional[str] = None
    status: Optional[str] = None
    id: Optional[str] = None


class MarketingPostFailedEventDataTarget(NexionalModel):
    network: Optional[str] = None
    status: Optional[str] = None
    external_url: Optional[str] = None
    error: Optional[str] = None
    published_at: Optional[datetime] = None


class MarketingPostFailedEventData(NexionalModel):
    post: Optional[MarketingPostFailedEventDataPost] = None
    target: Optional[MarketingPostFailedEventDataTarget] = None


class MarketingPostFailedEvent(NexionalModel):
    """Publicación fallida en una red"""
    id: str
    type: Literal['marketing.post.failed']
    created_at: datetime
    api_version: Literal['v1']
    data: MarketingPostFailedEventData


class QuoteReadyEventDataQuote(NexionalModel):
    reference: Optional[str] = None
    status: Optional[str] = None
    template_title: Optional[str] = None
    currency: Optional[str] = None
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None
    customer_phone: Optional[str] = None
    id: Optional[str] = None
    total: Optional[Union[float, str]] = None
    """Importe decimal."""
    created_at: Optional[datetime] = None
    expires_at: Optional[datetime] = None


class QuoteReadyEventData(NexionalModel):
    quote: Optional[QuoteReadyEventDataQuote] = None


class QuoteReadyEvent(NexionalModel):
    """Presupuesto calculado"""
    id: str
    type: Literal['quote.ready']
    created_at: datetime
    api_version: Literal['v1']
    data: QuoteReadyEventData


class CrmOpportunityCreatedEventDataOpportunity(NexionalModel):
    title: Optional[str] = None
    stage_name: Optional[str] = None
    previous_stage_name: Optional[str] = None
    currency: Optional[str] = None
    lost_reason: Optional[str] = None
    source: Optional[str] = None
    id: Optional[str] = None
    status: Optional[Literal['open', 'won', 'lost', None]] = None
    pipeline_id: Optional[str] = None
    stage_id: Optional[str] = None
    previous_stage_id: Optional[str] = None
    contact_id: Optional[str] = None
    owner_member_id: Optional[str] = None
    value: Optional[Union[float, str]] = None
    """Importe decimal."""
    expected_close_date: Optional[date] = None
    closed_at: Optional[datetime] = None


class CrmOpportunityCreatedEventData(NexionalModel):
    opportunity: Optional[CrmOpportunityCreatedEventDataOpportunity] = None


class CrmOpportunityCreatedEvent(NexionalModel):
    """Oportunidad creada"""
    id: str
    type: Literal['crm.opportunity.created']
    created_at: datetime
    api_version: Literal['v1']
    data: CrmOpportunityCreatedEventData


class CrmOpportunityStageChangedEventDataOpportunity(NexionalModel):
    title: Optional[str] = None
    stage_name: Optional[str] = None
    previous_stage_name: Optional[str] = None
    currency: Optional[str] = None
    lost_reason: Optional[str] = None
    source: Optional[str] = None
    id: Optional[str] = None
    status: Optional[Literal['open', 'won', 'lost', None]] = None
    pipeline_id: Optional[str] = None
    stage_id: Optional[str] = None
    previous_stage_id: Optional[str] = None
    contact_id: Optional[str] = None
    owner_member_id: Optional[str] = None
    value: Optional[Union[float, str]] = None
    """Importe decimal."""
    expected_close_date: Optional[date] = None
    closed_at: Optional[datetime] = None


class CrmOpportunityStageChangedEventData(NexionalModel):
    opportunity: Optional[CrmOpportunityStageChangedEventDataOpportunity] = None


class CrmOpportunityStageChangedEvent(NexionalModel):
    """Oportunidad cambiada de etapa"""
    id: str
    type: Literal['crm.opportunity.stage_changed']
    created_at: datetime
    api_version: Literal['v1']
    data: CrmOpportunityStageChangedEventData


class CrmOpportunityWonEventDataOpportunity(NexionalModel):
    title: Optional[str] = None
    stage_name: Optional[str] = None
    previous_stage_name: Optional[str] = None
    currency: Optional[str] = None
    lost_reason: Optional[str] = None
    source: Optional[str] = None
    id: Optional[str] = None
    status: Optional[Literal['open', 'won', 'lost', None]] = None
    pipeline_id: Optional[str] = None
    stage_id: Optional[str] = None
    previous_stage_id: Optional[str] = None
    contact_id: Optional[str] = None
    owner_member_id: Optional[str] = None
    value: Optional[Union[float, str]] = None
    """Importe decimal."""
    expected_close_date: Optional[date] = None
    closed_at: Optional[datetime] = None


class CrmOpportunityWonEventData(NexionalModel):
    opportunity: Optional[CrmOpportunityWonEventDataOpportunity] = None


class CrmOpportunityWonEvent(NexionalModel):
    """Oportunidad ganada"""
    id: str
    type: Literal['crm.opportunity.won']
    created_at: datetime
    api_version: Literal['v1']
    data: CrmOpportunityWonEventData


class CrmOpportunityLostEventDataOpportunity(NexionalModel):
    title: Optional[str] = None
    stage_name: Optional[str] = None
    previous_stage_name: Optional[str] = None
    currency: Optional[str] = None
    lost_reason: Optional[str] = None
    source: Optional[str] = None
    id: Optional[str] = None
    status: Optional[Literal['open', 'won', 'lost', None]] = None
    pipeline_id: Optional[str] = None
    stage_id: Optional[str] = None
    previous_stage_id: Optional[str] = None
    contact_id: Optional[str] = None
    owner_member_id: Optional[str] = None
    value: Optional[Union[float, str]] = None
    """Importe decimal."""
    expected_close_date: Optional[date] = None
    closed_at: Optional[datetime] = None


class CrmOpportunityLostEventData(NexionalModel):
    opportunity: Optional[CrmOpportunityLostEventDataOpportunity] = None


class CrmOpportunityLostEvent(NexionalModel):
    """Oportunidad perdida"""
    id: str
    type: Literal['crm.opportunity.lost']
    created_at: datetime
    api_version: Literal['v1']
    data: CrmOpportunityLostEventData


class WorkflowRunSucceededEventDataRun(NexionalModel):
    workflow_name: Optional[str] = None
    trigger_event: Optional[str] = None
    error_code: Optional[str] = None
    id: Optional[str] = None
    workflow_id: Optional[str] = None
    status: Optional[Literal['succeeded', 'partial', 'failed', None]] = None
    version_number: Optional[int] = None
    steps_total: Optional[int] = None
    steps_succeeded: Optional[int] = None
    steps_failed: Optional[int] = None
    started_at: Optional[datetime] = None
    finished_at: Optional[datetime] = None


class WorkflowRunSucceededEventData(NexionalModel):
    run: Optional[WorkflowRunSucceededEventDataRun] = None


class WorkflowRunSucceededEvent(NexionalModel):
    """Ejecución de flujo completada"""
    id: str
    type: Literal['workflow.run.succeeded']
    created_at: datetime
    api_version: Literal['v1']
    data: WorkflowRunSucceededEventData


class WorkflowRunFailedEventDataRun(NexionalModel):
    workflow_name: Optional[str] = None
    trigger_event: Optional[str] = None
    error_code: Optional[str] = None
    id: Optional[str] = None
    workflow_id: Optional[str] = None
    status: Optional[Literal['succeeded', 'partial', 'failed', None]] = None
    version_number: Optional[int] = None
    steps_total: Optional[int] = None
    steps_succeeded: Optional[int] = None
    steps_failed: Optional[int] = None
    started_at: Optional[datetime] = None
    finished_at: Optional[datetime] = None


class WorkflowRunFailedEventData(NexionalModel):
    run: Optional[WorkflowRunFailedEventDataRun] = None


class WorkflowRunFailedEvent(NexionalModel):
    """Ejecución de flujo con errores"""
    id: str
    type: Literal['workflow.run.failed']
    created_at: datetime
    api_version: Literal['v1']
    data: WorkflowRunFailedEventData


class WebhookTestEventData(NexionalModel):
    message: Optional[str] = None


class WebhookTestEvent(NexionalModel):
    """Evento de prueba enviado desde el Panel"""
    id: str
    type: Literal['webhook.test']
    created_at: datetime
    api_version: Literal['v1']
    data: WebhookTestEventData


ContactCreatedEvent.model_rebuild()
ContactCreatedEventData.model_rebuild()
ContactCreatedEventDataContact.model_rebuild()
ContactUpdatedEvent.model_rebuild()
ContactUpdatedEventData.model_rebuild()
ContactUpdatedEventDataContact.model_rebuild()
CrmOpportunityCreatedEvent.model_rebuild()
CrmOpportunityCreatedEventData.model_rebuild()
CrmOpportunityCreatedEventDataOpportunity.model_rebuild()
CrmOpportunityLostEvent.model_rebuild()
CrmOpportunityLostEventData.model_rebuild()
CrmOpportunityLostEventDataOpportunity.model_rebuild()
CrmOpportunityStageChangedEvent.model_rebuild()
CrmOpportunityStageChangedEventData.model_rebuild()
CrmOpportunityStageChangedEventDataOpportunity.model_rebuild()
CrmOpportunityWonEvent.model_rebuild()
CrmOpportunityWonEventData.model_rebuild()
CrmOpportunityWonEventDataOpportunity.model_rebuild()
IncidentClosedEvent.model_rebuild()
IncidentClosedEventData.model_rebuild()
IncidentClosedEventDataIncident.model_rebuild()
IncidentCreatedEvent.model_rebuild()
IncidentCreatedEventData.model_rebuild()
IncidentCreatedEventDataIncident.model_rebuild()
LeadQualifiedEvent.model_rebuild()
LeadQualifiedEventData.model_rebuild()
LeadQualifiedEventDataLead.model_rebuild()
MarketingPostFailedEvent.model_rebuild()
MarketingPostFailedEventData.model_rebuild()
MarketingPostFailedEventDataPost.model_rebuild()
MarketingPostFailedEventDataTarget.model_rebuild()
MarketingPostPublishedEvent.model_rebuild()
MarketingPostPublishedEventData.model_rebuild()
MarketingPostPublishedEventDataPost.model_rebuild()
MarketingPostPublishedEventDataTarget.model_rebuild()
MessageReceivedEvent.model_rebuild()
MessageReceivedEventData.model_rebuild()
MessageReceivedEventDataChannel.model_rebuild()
MessageReceivedEventDataContact.model_rebuild()
MessageReceivedEventDataConversation.model_rebuild()
MessageReceivedEventDataMessage.model_rebuild()
QuoteReadyEvent.model_rebuild()
QuoteReadyEventData.model_rebuild()
QuoteReadyEventDataQuote.model_rebuild()
ReservationCancelledEvent.model_rebuild()
ReservationCancelledEventData.model_rebuild()
ReservationCancelledEventDataReservation.model_rebuild()
ReservationConfirmedEvent.model_rebuild()
ReservationConfirmedEventData.model_rebuild()
ReservationConfirmedEventDataReservation.model_rebuild()
ReservationCreatedEvent.model_rebuild()
ReservationCreatedEventData.model_rebuild()
ReservationCreatedEventDataReservation.model_rebuild()
ReservationNoShowEvent.model_rebuild()
ReservationNoShowEventData.model_rebuild()
ReservationNoShowEventDataReservation.model_rebuild()
ReservationUpdatedEvent.model_rebuild()
ReservationUpdatedEventData.model_rebuild()
ReservationUpdatedEventDataReservation.model_rebuild()
WebhookTestEvent.model_rebuild()
WebhookTestEventData.model_rebuild()
WorkflowRunFailedEvent.model_rebuild()
WorkflowRunFailedEventData.model_rebuild()
WorkflowRunFailedEventDataRun.model_rebuild()
WorkflowRunSucceededEvent.model_rebuild()
WorkflowRunSucceededEventData.model_rebuild()
WorkflowRunSucceededEventDataRun.model_rebuild()

WebhookEvent = Annotated[
    Union[
        ContactCreatedEvent,
        ContactUpdatedEvent,
        MessageReceivedEvent,
        ReservationCreatedEvent,
        ReservationUpdatedEvent,
        ReservationConfirmedEvent,
        ReservationCancelledEvent,
        ReservationNoShowEvent,
        IncidentCreatedEvent,
        IncidentClosedEvent,
        LeadQualifiedEvent,
        MarketingPostPublishedEvent,
        MarketingPostFailedEvent,
        QuoteReadyEvent,
        CrmOpportunityCreatedEvent,
        CrmOpportunityStageChangedEvent,
        CrmOpportunityWonEvent,
        CrmOpportunityLostEvent,
        WorkflowRunSucceededEvent,
        WorkflowRunFailedEvent,
        WebhookTestEvent,
    ],
    Field(discriminator="type"),
]

WEBHOOK_EVENT_TYPES = (
    'contact.created',
    'contact.updated',
    'message.received',
    'reservation.created',
    'reservation.updated',
    'reservation.confirmed',
    'reservation.cancelled',
    'reservation.no_show',
    'incident.created',
    'incident.closed',
    'lead.qualified',
    'marketing.post.published',
    'marketing.post.failed',
    'quote.ready',
    'crm.opportunity.created',
    'crm.opportunity.stage_changed',
    'crm.opportunity.won',
    'crm.opportunity.lost',
    'workflow.run.succeeded',
    'workflow.run.failed',
    'webhook.test',
)

__all__ = [
    'ContactCreatedEvent',
    'ContactCreatedEventData',
    'ContactCreatedEventDataContact',
    'ContactUpdatedEvent',
    'ContactUpdatedEventData',
    'ContactUpdatedEventDataContact',
    'CrmOpportunityCreatedEvent',
    'CrmOpportunityCreatedEventData',
    'CrmOpportunityCreatedEventDataOpportunity',
    'CrmOpportunityLostEvent',
    'CrmOpportunityLostEventData',
    'CrmOpportunityLostEventDataOpportunity',
    'CrmOpportunityStageChangedEvent',
    'CrmOpportunityStageChangedEventData',
    'CrmOpportunityStageChangedEventDataOpportunity',
    'CrmOpportunityWonEvent',
    'CrmOpportunityWonEventData',
    'CrmOpportunityWonEventDataOpportunity',
    'IncidentClosedEvent',
    'IncidentClosedEventData',
    'IncidentClosedEventDataIncident',
    'IncidentCreatedEvent',
    'IncidentCreatedEventData',
    'IncidentCreatedEventDataIncident',
    'LeadQualifiedEvent',
    'LeadQualifiedEventData',
    'LeadQualifiedEventDataLead',
    'MarketingPostFailedEvent',
    'MarketingPostFailedEventData',
    'MarketingPostFailedEventDataPost',
    'MarketingPostFailedEventDataTarget',
    'MarketingPostPublishedEvent',
    'MarketingPostPublishedEventData',
    'MarketingPostPublishedEventDataPost',
    'MarketingPostPublishedEventDataTarget',
    'MessageReceivedEvent',
    'MessageReceivedEventData',
    'MessageReceivedEventDataChannel',
    'MessageReceivedEventDataContact',
    'MessageReceivedEventDataConversation',
    'MessageReceivedEventDataMessage',
    'QuoteReadyEvent',
    'QuoteReadyEventData',
    'QuoteReadyEventDataQuote',
    'ReservationCancelledEvent',
    'ReservationCancelledEventData',
    'ReservationCancelledEventDataReservation',
    'ReservationConfirmedEvent',
    'ReservationConfirmedEventData',
    'ReservationConfirmedEventDataReservation',
    'ReservationCreatedEvent',
    'ReservationCreatedEventData',
    'ReservationCreatedEventDataReservation',
    'ReservationNoShowEvent',
    'ReservationNoShowEventData',
    'ReservationNoShowEventDataReservation',
    'ReservationUpdatedEvent',
    'ReservationUpdatedEventData',
    'ReservationUpdatedEventDataReservation',
    'WebhookTestEvent',
    'WebhookTestEventData',
    'WorkflowRunFailedEvent',
    'WorkflowRunFailedEventData',
    'WorkflowRunFailedEventDataRun',
    'WorkflowRunSucceededEvent',
    'WorkflowRunSucceededEventData',
    'WorkflowRunSucceededEventDataRun',
    'WebhookEvent',
    'WEBHOOK_EVENT_TYPES',
]
