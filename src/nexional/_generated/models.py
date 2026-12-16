# Generado por scripts/generate.py desde openapi/openapi-v1.json. No editar a mano.
from __future__ import annotations

from datetime import date, datetime
from typing import Any, Dict, List, Literal, Optional, Union

from pydantic import Field

from .._models import NexionalModel

class ActiveModule(NexionalModel):
    key: str
    name: str
    path: str
    editable_from_copilot: Optional[List[str]] = None


class AssignIn(NexionalModel):
    member_id: Optional[str]
    """Id de miembro del equipo, o null para quitar la asignación."""


class Assignee(NexionalModel):
    member_id: str
    name: str


class AssigneesList(NexionalModel):
    manual_assignment: bool
    """false: la empresa ha desactivado la asignación manual."""
    items: List[Assignee]
    """Personas que pueden recibir conversaciones."""


class AvailabilityOut(NexionalModel):
    service_id: str
    date: date
    timezone: str
    slots: List[SlotOut]


class BlockedFunction(NexionalModel):
    code: str
    action: str
    message: str


class ChannelOut(NexionalModel):
    id: str
    type: str
    name: Optional[str]


class Closure(NexionalModel):
    date_from: str
    date_to: str
    all_day: bool
    start: Optional[str] = None
    end: Optional[str] = None
    label: Optional[str] = None


class ConnectionStatus(NexionalModel):
    id: str
    provider: str
    product: str
    name: str
    status: str
    health: str
    blocks: List[BlockedFunction]


