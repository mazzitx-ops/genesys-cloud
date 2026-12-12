"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Unified lazy-instantiated sync & async clients covering all 87 Genesys Cloud API v2 domains.
"""

from __future__ import annotations

from ..core.auth import (
    AsyncClientCredentialsTokenProvider,
    AsyncTokenProvider,
    ClientCredentialsTokenProvider,
    TokenProvider,
)
from ..core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .domains.agent_assistants import AsyncAgentAssistantsApi, AgentAssistantsApi
from .domains.agent_copilot import AsyncAgentCopilotApi, AgentCopilotApi
from .domains.agent_ui import AsyncAgentUiApi, AgentUiApi
from .domains.ai_studio import AsyncAiStudioApi, AiStudioApi
from .domains.alerting import AsyncAlertingApi, AlertingApi
from .domains.analytics import AsyncAnalyticsApi, AnalyticsApi
from .domains.anomaly_detection import AsyncAnomalyDetectionApi, AnomalyDetectionApi
from .domains.architect import AsyncArchitectApi, ArchitectApi
from .domains.assistant_copilot_variations import AsyncAssistantCopilotVariationsApi, AssistantCopilotVariationsApi
from .domains.audit import AsyncAuditApi, AuditApi
from .domains.authorization import AsyncAuthorizationApi, AuthorizationApi
from .domains.background_assistant import AsyncBackgroundAssistantApi, BackgroundAssistantApi
from .domains.billing import AsyncBillingApi, BillingApi
from .domains.business_rules import AsyncBusinessRulesApi, BusinessRulesApi
from .domains.carrier_services import AsyncCarrierServicesApi, CarrierServicesApi
from .domains.case_management import AsyncCaseManagementApi, CaseManagementApi
from .domains.chat import AsyncChatApi, ChatApi
from .domains.coaching import AsyncCoachingApi, CoachingApi
from .domains.content_management import AsyncContentManagementApi, ContentManagementApi
from .domains.conversations import AsyncConversationsApi, ConversationsApi
from .domains.data_extensions import AsyncDataExtensionsApi, DataExtensionsApi
from .domains.data_privacy import AsyncDataPrivacyApi, DataPrivacyApi
from .domains.dependencies import AsyncDependenciesApi, DependenciesApi
from .domains.downloads import AsyncDownloadsApi, DownloadsApi
from .domains.emails import AsyncEmailsApi, EmailsApi
from .domains.employee_engagement import AsyncEmployeeEngagementApi, EmployeeEngagementApi
from .domains.events import AsyncEventsApi, EventsApi
from .domains.external_contacts import AsyncExternalContactsApi, ExternalContactsApi
from .domains.fax import AsyncFaxApi, FaxApi
from .domains.flows import AsyncFlowsApi, FlowsApi
from .domains.gamification import AsyncGamificationApi, GamificationApi
from .domains.general_data_protection_regulation import AsyncGeneralDataProtectionRegulationApi, GeneralDataProtectionRegulationApi
from .domains.geolocation import AsyncGeolocationApi, GeolocationApi
from .domains.greetings import AsyncGreetingsApi, GreetingsApi
from .domains.groups import AsyncGroupsApi, GroupsApi
from .domains.identity_provider import AsyncIdentityProviderApi, IdentityProviderApi
from .domains.infrastructure_as_code import AsyncInfrastructureAsCodeApi, InfrastructureAsCodeApi
from .domains.integrations import AsyncIntegrationsApi, IntegrationsApi
from .domains.intents import AsyncIntentsApi, IntentsApi
from .domains.journey import AsyncJourneyApi, JourneyApi
from .domains.knowledge import AsyncKnowledgeApi, KnowledgeApi
from .domains.language_understanding import AsyncLanguageUnderstandingApi, LanguageUnderstandingApi
from .domains.languages import AsyncLanguagesApi, LanguagesApi
from .domains.learning import AsyncLearningApi, LearningApi
from .domains.license import AsyncLicenseApi, LicenseApi
from .domains.locations import AsyncLocationsApi, LocationsApi
from .domains.log_capture import AsyncLogCaptureApi, LogCaptureApi
from .domains.messaging import AsyncMessagingApi, MessagingApi
from .domains.notifications import AsyncNotificationsApi, NotificationsApi
from .domains.oauth import AsyncOauthApi, OauthApi
from .domains.objects import AsyncObjectsApi, ObjectsApi
from .domains.operational_events import AsyncOperationalEventsApi, OperationalEventsApi
from .domains.organization import AsyncOrganizationApi, OrganizationApi
from .domains.organization_authorization import AsyncOrganizationAuthorizationApi, OrganizationAuthorizationApi
from .domains.outbound import AsyncOutboundApi, OutboundApi
from .domains.presence import AsyncPresenceApi, PresenceApi
from .domains.process_automation import AsyncProcessAutomationApi, ProcessAutomationApi
from .domains.quality import AsyncQualityApi, QualityApi
from .domains.recording import AsyncRecordingApi, RecordingApi
from .domains.response_management import AsyncResponseManagementApi, ResponseManagementApi
from .domains.routing import AsyncRoutingApi, RoutingApi
from .domains.scim import AsyncScimApi, ScimApi
from .domains.screen_monitoring import AsyncScreenMonitoringApi, ScreenMonitoringApi
from .domains.scripts import AsyncScriptsApi, ScriptsApi
from .domains.search import AsyncSearchApi, SearchApi
from .domains.settings import AsyncSettingsApi, SettingsApi
from .domains.social_media import AsyncSocialMediaApi, SocialMediaApi
from .domains.speech_text_analytics import AsyncSpeechTextAnalyticsApi, SpeechTextAnalyticsApi
from .domains.stations import AsyncStationsApi, StationsApi
from .domains.suggest import AsyncSuggestApi, SuggestApi
from .domains.task_management import AsyncTaskManagementApi, TaskManagementApi
from .domains.teams import AsyncTeamsApi, TeamsApi
from .domains.telephony import AsyncTelephonyApi, TelephonyApi
from .domains.telephony_providers_edge import AsyncTelephonyProvidersEdgeApi, TelephonyProvidersEdgeApi
from .domains.textbots import AsyncTextbotsApi, TextbotsApi
from .domains.tokens import AsyncTokensApi, TokensApi
from .domains.uploads import AsyncUploadsApi, UploadsApi
from .domains.usage import AsyncUsageApi, UsageApi
from .domains.user_recordings import AsyncUserRecordingsApi, UserRecordingsApi
from .domains.users import AsyncUsersApi, UsersApi
from .domains.users_rules import AsyncUsersRulesApi, UsersRulesApi
from .domains.utilities import AsyncUtilitiesApi, UtilitiesApi
from .domains.virtual_agents import AsyncVirtualAgentsApi, VirtualAgentsApi
from .domains.voicemail import AsyncVoicemailApi, VoicemailApi
from .domains.web_deployments import AsyncWebDeploymentsApi, WebDeploymentsApi
from .domains.webmessaging import AsyncWebmessagingApi, WebmessagingApi
from .domains.workforce_management import AsyncWorkforceManagementApi, WorkforceManagementApi


class GenesysCloudClient:
    """Synchronous Genesys Cloud API v2 client with lazy properties for all 87 domains."""

    def __init__(
        self,
        http: GenesysHttpClient | None = None,
        *,
        region: str | None = None,
        token_provider: TokenProvider | None = None,
        timeout: float = 30.0,
        max_retries: int = 3,
    ) -> None:
        if http is not None:
            self.http = http
        else:
            if not region or token_provider is None:
                raise ValueError("Provide either `http` or both `region` and `token_provider`.")
            self.http = GenesysHttpClient(
                region=region,
                token_provider=token_provider,
                timeout=timeout,
                max_retries=max_retries,
            )
        self._agent_assistants: AgentAssistantsApi | None = None
        self._agent_copilot: AgentCopilotApi | None = None
        self._agent_ui: AgentUiApi | None = None
        self._ai_studio: AiStudioApi | None = None
        self._alerting: AlertingApi | None = None
        self._analytics: AnalyticsApi | None = None
        self._anomaly_detection: AnomalyDetectionApi | None = None
        self._architect: ArchitectApi | None = None
        self._assistant_copilot_variations: AssistantCopilotVariationsApi | None = None
        self._audit: AuditApi | None = None
        self._authorization: AuthorizationApi | None = None
        self._background_assistant: BackgroundAssistantApi | None = None
        self._billing: BillingApi | None = None
        self._business_rules: BusinessRulesApi | None = None
        self._carrier_services: CarrierServicesApi | None = None
        self._case_management: CaseManagementApi | None = None
        self._chat: ChatApi | None = None
        self._coaching: CoachingApi | None = None
        self._content_management: ContentManagementApi | None = None
        self._conversations: ConversationsApi | None = None
        self._data_extensions: DataExtensionsApi | None = None
        self._data_privacy: DataPrivacyApi | None = None
        self._dependencies: DependenciesApi | None = None
        self._downloads: DownloadsApi | None = None
        self._emails: EmailsApi | None = None
        self._employee_engagement: EmployeeEngagementApi | None = None
        self._events: EventsApi | None = None
        self._external_contacts: ExternalContactsApi | None = None
        self._fax: FaxApi | None = None
        self._flows: FlowsApi | None = None
        self._gamification: GamificationApi | None = None
        self._general_data_protection_regulation: GeneralDataProtectionRegulationApi | None = None
        self._geolocation: GeolocationApi | None = None
        self._greetings: GreetingsApi | None = None
        self._groups: GroupsApi | None = None
        self._identity_provider: IdentityProviderApi | None = None
        self._infrastructure_as_code: InfrastructureAsCodeApi | None = None
        self._integrations: IntegrationsApi | None = None
        self._intents: IntentsApi | None = None
        self._journey: JourneyApi | None = None
        self._knowledge: KnowledgeApi | None = None
        self._language_understanding: LanguageUnderstandingApi | None = None
        self._languages: LanguagesApi | None = None
        self._learning: LearningApi | None = None
        self._license: LicenseApi | None = None
        self._locations: LocationsApi | None = None
        self._log_capture: LogCaptureApi | None = None
        self._messaging: MessagingApi | None = None
        self._notifications: NotificationsApi | None = None
        self._oauth: OauthApi | None = None
        self._objects: ObjectsApi | None = None
        self._operational_events: OperationalEventsApi | None = None
        self._organization: OrganizationApi | None = None
        self._organization_authorization: OrganizationAuthorizationApi | None = None
        self._outbound: OutboundApi | None = None
        self._presence: PresenceApi | None = None
        self._process_automation: ProcessAutomationApi | None = None
        self._quality: QualityApi | None = None
        self._recording: RecordingApi | None = None
        self._response_management: ResponseManagementApi | None = None
        self._routing: RoutingApi | None = None
        self._scim: ScimApi | None = None
        self._screen_monitoring: ScreenMonitoringApi | None = None
        self._scripts: ScriptsApi | None = None
        self._search: SearchApi | None = None
        self._settings: SettingsApi | None = None
        self._social_media: SocialMediaApi | None = None
        self._speech_text_analytics: SpeechTextAnalyticsApi | None = None
        self._stations: StationsApi | None = None
        self._suggest: SuggestApi | None = None
        self._task_management: TaskManagementApi | None = None
        self._teams: TeamsApi | None = None
        self._telephony: TelephonyApi | None = None
        self._telephony_providers_edge: TelephonyProvidersEdgeApi | None = None
        self._textbots: TextbotsApi | None = None
        self._tokens: TokensApi | None = None
        self._uploads: UploadsApi | None = None
        self._usage: UsageApi | None = None
        self._user_recordings: UserRecordingsApi | None = None
        self._users: UsersApi | None = None
        self._users_rules: UsersRulesApi | None = None
        self._utilities: UtilitiesApi | None = None
        self._virtual_agents: VirtualAgentsApi | None = None
        self._voicemail: VoicemailApi | None = None
        self._web_deployments: WebDeploymentsApi | None = None
        self._webmessaging: WebmessagingApi | None = None
        self._workforce_management: WorkforceManagementApi | None = None

    @classmethod
    def from_client_credentials(
        cls,
        *,
        region: str,
        client_id: str,
        client_secret: str,
        timeout: float = 30.0,
        max_retries: int = 3,
    ) -> GenesysCloudClient:
        provider = ClientCredentialsTokenProvider(
            region=region, client_id=client_id, client_secret=client_secret
        )
        return cls(
            region=region,
            token_provider=provider,
            timeout=timeout,
            max_retries=max_retries,
        )

    def close(self) -> None:
        self.http.close()

    def __enter__(self) -> GenesysCloudClient:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    @property
    def agent_assistants(self) -> AgentAssistantsApi:
        """Agent Assistants API (23 operations)."""
        if self._agent_assistants is None:
            self._agent_assistants = AgentAssistantsApi(self.http)
        return self._agent_assistants

    @property
    def agent_copilot(self) -> AgentCopilotApi:
        """Agent Copilot API (3 operations)."""
        if self._agent_copilot is None:
            self._agent_copilot = AgentCopilotApi(self.http)
        return self._agent_copilot

    @property
    def agent_ui(self) -> AgentUiApi:
        """Agent UI API (4 operations)."""
        if self._agent_ui is None:
            self._agent_ui = AgentUiApi(self.http)
        return self._agent_ui

    @property
    def ai_studio(self) -> AiStudioApi:
        """AI Studio API (43 operations)."""
        if self._ai_studio is None:
            self._ai_studio = AiStudioApi(self.http)
        return self._ai_studio

    @property
    def alerting(self) -> AlertingApi:
        """Alerting API (15 operations)."""
        if self._alerting is None:
            self._alerting = AlertingApi(self.http)
        return self._alerting

    @property
    def analytics(self) -> AnalyticsApi:
        """Analytics API (143 operations)."""
        if self._analytics is None:
            self._analytics = AnalyticsApi(self.http)
        return self._analytics

    @property
    def anomaly_detection(self) -> AnomalyDetectionApi:
        """Anomaly Detection API (12 operations)."""
        if self._anomaly_detection is None:
            self._anomaly_detection = AnomalyDetectionApi(self.http)
        return self._anomaly_detection

    @property
    def architect(self) -> ArchitectApi:
        """Architect API (150 operations)."""
        if self._architect is None:
            self._architect = ArchitectApi(self.http)
        return self._architect

    @property
    def assistant_copilot_variations(self) -> AssistantCopilotVariationsApi:
        """Assistant Copilot Variations API (5 operations)."""
        if self._assistant_copilot_variations is None:
            self._assistant_copilot_variations = AssistantCopilotVariationsApi(self.http)
        return self._assistant_copilot_variations

    @property
    def audit(self) -> AuditApi:
        """Audit API (7 operations)."""
        if self._audit is None:
            self._audit = AuditApi(self.http)
        return self._audit

    @property
    def authorization(self) -> AuthorizationApi:
        """Authorization API (63 operations)."""
        if self._authorization is None:
            self._authorization = AuthorizationApi(self.http)
        return self._authorization

    @property
    def background_assistant(self) -> BackgroundAssistantApi:
        """Background Assistant API (1 operations)."""
        if self._background_assistant is None:
            self._background_assistant = BackgroundAssistantApi(self.http)
        return self._background_assistant

    @property
    def billing(self) -> BillingApi:
        """Billing API (3 operations)."""
        if self._billing is None:
            self._billing = BillingApi(self.http)
        return self._billing

    @property
    def business_rules(self) -> BusinessRulesApi:
        """Business Rules API (46 operations)."""
        if self._business_rules is None:
            self._business_rules = BusinessRulesApi(self.http)
        return self._business_rules

    @property
    def carrier_services(self) -> CarrierServicesApi:
        """Carrier Services API (2 operations)."""
        if self._carrier_services is None:
            self._carrier_services = CarrierServicesApi(self.http)
        return self._carrier_services

    @property
    def case_management(self) -> CaseManagementApi:
        """Case Management API (50 operations)."""
        if self._case_management is None:
            self._case_management = CaseManagementApi(self.http)
        return self._case_management

    @property
    def chat(self) -> ChatApi:
        """Chat API (34 operations)."""
        if self._chat is None:
            self._chat = ChatApi(self.http)
        return self._chat

    @property
    def coaching(self) -> CoachingApi:
        """Coaching API (21 operations)."""
        if self._coaching is None:
            self._coaching = CoachingApi(self.http)
        return self._coaching

    @property
    def content_management(self) -> ContentManagementApi:
        """Content Management API (36 operations)."""
        if self._content_management is None:
            self._content_management = ContentManagementApi(self.http)
        return self._content_management

    @property
    def conversations(self) -> ConversationsApi:
        """Conversations API (309 operations)."""
        if self._conversations is None:
            self._conversations = ConversationsApi(self.http)
        return self._conversations

    @property
    def data_extensions(self) -> DataExtensionsApi:
        """Data Extensions API (3 operations)."""
        if self._data_extensions is None:
            self._data_extensions = DataExtensionsApi(self.http)
        return self._data_extensions

    @property
    def data_privacy(self) -> DataPrivacyApi:
        """Data Privacy API (6 operations)."""
        if self._data_privacy is None:
            self._data_privacy = DataPrivacyApi(self.http)
        return self._data_privacy

    @property
    def dependencies(self) -> DependenciesApi:
        """Dependencies API (3 operations)."""
        if self._dependencies is None:
            self._dependencies = DependenciesApi(self.http)
        return self._dependencies

    @property
    def downloads(self) -> DownloadsApi:
        """Downloads API (1 operations)."""
        if self._downloads is None:
            self._downloads = DownloadsApi(self.http)
        return self._downloads

    @property
    def emails(self) -> EmailsApi:
        """Emails API (5 operations)."""
        if self._emails is None:
            self._emails = EmailsApi(self.http)
        return self._emails

    @property
    def employee_engagement(self) -> EmployeeEngagementApi:
        """Employee Engagement API (6 operations)."""
        if self._employee_engagement is None:
            self._employee_engagement = EmployeeEngagementApi(self.http)
        return self._employee_engagement

    @property
    def events(self) -> EventsApi:
        """Events API (4 operations)."""
        if self._events is None:
            self._events = EventsApi(self.http)
        return self._events

    @property
    def external_contacts(self) -> ExternalContactsApi:
        """External Contacts API (145 operations)."""
        if self._external_contacts is None:
            self._external_contacts = ExternalContactsApi(self.http)
        return self._external_contacts

    @property
    def fax(self) -> FaxApi:
        """Fax API (9 operations)."""
        if self._fax is None:
            self._fax = FaxApi(self.http)
        return self._fax

    @property
    def flows(self) -> FlowsApi:
        """Flows API (7 operations)."""
        if self._flows is None:
            self._flows = FlowsApi(self.http)
        return self._flows

    @property
    def gamification(self) -> GamificationApi:
        """Gamification API (78 operations)."""
        if self._gamification is None:
            self._gamification = GamificationApi(self.http)
        return self._gamification

    @property
    def general_data_protection_regulation(self) -> GeneralDataProtectionRegulationApi:
        """General Data Protection Regulation API (4 operations)."""
        if self._general_data_protection_regulation is None:
            self._general_data_protection_regulation = GeneralDataProtectionRegulationApi(self.http)
        return self._general_data_protection_regulation

    @property
    def geolocation(self) -> GeolocationApi:
        """Geolocation API (4 operations)."""
        if self._geolocation is None:
            self._geolocation = GeolocationApi(self.http)
        return self._geolocation

    @property
    def greetings(self) -> GreetingsApi:
        """Greetings API (19 operations)."""
        if self._greetings is None:
            self._greetings = GreetingsApi(self.http)
        return self._greetings

    @property
    def groups(self) -> GroupsApi:
        """Groups API (14 operations)."""
        if self._groups is None:
            self._groups = GroupsApi(self.http)
        return self._groups

    @property
    def identity_provider(self) -> IdentityProviderApi:
        """Identity Provider API (38 operations)."""
        if self._identity_provider is None:
            self._identity_provider = IdentityProviderApi(self.http)
        return self._identity_provider

    @property
    def infrastructure_as_code(self) -> InfrastructureAsCodeApi:
        """Infrastructure as Code API (5 operations)."""
        if self._infrastructure_as_code is None:
            self._infrastructure_as_code = InfrastructureAsCodeApi(self.http)
        return self._infrastructure_as_code

    @property
    def integrations(self) -> IntegrationsApi:
        """Integrations API (86 operations)."""
        if self._integrations is None:
            self._integrations = IntegrationsApi(self.http)
        return self._integrations

    @property
    def intents(self) -> IntentsApi:
        """Intents API (17 operations)."""
        if self._intents is None:
            self._intents = IntentsApi(self.http)
        return self._intents

    @property
    def journey(self) -> JourneyApi:
        """Journey API (87 operations)."""
        if self._journey is None:
            self._journey = JourneyApi(self.http)
        return self._journey

    @property
    def knowledge(self) -> KnowledgeApi:
        """Knowledge API (130 operations)."""
        if self._knowledge is None:
            self._knowledge = KnowledgeApi(self.http)
        return self._knowledge

    @property
    def language_understanding(self) -> LanguageUnderstandingApi:
        """Language Understanding API (40 operations)."""
        if self._language_understanding is None:
            self._language_understanding = LanguageUnderstandingApi(self.http)
        return self._language_understanding

    @property
    def languages(self) -> LanguagesApi:
        """Languages API (8 operations)."""
        if self._languages is None:
            self._languages = LanguagesApi(self.http)
        return self._languages

    @property
    def learning(self) -> LearningApi:
        """Learning API (37 operations)."""
        if self._learning is None:
            self._learning = LearningApi(self.http)
        return self._learning

    @property
    def license(self) -> LicenseApi:
        """License API (9 operations)."""
        if self._license is None:
            self._license = LicenseApi(self.http)
        return self._license

    @property
    def locations(self) -> LocationsApi:
        """Locations API (8 operations)."""
        if self._locations is None:
            self._locations = LocationsApi(self.http)
        return self._locations

    @property
    def log_capture(self) -> LogCaptureApi:
        """Log Capture API (7 operations)."""
        if self._log_capture is None:
            self._log_capture = LogCaptureApi(self.http)
        return self._log_capture

    @property
    def messaging(self) -> MessagingApi:
        """Messaging API (13 operations)."""
        if self._messaging is None:
            self._messaging = MessagingApi(self.http)
        return self._messaging

    @property
    def notifications(self) -> NotificationsApi:
        """Notifications API (8 operations)."""
        if self._notifications is None:
            self._notifications = NotificationsApi(self.http)
        return self._notifications

    @property
    def oauth(self) -> OauthApi:
        """OAuth API (13 operations)."""
        if self._oauth is None:
            self._oauth = OauthApi(self.http)
        return self._oauth

    @property
    def objects(self) -> ObjectsApi:
        """Objects API (14 operations)."""
        if self._objects is None:
            self._objects = ObjectsApi(self.http)
        return self._objects

    @property
    def operational_events(self) -> OperationalEventsApi:
        """Operational Events API (4 operations)."""
        if self._operational_events is None:
            self._operational_events = OperationalEventsApi(self.http)
        return self._operational_events

    @property
    def organization(self) -> OrganizationApi:
        """Organization API (19 operations)."""
        if self._organization is None:
            self._organization = OrganizationApi(self.http)
        return self._organization

    @property
    def organization_authorization(self) -> OrganizationAuthorizationApi:
        """Organization Authorization API (46 operations)."""
        if self._organization_authorization is None:
            self._organization_authorization = OrganizationAuthorizationApi(self.http)
        return self._organization_authorization

    @property
    def outbound(self) -> OutboundApi:
        """Outbound API (180 operations)."""
        if self._outbound is None:
            self._outbound = OutboundApi(self.http)
        return self._outbound

    @property
    def presence(self) -> PresenceApi:
        """Presence API (27 operations)."""
        if self._presence is None:
            self._presence = PresenceApi(self.http)
        return self._presence

    @property
    def process_automation(self) -> ProcessAutomationApi:
        """Process Automation API (13 operations)."""
        if self._process_automation is None:
            self._process_automation = ProcessAutomationApi(self.http)
        return self._process_automation

    @property
    def quality(self) -> QualityApi:
        """Quality API (76 operations)."""
        if self._quality is None:
            self._quality = QualityApi(self.http)
        return self._quality

    @property
    def recording(self) -> RecordingApi:
        """Recording API (59 operations)."""
        if self._recording is None:
            self._recording = RecordingApi(self.http)
        return self._recording

    @property
    def response_management(self) -> ResponseManagementApi:
        """Response Management API (25 operations)."""
        if self._response_management is None:
            self._response_management = ResponseManagementApi(self.http)
        return self._response_management

    @property
    def routing(self) -> RoutingApi:
        """Routing API (174 operations)."""
        if self._routing is None:
            self._routing = RoutingApi(self.http)
        return self._routing

    @property
    def scim(self) -> ScimApi:
        """SCIM API (30 operations)."""
        if self._scim is None:
            self._scim = ScimApi(self.http)
        return self._scim

    @property
    def screen_monitoring(self) -> ScreenMonitoringApi:
        """Screen Monitoring API (11 operations)."""
        if self._screen_monitoring is None:
            self._screen_monitoring = ScreenMonitoringApi(self.http)
        return self._screen_monitoring

    @property
    def scripts(self) -> ScriptsApi:
        """Scripts API (15 operations)."""
        if self._scripts is None:
            self._scripts = ScriptsApi(self.http)
        return self._scripts

    @property
    def search(self) -> SearchApi:
        """Search API (23 operations)."""
        if self._search is None:
            self._search = SearchApi(self.http)
        return self._search

    @property
    def settings(self) -> SettingsApi:
        """Settings API (14 operations)."""
        if self._settings is None:
            self._settings = SettingsApi(self.http)
        return self._settings

    @property
    def social_media(self) -> SocialMediaApi:
        """Social Media API (49 operations)."""
        if self._social_media is None:
            self._social_media = SocialMediaApi(self.http)
        return self._social_media

    @property
    def speech_text_analytics(self) -> SpeechTextAnalyticsApi:
        """Speech & Text Analytics API (70 operations)."""
        if self._speech_text_analytics is None:
            self._speech_text_analytics = SpeechTextAnalyticsApi(self.http)
        return self._speech_text_analytics

    @property
    def stations(self) -> StationsApi:
        """Stations API (3 operations)."""
        if self._stations is None:
            self._stations = StationsApi(self.http)
        return self._stations

    @property
    def suggest(self) -> SuggestApi:
        """Suggest API (4 operations)."""
        if self._suggest is None:
            self._suggest = SuggestApi(self.http)
        return self._suggest

    @property
    def task_management(self) -> TaskManagementApi:
        """Task Management API (76 operations)."""
        if self._task_management is None:
            self._task_management = TaskManagementApi(self.http)
        return self._task_management

    @property
    def teams(self) -> TeamsApi:
        """Teams API (10 operations)."""
        if self._teams is None:
            self._teams = TeamsApi(self.http)
        return self._teams

    @property
    def telephony(self) -> TelephonyApi:
        """Telephony API (32 operations)."""
        if self._telephony is None:
            self._telephony = TelephonyApi(self.http)
        return self._telephony

    @property
    def telephony_providers_edge(self) -> TelephonyProvidersEdgeApi:
        """Telephony Providers Edge API (129 operations)."""
        if self._telephony_providers_edge is None:
            self._telephony_providers_edge = TelephonyProvidersEdgeApi(self.http)
        return self._telephony_providers_edge

    @property
    def textbots(self) -> TextbotsApi:
        """Textbots API (4 operations)."""
        if self._textbots is None:
            self._textbots = TextbotsApi(self.http)
        return self._textbots

    @property
    def tokens(self) -> TokensApi:
        """Tokens API (6 operations)."""
        if self._tokens is None:
            self._tokens = TokensApi(self.http)
        return self._tokens

    @property
    def uploads(self) -> UploadsApi:
        """Uploads API (11 operations)."""
        if self._uploads is None:
            self._uploads = UploadsApi(self.http)
        return self._uploads

    @property
    def usage(self) -> UsageApi:
        """Usage API (11 operations)."""
        if self._usage is None:
            self._usage = UsageApi(self.http)
        return self._usage

    @property
    def user_recordings(self) -> UserRecordingsApi:
        """User Recordings API (6 operations)."""
        if self._user_recordings is None:
            self._user_recordings = UserRecordingsApi(self.http)
        return self._user_recordings

    @property
    def users(self) -> UsersApi:
        """Users API (130 operations)."""
        if self._users is None:
            self._users = UsersApi(self.http)
        return self._users

    @property
    def users_rules(self) -> UsersRulesApi:
        """Users Rules API (9 operations)."""
        if self._users_rules is None:
            self._users_rules = UsersRulesApi(self.http)
        return self._users_rules

    @property
    def utilities(self) -> UtilitiesApi:
        """Utilities API (4 operations)."""
        if self._utilities is None:
            self._utilities = UtilitiesApi(self.http)
        return self._utilities

    @property
    def virtual_agents(self) -> VirtualAgentsApi:
        """Virtual Agents API (11 operations)."""
        if self._virtual_agents is None:
            self._virtual_agents = VirtualAgentsApi(self.http)
        return self._virtual_agents

    @property
    def voicemail(self) -> VoicemailApi:
        """Voicemail API (27 operations)."""
        if self._voicemail is None:
            self._voicemail = VoicemailApi(self.http)
        return self._voicemail

    @property
    def web_deployments(self) -> WebDeploymentsApi:
        """Web Deployments API (21 operations)."""
        if self._web_deployments is None:
            self._web_deployments = WebDeploymentsApi(self.http)
        return self._web_deployments

    @property
    def webmessaging(self) -> WebmessagingApi:
        """WebMessaging API (4 operations)."""
        if self._webmessaging is None:
            self._webmessaging = WebmessagingApi(self.http)
        return self._webmessaging

    @property
    def workforce_management(self) -> WorkforceManagementApi:
        """Workforce Management API (397 operations)."""
        if self._workforce_management is None:
            self._workforce_management = WorkforceManagementApi(self.http)
        return self._workforce_management


class AsyncGenesysCloudClient:
    """Asynchronous Genesys Cloud API v2 client with lazy properties for all 87 domains."""

    def __init__(
        self,
        http: AsyncGenesysHttpClient | None = None,
        *,
        region: str | None = None,
        token_provider: AsyncTokenProvider | None = None,
        timeout: float = 30.0,
        max_retries: int = 3,
    ) -> None:
        if http is not None:
            self.http = http
        else:
            if not region or token_provider is None:
                raise ValueError("Provide either `http` or both `region` and `token_provider`.")
            self.http = AsyncGenesysHttpClient(
                region=region,
                token_provider=token_provider,
                timeout=timeout,
                max_retries=max_retries,
            )
        self._agent_assistants: AsyncAgentAssistantsApi | None = None
        self._agent_copilot: AsyncAgentCopilotApi | None = None
        self._agent_ui: AsyncAgentUiApi | None = None
        self._ai_studio: AsyncAiStudioApi | None = None
        self._alerting: AsyncAlertingApi | None = None
        self._analytics: AsyncAnalyticsApi | None = None
        self._anomaly_detection: AsyncAnomalyDetectionApi | None = None
        self._architect: AsyncArchitectApi | None = None
        self._assistant_copilot_variations: AsyncAssistantCopilotVariationsApi | None = None
        self._audit: AsyncAuditApi | None = None
        self._authorization: AsyncAuthorizationApi | None = None
        self._background_assistant: AsyncBackgroundAssistantApi | None = None
        self._billing: AsyncBillingApi | None = None
        self._business_rules: AsyncBusinessRulesApi | None = None
        self._carrier_services: AsyncCarrierServicesApi | None = None
        self._case_management: AsyncCaseManagementApi | None = None
        self._chat: AsyncChatApi | None = None
        self._coaching: AsyncCoachingApi | None = None
        self._content_management: AsyncContentManagementApi | None = None
        self._conversations: AsyncConversationsApi | None = None
        self._data_extensions: AsyncDataExtensionsApi | None = None
        self._data_privacy: AsyncDataPrivacyApi | None = None
        self._dependencies: AsyncDependenciesApi | None = None
        self._downloads: AsyncDownloadsApi | None = None
        self._emails: AsyncEmailsApi | None = None
        self._employee_engagement: AsyncEmployeeEngagementApi | None = None
        self._events: AsyncEventsApi | None = None
        self._external_contacts: AsyncExternalContactsApi | None = None
        self._fax: AsyncFaxApi | None = None
        self._flows: AsyncFlowsApi | None = None
        self._gamification: AsyncGamificationApi | None = None
        self._general_data_protection_regulation: AsyncGeneralDataProtectionRegulationApi | None = None
        self._geolocation: AsyncGeolocationApi | None = None
        self._greetings: AsyncGreetingsApi | None = None
        self._groups: AsyncGroupsApi | None = None
        self._identity_provider: AsyncIdentityProviderApi | None = None
        self._infrastructure_as_code: AsyncInfrastructureAsCodeApi | None = None
        self._integrations: AsyncIntegrationsApi | None = None
        self._intents: AsyncIntentsApi | None = None
        self._journey: AsyncJourneyApi | None = None
        self._knowledge: AsyncKnowledgeApi | None = None
        self._language_understanding: AsyncLanguageUnderstandingApi | None = None
        self._languages: AsyncLanguagesApi | None = None
        self._learning: AsyncLearningApi | None = None
        self._license: AsyncLicenseApi | None = None
        self._locations: AsyncLocationsApi | None = None
        self._log_capture: AsyncLogCaptureApi | None = None
        self._messaging: AsyncMessagingApi | None = None
        self._notifications: AsyncNotificationsApi | None = None
        self._oauth: AsyncOauthApi | None = None
        self._objects: AsyncObjectsApi | None = None
        self._operational_events: AsyncOperationalEventsApi | None = None
        self._organization: AsyncOrganizationApi | None = None
        self._organization_authorization: AsyncOrganizationAuthorizationApi | None = None
        self._outbound: AsyncOutboundApi | None = None
        self._presence: AsyncPresenceApi | None = None
        self._process_automation: AsyncProcessAutomationApi | None = None
        self._quality: AsyncQualityApi | None = None
        self._recording: AsyncRecordingApi | None = None
        self._response_management: AsyncResponseManagementApi | None = None
        self._routing: AsyncRoutingApi | None = None
        self._scim: AsyncScimApi | None = None
        self._screen_monitoring: AsyncScreenMonitoringApi | None = None
        self._scripts: AsyncScriptsApi | None = None
        self._search: AsyncSearchApi | None = None
        self._settings: AsyncSettingsApi | None = None
        self._social_media: AsyncSocialMediaApi | None = None
        self._speech_text_analytics: AsyncSpeechTextAnalyticsApi | None = None
        self._stations: AsyncStationsApi | None = None
        self._suggest: AsyncSuggestApi | None = None
        self._task_management: AsyncTaskManagementApi | None = None
        self._teams: AsyncTeamsApi | None = None
        self._telephony: AsyncTelephonyApi | None = None
        self._telephony_providers_edge: AsyncTelephonyProvidersEdgeApi | None = None
        self._textbots: AsyncTextbotsApi | None = None
        self._tokens: AsyncTokensApi | None = None
        self._uploads: AsyncUploadsApi | None = None
        self._usage: AsyncUsageApi | None = None
        self._user_recordings: AsyncUserRecordingsApi | None = None
        self._users: AsyncUsersApi | None = None
        self._users_rules: AsyncUsersRulesApi | None = None
        self._utilities: AsyncUtilitiesApi | None = None
        self._virtual_agents: AsyncVirtualAgentsApi | None = None
        self._voicemail: AsyncVoicemailApi | None = None
        self._web_deployments: AsyncWebDeploymentsApi | None = None
        self._webmessaging: AsyncWebmessagingApi | None = None
        self._workforce_management: AsyncWorkforceManagementApi | None = None

    @classmethod
    def from_client_credentials(
        cls,
        *,
        region: str,
        client_id: str,
        client_secret: str,
        timeout: float = 30.0,
        max_retries: int = 3,
    ) -> AsyncGenesysCloudClient:
        provider = AsyncClientCredentialsTokenProvider(
            region=region, client_id=client_id, client_secret=client_secret
        )
        return cls(
            region=region,
            token_provider=provider,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def aclose(self) -> None:
        await self.http.aclose()

    async def __aenter__(self) -> AsyncGenesysCloudClient:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.aclose()

    @property
    def agent_assistants(self) -> AsyncAgentAssistantsApi:
        """Agent Assistants API (23 operations)."""
        if self._agent_assistants is None:
            self._agent_assistants = AsyncAgentAssistantsApi(self.http)
        return self._agent_assistants

    @property
    def agent_copilot(self) -> AsyncAgentCopilotApi:
        """Agent Copilot API (3 operations)."""
        if self._agent_copilot is None:
            self._agent_copilot = AsyncAgentCopilotApi(self.http)
        return self._agent_copilot

    @property
    def agent_ui(self) -> AsyncAgentUiApi:
        """Agent UI API (4 operations)."""
        if self._agent_ui is None:
            self._agent_ui = AsyncAgentUiApi(self.http)
        return self._agent_ui

    @property
    def ai_studio(self) -> AsyncAiStudioApi:
        """AI Studio API (43 operations)."""
        if self._ai_studio is None:
            self._ai_studio = AsyncAiStudioApi(self.http)
        return self._ai_studio

    @property
    def alerting(self) -> AsyncAlertingApi:
        """Alerting API (15 operations)."""
        if self._alerting is None:
            self._alerting = AsyncAlertingApi(self.http)
        return self._alerting

    @property
    def analytics(self) -> AsyncAnalyticsApi:
        """Analytics API (143 operations)."""
        if self._analytics is None:
            self._analytics = AsyncAnalyticsApi(self.http)
        return self._analytics

    @property
    def anomaly_detection(self) -> AsyncAnomalyDetectionApi:
        """Anomaly Detection API (12 operations)."""
        if self._anomaly_detection is None:
            self._anomaly_detection = AsyncAnomalyDetectionApi(self.http)
        return self._anomaly_detection

    @property
    def architect(self) -> AsyncArchitectApi:
        """Architect API (150 operations)."""
        if self._architect is None:
            self._architect = AsyncArchitectApi(self.http)
        return self._architect

    @property
    def assistant_copilot_variations(self) -> AsyncAssistantCopilotVariationsApi:
        """Assistant Copilot Variations API (5 operations)."""
        if self._assistant_copilot_variations is None:
            self._assistant_copilot_variations = AsyncAssistantCopilotVariationsApi(self.http)
        return self._assistant_copilot_variations

    @property
    def audit(self) -> AsyncAuditApi:
        """Audit API (7 operations)."""
        if self._audit is None:
            self._audit = AsyncAuditApi(self.http)
        return self._audit

    @property
    def authorization(self) -> AsyncAuthorizationApi:
        """Authorization API (63 operations)."""
        if self._authorization is None:
            self._authorization = AsyncAuthorizationApi(self.http)
        return self._authorization

    @property
    def background_assistant(self) -> AsyncBackgroundAssistantApi:
        """Background Assistant API (1 operations)."""
        if self._background_assistant is None:
            self._background_assistant = AsyncBackgroundAssistantApi(self.http)
        return self._background_assistant

    @property
    def billing(self) -> AsyncBillingApi:
        """Billing API (3 operations)."""
        if self._billing is None:
            self._billing = AsyncBillingApi(self.http)
        return self._billing

    @property
    def business_rules(self) -> AsyncBusinessRulesApi:
        """Business Rules API (46 operations)."""
        if self._business_rules is None:
            self._business_rules = AsyncBusinessRulesApi(self.http)
        return self._business_rules

    @property
    def carrier_services(self) -> AsyncCarrierServicesApi:
        """Carrier Services API (2 operations)."""
        if self._carrier_services is None:
            self._carrier_services = AsyncCarrierServicesApi(self.http)
        return self._carrier_services

    @property
    def case_management(self) -> AsyncCaseManagementApi:
        """Case Management API (50 operations)."""
        if self._case_management is None:
            self._case_management = AsyncCaseManagementApi(self.http)
        return self._case_management

    @property
    def chat(self) -> AsyncChatApi:
        """Chat API (34 operations)."""
        if self._chat is None:
            self._chat = AsyncChatApi(self.http)
        return self._chat

    @property
    def coaching(self) -> AsyncCoachingApi:
        """Coaching API (21 operations)."""
        if self._coaching is None:
            self._coaching = AsyncCoachingApi(self.http)
        return self._coaching

    @property
    def content_management(self) -> AsyncContentManagementApi:
        """Content Management API (36 operations)."""
        if self._content_management is None:
            self._content_management = AsyncContentManagementApi(self.http)
        return self._content_management

    @property
    def conversations(self) -> AsyncConversationsApi:
        """Conversations API (309 operations)."""
        if self._conversations is None:
            self._conversations = AsyncConversationsApi(self.http)
        return self._conversations

    @property
    def data_extensions(self) -> AsyncDataExtensionsApi:
        """Data Extensions API (3 operations)."""
        if self._data_extensions is None:
            self._data_extensions = AsyncDataExtensionsApi(self.http)
        return self._data_extensions

    @property
    def data_privacy(self) -> AsyncDataPrivacyApi:
        """Data Privacy API (6 operations)."""
        if self._data_privacy is None:
            self._data_privacy = AsyncDataPrivacyApi(self.http)
        return self._data_privacy

    @property
    def dependencies(self) -> AsyncDependenciesApi:
        """Dependencies API (3 operations)."""
        if self._dependencies is None:
            self._dependencies = AsyncDependenciesApi(self.http)
        return self._dependencies

    @property
    def downloads(self) -> AsyncDownloadsApi:
        """Downloads API (1 operations)."""
        if self._downloads is None:
            self._downloads = AsyncDownloadsApi(self.http)
        return self._downloads

    @property
    def emails(self) -> AsyncEmailsApi:
        """Emails API (5 operations)."""
        if self._emails is None:
            self._emails = AsyncEmailsApi(self.http)
        return self._emails

    @property
    def employee_engagement(self) -> AsyncEmployeeEngagementApi:
        """Employee Engagement API (6 operations)."""
        if self._employee_engagement is None:
            self._employee_engagement = AsyncEmployeeEngagementApi(self.http)
        return self._employee_engagement

    @property
    def events(self) -> AsyncEventsApi:
        """Events API (4 operations)."""
        if self._events is None:
            self._events = AsyncEventsApi(self.http)
        return self._events

    @property
    def external_contacts(self) -> AsyncExternalContactsApi:
        """External Contacts API (145 operations)."""
        if self._external_contacts is None:
            self._external_contacts = AsyncExternalContactsApi(self.http)
        return self._external_contacts

    @property
    def fax(self) -> AsyncFaxApi:
        """Fax API (9 operations)."""
        if self._fax is None:
            self._fax = AsyncFaxApi(self.http)
        return self._fax

    @property
    def flows(self) -> AsyncFlowsApi:
        """Flows API (7 operations)."""
        if self._flows is None:
            self._flows = AsyncFlowsApi(self.http)
        return self._flows

    @property
    def gamification(self) -> AsyncGamificationApi:
        """Gamification API (78 operations)."""
        if self._gamification is None:
            self._gamification = AsyncGamificationApi(self.http)
        return self._gamification

    @property
    def general_data_protection_regulation(self) -> AsyncGeneralDataProtectionRegulationApi:
        """General Data Protection Regulation API (4 operations)."""
        if self._general_data_protection_regulation is None:
            self._general_data_protection_regulation = AsyncGeneralDataProtectionRegulationApi(self.http)
        return self._general_data_protection_regulation

    @property
    def geolocation(self) -> AsyncGeolocationApi:
        """Geolocation API (4 operations)."""
        if self._geolocation is None:
            self._geolocation = AsyncGeolocationApi(self.http)
        return self._geolocation

    @property
    def greetings(self) -> AsyncGreetingsApi:
        """Greetings API (19 operations)."""
        if self._greetings is None:
            self._greetings = AsyncGreetingsApi(self.http)
        return self._greetings

    @property
    def groups(self) -> AsyncGroupsApi:
        """Groups API (14 operations)."""
        if self._groups is None:
            self._groups = AsyncGroupsApi(self.http)
        return self._groups

    @property
    def identity_provider(self) -> AsyncIdentityProviderApi:
        """Identity Provider API (38 operations)."""
        if self._identity_provider is None:
            self._identity_provider = AsyncIdentityProviderApi(self.http)
        return self._identity_provider

    @property
    def infrastructure_as_code(self) -> AsyncInfrastructureAsCodeApi:
        """Infrastructure as Code API (5 operations)."""
        if self._infrastructure_as_code is None:
            self._infrastructure_as_code = AsyncInfrastructureAsCodeApi(self.http)
        return self._infrastructure_as_code

    @property
    def integrations(self) -> AsyncIntegrationsApi:
        """Integrations API (86 operations)."""
        if self._integrations is None:
            self._integrations = AsyncIntegrationsApi(self.http)
        return self._integrations

    @property
    def intents(self) -> AsyncIntentsApi:
        """Intents API (17 operations)."""
        if self._intents is None:
            self._intents = AsyncIntentsApi(self.http)
        return self._intents

    @property
    def journey(self) -> AsyncJourneyApi:
        """Journey API (87 operations)."""
        if self._journey is None:
            self._journey = AsyncJourneyApi(self.http)
        return self._journey

    @property
    def knowledge(self) -> AsyncKnowledgeApi:
        """Knowledge API (130 operations)."""
        if self._knowledge is None:
            self._knowledge = AsyncKnowledgeApi(self.http)
        return self._knowledge

    @property
    def language_understanding(self) -> AsyncLanguageUnderstandingApi:
        """Language Understanding API (40 operations)."""
        if self._language_understanding is None:
            self._language_understanding = AsyncLanguageUnderstandingApi(self.http)
        return self._language_understanding

    @property
    def languages(self) -> AsyncLanguagesApi:
        """Languages API (8 operations)."""
        if self._languages is None:
            self._languages = AsyncLanguagesApi(self.http)
        return self._languages

    @property
    def learning(self) -> AsyncLearningApi:
        """Learning API (37 operations)."""
        if self._learning is None:
            self._learning = AsyncLearningApi(self.http)
        return self._learning

    @property
    def license(self) -> AsyncLicenseApi:
        """License API (9 operations)."""
        if self._license is None:
            self._license = AsyncLicenseApi(self.http)
        return self._license

    @property
    def locations(self) -> AsyncLocationsApi:
        """Locations API (8 operations)."""
        if self._locations is None:
            self._locations = AsyncLocationsApi(self.http)
        return self._locations

    @property
    def log_capture(self) -> AsyncLogCaptureApi:
        """Log Capture API (7 operations)."""
        if self._log_capture is None:
            self._log_capture = AsyncLogCaptureApi(self.http)
        return self._log_capture

    @property
    def messaging(self) -> AsyncMessagingApi:
        """Messaging API (13 operations)."""
        if self._messaging is None:
            self._messaging = AsyncMessagingApi(self.http)
        return self._messaging

    @property
    def notifications(self) -> AsyncNotificationsApi:
        """Notifications API (8 operations)."""
        if self._notifications is None:
            self._notifications = AsyncNotificationsApi(self.http)
        return self._notifications

    @property
    def oauth(self) -> AsyncOauthApi:
        """OAuth API (13 operations)."""
        if self._oauth is None:
            self._oauth = AsyncOauthApi(self.http)
        return self._oauth

    @property
    def objects(self) -> AsyncObjectsApi:
        """Objects API (14 operations)."""
        if self._objects is None:
            self._objects = AsyncObjectsApi(self.http)
        return self._objects

    @property
    def operational_events(self) -> AsyncOperationalEventsApi:
        """Operational Events API (4 operations)."""
        if self._operational_events is None:
            self._operational_events = AsyncOperationalEventsApi(self.http)
        return self._operational_events

    @property
    def organization(self) -> AsyncOrganizationApi:
        """Organization API (19 operations)."""
        if self._organization is None:
            self._organization = AsyncOrganizationApi(self.http)
        return self._organization

    @property
    def organization_authorization(self) -> AsyncOrganizationAuthorizationApi:
        """Organization Authorization API (46 operations)."""
        if self._organization_authorization is None:
            self._organization_authorization = AsyncOrganizationAuthorizationApi(self.http)
        return self._organization_authorization

    @property
    def outbound(self) -> AsyncOutboundApi:
        """Outbound API (180 operations)."""
        if self._outbound is None:
            self._outbound = AsyncOutboundApi(self.http)
        return self._outbound

    @property
    def presence(self) -> AsyncPresenceApi:
        """Presence API (27 operations)."""
        if self._presence is None:
            self._presence = AsyncPresenceApi(self.http)
        return self._presence

    @property
    def process_automation(self) -> AsyncProcessAutomationApi:
        """Process Automation API (13 operations)."""
        if self._process_automation is None:
            self._process_automation = AsyncProcessAutomationApi(self.http)
        return self._process_automation

    @property
    def quality(self) -> AsyncQualityApi:
        """Quality API (76 operations)."""
        if self._quality is None:
            self._quality = AsyncQualityApi(self.http)
        return self._quality

    @property
    def recording(self) -> AsyncRecordingApi:
        """Recording API (59 operations)."""
        if self._recording is None:
            self._recording = AsyncRecordingApi(self.http)
        return self._recording

    @property
    def response_management(self) -> AsyncResponseManagementApi:
        """Response Management API (25 operations)."""
        if self._response_management is None:
            self._response_management = AsyncResponseManagementApi(self.http)
        return self._response_management

    @property
    def routing(self) -> AsyncRoutingApi:
        """Routing API (174 operations)."""
        if self._routing is None:
            self._routing = AsyncRoutingApi(self.http)
        return self._routing

    @property
    def scim(self) -> AsyncScimApi:
        """SCIM API (30 operations)."""
        if self._scim is None:
            self._scim = AsyncScimApi(self.http)
        return self._scim

    @property
    def screen_monitoring(self) -> AsyncScreenMonitoringApi:
        """Screen Monitoring API (11 operations)."""
        if self._screen_monitoring is None:
            self._screen_monitoring = AsyncScreenMonitoringApi(self.http)
        return self._screen_monitoring

    @property
    def scripts(self) -> AsyncScriptsApi:
        """Scripts API (15 operations)."""
        if self._scripts is None:
            self._scripts = AsyncScriptsApi(self.http)
        return self._scripts

    @property
    def search(self) -> AsyncSearchApi:
        """Search API (23 operations)."""
        if self._search is None:
            self._search = AsyncSearchApi(self.http)
        return self._search

    @property
    def settings(self) -> AsyncSettingsApi:
        """Settings API (14 operations)."""
        if self._settings is None:
            self._settings = AsyncSettingsApi(self.http)
        return self._settings

    @property
    def social_media(self) -> AsyncSocialMediaApi:
        """Social Media API (49 operations)."""
        if self._social_media is None:
            self._social_media = AsyncSocialMediaApi(self.http)
        return self._social_media

    @property
    def speech_text_analytics(self) -> AsyncSpeechTextAnalyticsApi:
        """Speech & Text Analytics API (70 operations)."""
        if self._speech_text_analytics is None:
            self._speech_text_analytics = AsyncSpeechTextAnalyticsApi(self.http)
        return self._speech_text_analytics

    @property
    def stations(self) -> AsyncStationsApi:
        """Stations API (3 operations)."""
        if self._stations is None:
            self._stations = AsyncStationsApi(self.http)
        return self._stations

    @property
    def suggest(self) -> AsyncSuggestApi:
        """Suggest API (4 operations)."""
        if self._suggest is None:
            self._suggest = AsyncSuggestApi(self.http)
        return self._suggest

    @property
    def task_management(self) -> AsyncTaskManagementApi:
        """Task Management API (76 operations)."""
        if self._task_management is None:
            self._task_management = AsyncTaskManagementApi(self.http)
        return self._task_management

    @property
    def teams(self) -> AsyncTeamsApi:
        """Teams API (10 operations)."""
        if self._teams is None:
            self._teams = AsyncTeamsApi(self.http)
        return self._teams

    @property
    def telephony(self) -> AsyncTelephonyApi:
        """Telephony API (32 operations)."""
        if self._telephony is None:
            self._telephony = AsyncTelephonyApi(self.http)
        return self._telephony

    @property
    def telephony_providers_edge(self) -> AsyncTelephonyProvidersEdgeApi:
        """Telephony Providers Edge API (129 operations)."""
        if self._telephony_providers_edge is None:
            self._telephony_providers_edge = AsyncTelephonyProvidersEdgeApi(self.http)
        return self._telephony_providers_edge

    @property
    def textbots(self) -> AsyncTextbotsApi:
        """Textbots API (4 operations)."""
        if self._textbots is None:
            self._textbots = AsyncTextbotsApi(self.http)
        return self._textbots

    @property
    def tokens(self) -> AsyncTokensApi:
        """Tokens API (6 operations)."""
        if self._tokens is None:
            self._tokens = AsyncTokensApi(self.http)
        return self._tokens

    @property
    def uploads(self) -> AsyncUploadsApi:
        """Uploads API (11 operations)."""
        if self._uploads is None:
            self._uploads = AsyncUploadsApi(self.http)
        return self._uploads

    @property
    def usage(self) -> AsyncUsageApi:
        """Usage API (11 operations)."""
        if self._usage is None:
            self._usage = AsyncUsageApi(self.http)
        return self._usage

    @property
    def user_recordings(self) -> AsyncUserRecordingsApi:
        """User Recordings API (6 operations)."""
        if self._user_recordings is None:
            self._user_recordings = AsyncUserRecordingsApi(self.http)
        return self._user_recordings

    @property
    def users(self) -> AsyncUsersApi:
        """Users API (130 operations)."""
        if self._users is None:
            self._users = AsyncUsersApi(self.http)
        return self._users

    @property
    def users_rules(self) -> AsyncUsersRulesApi:
        """Users Rules API (9 operations)."""
        if self._users_rules is None:
            self._users_rules = AsyncUsersRulesApi(self.http)
        return self._users_rules

    @property
    def utilities(self) -> AsyncUtilitiesApi:
        """Utilities API (4 operations)."""
        if self._utilities is None:
            self._utilities = AsyncUtilitiesApi(self.http)
        return self._utilities

    @property
    def virtual_agents(self) -> AsyncVirtualAgentsApi:
        """Virtual Agents API (11 operations)."""
        if self._virtual_agents is None:
            self._virtual_agents = AsyncVirtualAgentsApi(self.http)
        return self._virtual_agents

    @property
    def voicemail(self) -> AsyncVoicemailApi:
        """Voicemail API (27 operations)."""
        if self._voicemail is None:
            self._voicemail = AsyncVoicemailApi(self.http)
        return self._voicemail

    @property
    def web_deployments(self) -> AsyncWebDeploymentsApi:
        """Web Deployments API (21 operations)."""
        if self._web_deployments is None:
            self._web_deployments = AsyncWebDeploymentsApi(self.http)
        return self._web_deployments

    @property
    def webmessaging(self) -> AsyncWebmessagingApi:
        """WebMessaging API (4 operations)."""
        if self._webmessaging is None:
            self._webmessaging = AsyncWebmessagingApi(self.http)
        return self._webmessaging

    @property
    def workforce_management(self) -> AsyncWorkforceManagementApi:
        """Workforce Management API (397 operations)."""
        if self._workforce_management is None:
            self._workforce_management = AsyncWorkforceManagementApi(self.http)
        return self._workforce_management

__all__ = ["AsyncGenesysCloudClient", "GenesysCloudClient"]