class ContactCreate(NexionalModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    external_ref: Optional[str] = None
    tags: Optional[List[str]] = None
    notes: Optional[str] = None


class ContactLead(NexionalModel):
    id: str
    """lead_id para lead_qualifier.set_status."""
    conversation_id: str
    status: Literal['open', 'qualified', 'closed']
    temperature: str
    score: int
    urgency: str
    updated_at: Optional[datetime]


class ContactLeads(NexionalModel):
    contact_id: str
    items: List[ContactLead]
    """Un lead por conversación, del más reciente al más antiguo."""


class ContactOut(NexionalModel):
    id: str
    name: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    external_ref: Optional[str]
    status: str
    tags: List[str]
    created_at: datetime
    updated_at: datetime
    lead: Optional[LeadOut] = None


class ContactPage(NexionalModel):
    data: List[ContactOut]
    next_cursor: Optional[str]
    """Cursor de la página siguiente; null en la última."""


class ContactUpdate(NexionalModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    external_ref: Optional[str] = None
    tags: Optional[List[str]] = None
    notes: Optional[str] = None
    expected_updated_at: Optional[datetime] = None
    """Concurrencia optimista: si el contacto cambió desde entonces, responde 409."""


class ConversationDetail(NexionalModel):
    id: str
    contact_id: str
    contact_name: Optional[str]
    channel_id: str
    channel: str
    """Tipo de canal: whatsapp, instagram, telegram, webchat..."""
    channel_name: Optional[str]
    status: str
    last_message_at: Optional[datetime]
    created_at: datetime
    window_open: bool
    """false: WhatsApp/Instagram con la ventana de 24 h cerrada; no se puede responder."""
    can_reply: bool
    """El canal está activo, admite respuestas y el contacto no está bloqueado."""


class ConversationOut(NexionalModel):
    id: str
    contact_id: str
    channel: ChannelOut
    status: str
    last_message_at: Optional[datetime]
    created_at: datetime


class ConversationPage(NexionalModel):
    data: List[ConversationOut]
    next_cursor: Optional[str]


class ConversationStateOut(NexionalModel):
    id: str
    status: str
    member_id: Optional[str]


class ConversationStatusIn(NexionalModel):
    status: Literal['open', 'human', 'closed']
    """open: atención automática; human: al Equipo; closed: cerrada."""


class Document(NexionalModel):
    id: str
    title: str
    kind: str
    status: str


class ErrorResponse(NexionalModel):
    detail: ErrorDetail


class ErrorDetailErrors(NexionalModel):
    loc: Optional[List[Union[str, int]]] = None
    msg: Optional[str] = None
    type: Optional[str] = None


class ErrorDetail(NexionalModel):
    code: str
    """Código estable del error, p. ej. `contact.not_found`."""
    category: str
    """authentication | permission | not_found | conflict | validation | limit | unavailable | internal"""
    message: str
    """Texto para personas. Puede cambiar: no lo compares."""
    consequence: Optional[str] = None
    retryable: Optional[bool] = None
    """Si reintentar la misma petición puede funcionar."""
    action: Optional[str] = None
    fields: Optional[Dict[str, Any]] = None
    """Datos del error; en 422, el mensaje de cada campo inválido."""
    request_id: Optional[str] = None
    """Identificador de la petición para soporte."""
    errors: Optional[List[ErrorDetailErrors]] = None
    """Solo en 422 de validación: detalle de cada campo."""


class FlowDetail(NexionalModel):
    id: str
    name: str
    status: str
    trigger_event: str
    last_run_status: Optional[str]
    last_run_at: Optional[datetime]
    updated_at: Optional[datetime]
    description: Optional[str]
    published: bool
    """Tiene una versión publicada."""
    version: Optional[int]
    """Número de la versión publicada."""
    trigger: Optional[Dict[str, Any]]
    """Resumen del disparador publicado (tipo y programación)."""
    steps: int
    """Pasos de la versión publicada, sin contar el disparador."""


class FlowSummary(NexionalModel):
    id: str
    name: str
    status: str
    trigger_event: str
    last_run_status: Optional[str]
    last_run_at: Optional[datetime]
    updated_at: Optional[datetime]


class FollowerGrowth(NexionalModel):
    start: int
    current: int
    growth: Optional[int]
    growth_pct: Optional[float]
    since: Optional[str]
    captured_at: Optional[str]


class Incident(NexionalModel):
    id: str
    title: str
    status: str
    priority: str
    created_at: datetime


class IncidentCommentIn(NexionalModel):
    text: str


class IncidentDetail(NexionalModel):
    id: str
    title: str
    status: str
    priority: str
    created_at: datetime
    kind: str
    module: str
    categories: List[str]
    description: str
    assigned_member_id: Optional[str]
    updated_at: Optional[datetime]
    closed_at: Optional[datetime]


class IncidentDraft(NexionalModel):
    description: str
    """Qué le pasa al cliente. Es el texto principal de la incidencia."""
    priority: Optional[Literal['normal', 'alta', 'urgente']] = None
    category: Optional[str] = None
    """Tipo de incidencia; se usa como título si se indica."""
    context: Optional[str] = None
    """Datos de contexto (pedido, cliente, canal...). Sin contraseñas ni datos de pago."""


class IncidentStatusIn(NexionalModel):
    status: Literal['open', 'in_progress', 'resolved', 'closed']
    priority: Optional[Literal['normal', 'alta', 'urgente']] = None


class KBDocumentCreated(NexionalModel):
    id: str
    title: str
    kind: str
    status: str
    created_at: Optional[datetime] = None


class KBTextDraft(NexionalModel):
    text: str
    """Información confirmada de tu negocio (precios, horarios, políticas...). El Bot la usará al responder."""
    title: Optional[str] = None
    """Si se omite, se genera a partir del texto."""
    channel_types: Optional[List[str]] = None
    """Limita el documento a estos tipos de canal (p. ej. whatsapp, webchat). Vacío: todos."""


class LeadOut(NexionalModel):
    temperature: Optional[str]
    """hot | warm | cold"""
    score: Optional[int]
    scored_at: Optional[datetime]
    origin: Optional[str]


class LeadStatusIn(NexionalModel):
    status: Literal['open', 'qualified', 'closed']


class LeadStatusOut(NexionalModel):
    id: str
    contact_id: Optional[str]
    conversation_id: str
    status: str


class MessageOut(NexionalModel):
    id: str
    direction: str
    """inbound | outbound"""
    sender_type: str
    text: Optional[str]
    has_media: bool
    sent_at: datetime


class MessagePage(NexionalModel):
    data: List[MessageOut]
    next_cursor: Optional[str]


class Metric(NexionalModel):
    label: str
    value: Optional[Union[int, float, str]]


class MetricsSummary(NexionalModel):
    days: int
    networks: List[NetworkMetrics]
    totals: Dict[str, int]
    has_data: bool


class NetworkMetrics(NexionalModel):
    network: str
    posts_published: int
    posts_with_metrics: int
    metrics: Dict[str, int]
    followers: Optional[FollowerGrowth] = None


class NoteIn(NexionalModel):
    text: str


class OpportunityIn(NexionalModel):
    title: str
    pipeline_id: Optional[str] = None
    stage_id: Optional[str] = None
    contact_id: Optional[str] = None
    owner_member_id: Optional[str] = None
    value: Optional[Union[float, str]] = None
    currency: Optional[str] = None
    expected_close_date: Optional[date] = None
    notes: Optional[str] = None


class OpportunityMove(NexionalModel):
    stage_id: str
    position: Optional[int] = None
    version: Optional[int] = None
    lost_reason: Optional[str] = None


class OpportunityOut(NexionalModel):
    id: str
    pipeline_id: str
    stage_id: str
    contact_id: Optional[str]
    owner_member_id: Optional[str]
    title: str
    value: str
    currency: str
    status: str
    """open | won | lost"""
    expected_close_date: Optional[date]
    notes: Optional[str]
    lost_reason: Optional[str]
    source: str
    version: int
    closed_at: Optional[datetime]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]


class OpportunityPatch(NexionalModel):
    version: Optional[int] = None
    """Versión leída; si cambió entretanto → 409."""
    title: Optional[str] = None
    contact_id: Optional[str] = None
    owner_member_id: Optional[str] = None
    value: Optional[Union[float, str]] = None
    currency: Optional[str] = None
    expected_close_date: Optional[date] = None
    notes: Optional[str] = None


class PendingOpportunities(NexionalModel):
    total: int
    items: List[PendingOpportunity]
    next_offset: Optional[int]


class PendingOpportunity(NexionalModel):
    id: str
    title: str
    expected_close_date: Optional[date]
    value: str
    currency: str


class PipelineItem(NexionalModel):
    id: str
    name: str
    is_default: bool
    stages: List[StageItem]


class PipelineSummary(NexionalModel):
    items: List[StageTotal]
    next_offset: Optional[int]


class PipelinesList(NexionalModel):
    items: List[PipelineItem]


class PostDetail(NexionalModel):
    id: str
    title: str
    body: str
    status: str
    media_urls: List[str]
    link_url: Optional[str]
    desired_at: Optional[datetime]
    scheduled_at: Optional[datetime]
    published_at: Optional[datetime]
    rejection_reason: Optional[str]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    targets: List[PostTargetStatus]
    """Un destino por red: su estado no se declara publicado si sigue pendiente."""


class PostDraftIn(NexionalModel):
    title: Optional[str] = None
    body: str
    networks: List[Literal['facebook_page', 'instagram', 'linkedin', 'threads', 'tiktok']]
    desired_at: Optional[datetime] = None
    """Fecha deseada; se programa al aprobarla en el Panel."""


class PostDraftOut(NexionalModel):
    id: Optional[str]
    """null con claves de prueba: no se guarda nada."""
    status: str
    """draft | simulated"""
    title: str
    networks: List[str]
    desired_at: Optional[datetime]


class PostList(NexionalModel):
    items: List[PostSummary]
    total: int
    limit: int
    offset: int


class PostScheduleIn(NexionalModel):
    scheduled_at: Optional[datetime] = None
    """Con zona horaria; máximo un año. Sin fecha: publicar ya."""


class PostSummary(NexionalModel):
    id: str
    title: str
    status: str
    scheduled_at: Optional[datetime]
    published_at: Optional[datetime]


class PostTargetStatus(NexionalModel):
    network: str
    status: str
    """Estado de la entrega en esa red (p. ej. pending, published, failed, ambiguous)."""
    connection_name: Optional[str] = None
    external_url: Optional[str] = None
    error: Optional[str] = None
    published_at: Optional[datetime] = None


class QualifiedContact(NexionalModel):
    id: str
    display_name: Optional[str]
    lead_temperature: Literal['hot', 'warm', 'cold']
    lead_score: Optional[int]


class QueryPageActiveModule(NexionalModel):
    items: List[ActiveModule]
    next_offset: Optional[int]


class QueryPageConnectionStatus(NexionalModel):
    items: List[ConnectionStatus]
    next_offset: Optional[int]


class QueryPageDocument(NexionalModel):
    items: List[Document]
    next_offset: Optional[int]


class QueryPageFlowSummary(NexionalModel):
    items: List[FlowSummary]
    next_offset: Optional[int]


class QueryPageIncident(NexionalModel):
    items: List[Incident]
    next_offset: Optional[int]


class QueryPageQualifiedContact(NexionalModel):
    items: List[QualifiedContact]
    next_offset: Optional[int]


class QueryPageSupplierInvoice(NexionalModel):
    items: List[SupplierInvoice]
    next_offset: Optional[int]


class QuestionOption(NexionalModel):
    value: str
    label: str


class QuoteAnswer(NexionalModel):
    key: str
    label: str
    value: str


class QuoteCreatedOut(NexionalModel):
    id: Optional[str]
    """null con claves de prueba: solo se calcula."""
    status: str
    """calculated | needs_review | simulated"""
    total_amount: str
    currency: str
    template_id: Optional[str]
    contact_id: Optional[str]


class QuoteDetail(NexionalModel):
    id: str
    reference: str
    status: str
    total_amount: str
    currency: str
    template_id: Optional[str]
    template_name: Optional[str]
    contact_id: Optional[str]
    contact_name: Optional[str]
    created_at: datetime
    expires_at: Optional[datetime]
    subtotal_amount: str
    discount_amount: str
    tax_amount: str
    summary_text: str
    answers: List[QuoteAnswer]
    lines: List[Dict[str, Any]]
    """Líneas del cálculo (concepto e importe), tal como las generó la plantilla."""
    sent_at: Optional[datetime]
    accepted_at: Optional[datetime]
    cancelled_at: Optional[datetime]
    pdf_available: bool


class QuoteDraft(NexionalModel):
    template_id: str
    """Plantilla activa de quotes.templates."""
    answers: Dict[str, Any]
    """Respuestas por clave de pregunta. Las obligatorias son necesarias."""
    contact_id: Optional[str] = None
    language: Optional[str] = None


class QuoteItem(NexionalModel):
    id: str
    reference: str
    status: str
    total_amount: str
    currency: str
    template_id: Optional[str]
    template_name: Optional[str]
    contact_id: Optional[str]
    contact_name: Optional[str]
    created_at: datetime
    expires_at: Optional[datetime]


class QuoteSendIn(NexionalModel):
    conversation_id: str
    """Conversación del cliente por la que se envía."""


class QuoteSentOut(NexionalModel):
    quote_id: str
    status: str
    """sent | simulated"""
    conversation_id: str
    channel: str
    message_id: Optional[str]
    """null con claves de prueba: no se envía nada."""


class QuotesPage(NexionalModel):
    items: List[QuoteItem]
    """Más recientes primero."""
    next_cursor: Optional[str]


class RescheduleIn(NexionalModel):
    start_at: datetime
    """Nuevo inicio con zona horaria (ISO 8601)."""
    resource_id: Optional[str] = None
    """Cambiar el recurso. Si se omite, se conserva."""


class ReservationIn(NexionalModel):
    service_id: str
    contact_id: str
    start_at: datetime
    """Inicio con zona horaria (ISO 8601)."""
    party_size: Optional[int] = None
    resource_id: Optional[str] = None
    customer_name: Optional[str] = None
    customer_notes: Optional[str] = None
    status: Optional[Literal['pending', 'confirmed']] = None
    """Por defecto, el estado inicial configurado por la empresa en Reservas."""


class ReservationOut(NexionalModel):
    id: str
    status: str
    start_at: datetime
    end_at: Optional[datetime]
    party_size: Optional[int]
    customer_name: Optional[str]
    customer_notes: Optional[str]
    service_id: Optional[str]
    contact_id: str
    conversation_id: Optional[str]
    source: str
    created_at: datetime
    updated_at: datetime


class ReservationPage(NexionalModel):
    data: List[ReservationOut]
    next_cursor: Optional[str]


class ReservationRule(NexionalModel):
    allowed: bool
    enabled: bool
    checks: List[str]


class ReservationSettings(NexionalModel):
    configured: bool
    timezone: Optional[str] = None
    weekly_hours: Optional[Dict[str, ScheduleDay]] = None
    closures: Optional[List[Closure]] = None
    next_offset: Optional[int] = None
    create_status: Optional[str] = None
    rules: Optional[Dict[str, ReservationRule]] = None


class ResourceItem(NexionalModel):
    id: str
    name: str
    kind: str


class RunItem(NexionalModel):
    id: str
    status: str
    trigger_event: str
    version_number: Optional[int]
    test: bool
    error_code: Optional[str]
    steps_total: int
    steps_succeeded: int
    steps_failed: int
    created_at: datetime
    started_at: Optional[datetime]
    finished_at: Optional[datetime]


class RunsPage(NexionalModel):
    items: List[RunItem]
    """Más recientes primero. No incluye datos de entrada ni salida."""
    next_cursor: Optional[str]


class ScheduleDay(NexionalModel):
    enabled: bool
    ranges: List[ScheduleRange]


class ScheduleRange(NexionalModel):
    start: str
    end: str


class SendMessageIn(NexionalModel):
    text: str


class SentMessageOut(NexionalModel):
    id: Optional[str]
    """null con claves de prueba: el mensaje no se envía."""
    conversation_id: str
    channel: str
    status: str
    """sent | simulated"""


class ServiceItem(NexionalModel):
    id: str
    name: str
    description: Optional[str]
    duration_min: int
    price: Optional[str]
    active: bool
    resources: List[ResourceItem]
    """Recursos que pueden prestar el servicio."""


class ServicesList(NexionalModel):
    timezone: Optional[str]
    items: List[ServiceItem]


class SlotOut(NexionalModel):
    start_at: datetime
    start_local: str
    end_local: Optional[str] = None


class StageItem(NexionalModel):
    id: str
    name: str
    kind: Literal['open', 'won', 'lost']
    position: int


class StageTotal(NexionalModel):
    pipeline: str
    stage: str
    status: Literal['open', 'won', 'lost']
    currency: str
    count: int
    value: str


class StatsResult(NexionalModel):
    available: Optional[List[str]] = None
    module: Optional[str] = None
    start: Optional[date] = None
    end: Optional[date] = None
    metrics: Optional[List[Metric]] = None


class SupplierInvoice(NexionalModel):
    id: str
    supplier_name: Optional[str]
    supplier_tax_id_masked: Optional[str]
    """Solo los cuatro últimos caracteres del NIF."""
    document_number: Optional[str]
    document_date: Optional[datetime]
    due_date: Optional[datetime]
    currency: str
    subtotal_amount: Optional[str]
    tax_amount: Optional[str]
    total_amount: Optional[str]
    status: str
    review_required: bool


class TagsChangeIn(NexionalModel):
    add: Optional[List[str]] = None
    remove: Optional[List[str]] = None


class TemplateItem(NexionalModel):
    id: str
    name: str
    currency: str
    is_default: bool
    valid_for_days: int
    questions: List[TemplateQuestion]


class TemplateQuestion(NexionalModel):
    key: str
    """Clave a usar en answers de quotes.create_draft."""
    label: str
    type: str
    """select | multiselect | boolean | integer | decimal | short_text | address | email | phone | date"""
    required: bool
    help_text: str
    options: List[QuestionOption]


class TemplatesList(NexionalModel):
    items: List[TemplateItem]
    """Plantillas activas."""


class WorkflowRunIn(NexionalModel):
    input: Optional[Dict[str, Any]] = None
    """Datos para el disparador «Ejecución manual»."""


class WorkflowRunOut(NexionalModel):
    run_id: Optional[str]
    """null con claves de prueba: no se ejecuta nada."""
    status: str
    replayed: bool


ActiveModule.model_rebuild()
AssignIn.model_rebuild()
Assignee.model_rebuild()
AssigneesList.model_rebuild()
AvailabilityOut.model_rebuild()
BlockedFunction.model_rebuild()
ChannelOut.model_rebuild()
Closure.model_rebuild()
ConnectionStatus.model_rebuild()
ContactCreate.model_rebuild()
ContactLead.model_rebuild()
ContactLeads.model_rebuild()
ContactOut.model_rebuild()
ContactPage.model_rebuild()
ContactUpdate.model_rebuild()
ConversationDetail.model_rebuild()
ConversationOut.model_rebuild()
ConversationPage.model_rebuild()
ConversationStateOut.model_rebuild()
ConversationStatusIn.model_rebuild()
Document.model_rebuild()
ErrorDetail.model_rebuild()
ErrorDetailErrors.model_rebuild()
ErrorResponse.model_rebuild()
FlowDetail.model_rebuild()
FlowSummary.model_rebuild()
FollowerGrowth.model_rebuild()
Incident.model_rebuild()
IncidentCommentIn.model_rebuild()
IncidentDetail.model_rebuild()
IncidentDraft.model_rebuild()
IncidentStatusIn.model_rebuild()
KBDocumentCreated.model_rebuild()
KBTextDraft.model_rebuild()
LeadOut.model_rebuild()
LeadStatusIn.model_rebuild()
LeadStatusOut.model_rebuild()
MessageOut.model_rebuild()
MessagePage.model_rebuild()
Metric.model_rebuild()
MetricsSummary.model_rebuild()
NetworkMetrics.model_rebuild()
NoteIn.model_rebuild()
OpportunityIn.model_rebuild()
OpportunityMove.model_rebuild()
OpportunityOut.model_rebuild()
OpportunityPatch.model_rebuild()
PendingOpportunities.model_rebuild()
PendingOpportunity.model_rebuild()
PipelineItem.model_rebuild()
PipelineSummary.model_rebuild()
PipelinesList.model_rebuild()
PostDetail.model_rebuild()
PostDraftIn.model_rebuild()
PostDraftOut.model_rebuild()
PostList.model_rebuild()
PostScheduleIn.model_rebuild()
PostSummary.model_rebuild()
PostTargetStatus.model_rebuild()
QualifiedContact.model_rebuild()
QueryPageActiveModule.model_rebuild()
QueryPageConnectionStatus.model_rebuild()
QueryPageDocument.model_rebuild()
QueryPageFlowSummary.model_rebuild()
QueryPageIncident.model_rebuild()
QueryPageQualifiedContact.model_rebuild()
QueryPageSupplierInvoice.model_rebuild()
QuestionOption.model_rebuild()
QuoteAnswer.model_rebuild()
QuoteCreatedOut.model_rebuild()
QuoteDetail.model_rebuild()
QuoteDraft.model_rebuild()
QuoteItem.model_rebuild()
QuoteSendIn.model_rebuild()
QuoteSentOut.model_rebuild()
QuotesPage.model_rebuild()
RescheduleIn.model_rebuild()
ReservationIn.model_rebuild()
ReservationOut.model_rebuild()
ReservationPage.model_rebuild()
ReservationRule.model_rebuild()
ReservationSettings.model_rebuild()
ResourceItem.model_rebuild()
RunItem.model_rebuild()
RunsPage.model_rebuild()
ScheduleDay.model_rebuild()
ScheduleRange.model_rebuild()
SendMessageIn.model_rebuild()
SentMessageOut.model_rebuild()
ServiceItem.model_rebuild()
ServicesList.model_rebuild()
SlotOut.model_rebuild()
StageItem.model_rebuild()
StageTotal.model_rebuild()
StatsResult.model_rebuild()
SupplierInvoice.model_rebuild()
TagsChangeIn.model_rebuild()
TemplateItem.model_rebuild()
TemplateQuestion.model_rebuild()
TemplatesList.model_rebuild()
WorkflowRunIn.model_rebuild()
WorkflowRunOut.model_rebuild()

__all__ = [
    'ActiveModule',
    'AssignIn',
    'Assignee',
    'AssigneesList',
    'AvailabilityOut',
    'BlockedFunction',
    'ChannelOut',
    'Closure',
    'ConnectionStatus',
    'ContactCreate',
    'ContactLead',
    'ContactLeads',
    'ContactOut',
    'ContactPage',
    'ContactUpdate',
    'ConversationDetail',
    'ConversationOut',
    'ConversationPage',
    'ConversationStateOut',
    'ConversationStatusIn',
    'Document',
    'ErrorDetail',
    'ErrorDetailErrors',
    'ErrorResponse',
    'FlowDetail',
    'FlowSummary',
    'FollowerGrowth',
    'Incident',
    'IncidentCommentIn',
    'IncidentDetail',
    'IncidentDraft',
    'IncidentStatusIn',
    'KBDocumentCreated',
    'KBTextDraft',
    'LeadOut',
    'LeadStatusIn',
    'LeadStatusOut',
    'MessageOut',
    'MessagePage',
    'Metric',
    'MetricsSummary',
    'NetworkMetrics',
    'NoteIn',
    'OpportunityIn',
    'OpportunityMove',
    'OpportunityOut',
    'OpportunityPatch',
    'PendingOpportunities',
    'PendingOpportunity',
    'PipelineItem',
    'PipelineSummary',
    'PipelinesList',
    'PostDetail',
    'PostDraftIn',
    'PostDraftOut',
    'PostList',
    'PostScheduleIn',
    'PostSummary',
    'PostTargetStatus',
    'QualifiedContact',
    'QueryPageActiveModule',
    'QueryPageConnectionStatus',
    'QueryPageDocument',
    'QueryPageFlowSummary',
    'QueryPageIncident',
    'QueryPageQualifiedContact',
    'QueryPageSupplierInvoice',
    'QuestionOption',
    'QuoteAnswer',
    'QuoteCreatedOut',
    'QuoteDetail',
    'QuoteDraft',
    'QuoteItem',
    'QuoteSendIn',
    'QuoteSentOut',
    'QuotesPage',
    'RescheduleIn',
    'ReservationIn',
    'ReservationOut',
    'ReservationPage',
    'ReservationRule',
    'ReservationSettings',
    'ResourceItem',
    'RunItem',
    'RunsPage',
    'ScheduleDay',
    'ScheduleRange',
    'SendMessageIn',
    'SentMessageOut',
    'ServiceItem',
    'ServicesList',
    'SlotOut',
    'StageItem',
    'StageTotal',
    'StatsResult',
    'SupplierInvoice',
    'TagsChangeIn',
    'TemplateItem',
    'TemplateQuestion',
    'TemplatesList',
    'WorkflowRunIn',
    'WorkflowRunOut',
]
