/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Unified lazy-instantiated client covering all 87 Genesys Cloud Public API v2 domains.

import { GenesysHttpClient, type GenesysHttpClientOptions } from "../core/client.js";
import { AgentAssistantsApi } from "./domains/agent-assistants.js";
import { AgentCopilotApi } from "./domains/agent-copilot.js";
import { AgentUiApi } from "./domains/agent-ui.js";
import { AiStudioApi } from "./domains/ai-studio.js";
import { AlertingApi } from "./domains/alerting.js";
import { AnalyticsApi } from "./domains/analytics.js";
import { AnomalyDetectionApi } from "./domains/anomaly-detection.js";
import { ArchitectApi } from "./domains/architect.js";
import { AssistantCopilotVariationsApi } from "./domains/assistant-copilot-variations.js";
import { AuditApi } from "./domains/audit.js";
import { AuthorizationApi } from "./domains/authorization.js";
import { BackgroundAssistantApi } from "./domains/background-assistant.js";
import { BillingApi } from "./domains/billing.js";
import { BusinessRulesApi } from "./domains/business-rules.js";
import { CarrierServicesApi } from "./domains/carrier-services.js";
import { CaseManagementApi } from "./domains/case-management.js";
import { ChatApi } from "./domains/chat.js";
import { CoachingApi } from "./domains/coaching.js";
import { ContentManagementApi } from "./domains/content-management.js";
import { ConversationsApi } from "./domains/conversations.js";
import { DataExtensionsApi } from "./domains/data-extensions.js";
import { DataPrivacyApi } from "./domains/data-privacy.js";
import { DependenciesApi } from "./domains/dependencies.js";
import { DownloadsApi } from "./domains/downloads.js";
import { EmailsApi } from "./domains/emails.js";
import { EmployeeEngagementApi } from "./domains/employee-engagement.js";
import { EventsApi } from "./domains/events.js";
import { ExternalContactsApi } from "./domains/external-contacts.js";
import { FaxApi } from "./domains/fax.js";
import { FlowsApi } from "./domains/flows.js";
import { GamificationApi } from "./domains/gamification.js";
import { GeneralDataProtectionRegulationApi } from "./domains/general-data-protection-regulation.js";
import { GeolocationApi } from "./domains/geolocation.js";
import { GreetingsApi } from "./domains/greetings.js";
import { GroupsApi } from "./domains/groups.js";
import { IdentityProviderApi } from "./domains/identity-provider.js";
import { InfrastructureAsCodeApi } from "./domains/infrastructure-as-code.js";
import { IntegrationsApi } from "./domains/integrations.js";
import { IntentsApi } from "./domains/intents.js";
import { JourneyApi } from "./domains/journey.js";
import { KnowledgeApi } from "./domains/knowledge.js";
import { LanguageUnderstandingApi } from "./domains/language-understanding.js";
import { LanguagesApi } from "./domains/languages.js";
import { LearningApi } from "./domains/learning.js";
import { LicenseApi } from "./domains/license.js";
import { LocationsApi } from "./domains/locations.js";
import { LogCaptureApi } from "./domains/log-capture.js";
import { MessagingApi } from "./domains/messaging.js";
import { NotificationsApi } from "./domains/notifications.js";
import { OauthApi } from "./domains/oauth.js";
import { ObjectsApi } from "./domains/objects.js";
import { OperationalEventsApi } from "./domains/operational-events.js";
import { OrganizationApi } from "./domains/organization.js";
import { OrganizationAuthorizationApi } from "./domains/organization-authorization.js";
import { OutboundApi } from "./domains/outbound.js";
import { PresenceApi } from "./domains/presence.js";
import { ProcessAutomationApi } from "./domains/process-automation.js";
import { QualityApi } from "./domains/quality.js";
import { RecordingApi } from "./domains/recording.js";
import { ResponseManagementApi } from "./domains/response-management.js";
import { RoutingApi } from "./domains/routing.js";
import { ScimApi } from "./domains/scim.js";
import { ScreenMonitoringApi } from "./domains/screen-monitoring.js";
import { ScriptsApi } from "./domains/scripts.js";
import { SearchApi } from "./domains/search.js";
import { SettingsApi } from "./domains/settings.js";
import { SocialMediaApi } from "./domains/social-media.js";
import { SpeechTextAnalyticsApi } from "./domains/speech-text-analytics.js";
import { StationsApi } from "./domains/stations.js";
import { SuggestApi } from "./domains/suggest.js";
import { TaskManagementApi } from "./domains/task-management.js";
import { TeamsApi } from "./domains/teams.js";
import { TelephonyApi } from "./domains/telephony.js";
import { TelephonyProvidersEdgeApi } from "./domains/telephony-providers-edge.js";
import { TextbotsApi } from "./domains/textbots.js";
import { TokensApi } from "./domains/tokens.js";
import { UploadsApi } from "./domains/uploads.js";
import { UsageApi } from "./domains/usage.js";
import { UserRecordingsApi } from "./domains/user-recordings.js";
import { UsersApi } from "./domains/users.js";
import { UsersRulesApi } from "./domains/users-rules.js";
import { UtilitiesApi } from "./domains/utilities.js";
import { VirtualAgentsApi } from "./domains/virtual-agents.js";
import { VoicemailApi } from "./domains/voicemail.js";
import { WebDeploymentsApi } from "./domains/web-deployments.js";
import { WebmessagingApi } from "./domains/webmessaging.js";
import { WorkforceManagementApi } from "./domains/workforce-management.js";

/**
 * Unified Genesys Cloud Platform API v2 client with lazy getters for all 87 API domains.
 *
 * Individual domain classes are only instantiated on first property access.
 */
export class GenesysCloudClient {
  readonly http: GenesysHttpClient;

  private _agentAssistants?: AgentAssistantsApi;
  private _agentCopilot?: AgentCopilotApi;
  private _agentUi?: AgentUiApi;
  private _aiStudio?: AiStudioApi;
  private _alerting?: AlertingApi;
  private _analytics?: AnalyticsApi;
  private _anomalyDetection?: AnomalyDetectionApi;
  private _architect?: ArchitectApi;
  private _assistantCopilotVariations?: AssistantCopilotVariationsApi;
  private _audit?: AuditApi;
  private _authorization?: AuthorizationApi;
  private _backgroundAssistant?: BackgroundAssistantApi;
  private _billing?: BillingApi;
  private _businessRules?: BusinessRulesApi;
  private _carrierServices?: CarrierServicesApi;
  private _caseManagement?: CaseManagementApi;
  private _chat?: ChatApi;
  private _coaching?: CoachingApi;
  private _contentManagement?: ContentManagementApi;
  private _conversations?: ConversationsApi;
  private _dataExtensions?: DataExtensionsApi;
  private _dataPrivacy?: DataPrivacyApi;
  private _dependencies?: DependenciesApi;
  private _downloads?: DownloadsApi;
  private _emails?: EmailsApi;
  private _employeeEngagement?: EmployeeEngagementApi;
  private _events?: EventsApi;
  private _externalContacts?: ExternalContactsApi;
  private _fax?: FaxApi;
  private _flows?: FlowsApi;
  private _gamification?: GamificationApi;
  private _generalDataProtectionRegulation?: GeneralDataProtectionRegulationApi;
  private _geolocation?: GeolocationApi;
  private _greetings?: GreetingsApi;
  private _groups?: GroupsApi;
  private _identityProvider?: IdentityProviderApi;
  private _infrastructureAsCode?: InfrastructureAsCodeApi;
  private _integrations?: IntegrationsApi;
  private _intents?: IntentsApi;
  private _journey?: JourneyApi;
  private _knowledge?: KnowledgeApi;
  private _languageUnderstanding?: LanguageUnderstandingApi;
  private _languages?: LanguagesApi;
  private _learning?: LearningApi;
  private _license?: LicenseApi;
  private _locations?: LocationsApi;
  private _logCapture?: LogCaptureApi;
  private _messaging?: MessagingApi;
  private _notifications?: NotificationsApi;
  private _oauth?: OauthApi;
  private _objects?: ObjectsApi;
  private _operationalEvents?: OperationalEventsApi;
  private _organization?: OrganizationApi;
  private _organizationAuthorization?: OrganizationAuthorizationApi;
  private _outbound?: OutboundApi;
  private _presence?: PresenceApi;
  private _processAutomation?: ProcessAutomationApi;
  private _quality?: QualityApi;
  private _recording?: RecordingApi;
  private _responseManagement?: ResponseManagementApi;
  private _routing?: RoutingApi;
  private _scim?: ScimApi;
  private _screenMonitoring?: ScreenMonitoringApi;
  private _scripts?: ScriptsApi;
  private _search?: SearchApi;
  private _settings?: SettingsApi;
  private _socialMedia?: SocialMediaApi;
  private _speechTextAnalytics?: SpeechTextAnalyticsApi;
  private _stations?: StationsApi;
  private _suggest?: SuggestApi;
  private _taskManagement?: TaskManagementApi;
  private _teams?: TeamsApi;
  private _telephony?: TelephonyApi;
  private _telephonyProvidersEdge?: TelephonyProvidersEdgeApi;
  private _textbots?: TextbotsApi;
  private _tokens?: TokensApi;
  private _uploads?: UploadsApi;
  private _usage?: UsageApi;
  private _userRecordings?: UserRecordingsApi;
  private _users?: UsersApi;
  private _usersRules?: UsersRulesApi;
  private _utilities?: UtilitiesApi;
  private _virtualAgents?: VirtualAgentsApi;
  private _voicemail?: VoicemailApi;
  private _webDeployments?: WebDeploymentsApi;
  private _webmessaging?: WebmessagingApi;
  private _workforceManagement?: WorkforceManagementApi;

  constructor(optionsOrHttp: GenesysHttpClientOptions | GenesysHttpClient) {
    this.http = optionsOrHttp instanceof GenesysHttpClient ? optionsOrHttp : new GenesysHttpClient(optionsOrHttp);
  }

  /** Agent Assistants API (23 operations) */
  get agentAssistants(): AgentAssistantsApi {
    return (this._agentAssistants ??= new AgentAssistantsApi(this.http));
  }

  /** Agent Copilot API (3 operations) */
  get agentCopilot(): AgentCopilotApi {
    return (this._agentCopilot ??= new AgentCopilotApi(this.http));
  }

  /** Agent UI API (4 operations) */
  get agentUi(): AgentUiApi {
    return (this._agentUi ??= new AgentUiApi(this.http));
  }

  /** AI Studio API (43 operations) */
  get aiStudio(): AiStudioApi {
    return (this._aiStudio ??= new AiStudioApi(this.http));
  }

  /** Alerting API (15 operations) */
  get alerting(): AlertingApi {
    return (this._alerting ??= new AlertingApi(this.http));
  }

  /** Analytics API (143 operations) */
  get analytics(): AnalyticsApi {
    return (this._analytics ??= new AnalyticsApi(this.http));
  }

  /** Anomaly Detection API (12 operations) */
  get anomalyDetection(): AnomalyDetectionApi {
    return (this._anomalyDetection ??= new AnomalyDetectionApi(this.http));
  }

  /** Architect API (150 operations) */
  get architect(): ArchitectApi {
    return (this._architect ??= new ArchitectApi(this.http));
  }

  /** Assistant Copilot Variations API (5 operations) */
  get assistantCopilotVariations(): AssistantCopilotVariationsApi {
    return (this._assistantCopilotVariations ??= new AssistantCopilotVariationsApi(this.http));
  }

  /** Audit API (7 operations) */
  get audit(): AuditApi {
    return (this._audit ??= new AuditApi(this.http));
  }

  /** Authorization API (63 operations) */
  get authorization(): AuthorizationApi {
    return (this._authorization ??= new AuthorizationApi(this.http));
  }

  /** Background Assistant API (1 operations) */
  get backgroundAssistant(): BackgroundAssistantApi {
    return (this._backgroundAssistant ??= new BackgroundAssistantApi(this.http));
  }

  /** Billing API (3 operations) */
  get billing(): BillingApi {
    return (this._billing ??= new BillingApi(this.http));
  }

  /** Business Rules API (46 operations) */
  get businessRules(): BusinessRulesApi {
    return (this._businessRules ??= new BusinessRulesApi(this.http));
  }

  /** Carrier Services API (2 operations) */
  get carrierServices(): CarrierServicesApi {
    return (this._carrierServices ??= new CarrierServicesApi(this.http));
  }

  /** Case Management API (50 operations) */
  get caseManagement(): CaseManagementApi {
    return (this._caseManagement ??= new CaseManagementApi(this.http));
  }

  /** Chat API (34 operations) */
  get chat(): ChatApi {
    return (this._chat ??= new ChatApi(this.http));
  }

  /** Coaching API (21 operations) */
  get coaching(): CoachingApi {
    return (this._coaching ??= new CoachingApi(this.http));
  }

  /** Content Management API (36 operations) */
  get contentManagement(): ContentManagementApi {
    return (this._contentManagement ??= new ContentManagementApi(this.http));
  }

  /** Conversations API (309 operations) */
  get conversations(): ConversationsApi {
    return (this._conversations ??= new ConversationsApi(this.http));
  }

  /** Data Extensions API (3 operations) */
  get dataExtensions(): DataExtensionsApi {
    return (this._dataExtensions ??= new DataExtensionsApi(this.http));
  }

  /** Data Privacy API (6 operations) */
  get dataPrivacy(): DataPrivacyApi {
    return (this._dataPrivacy ??= new DataPrivacyApi(this.http));
  }

  /** Dependencies API (3 operations) */
  get dependencies(): DependenciesApi {
    return (this._dependencies ??= new DependenciesApi(this.http));
  }

  /** Downloads API (1 operations) */
  get downloads(): DownloadsApi {
    return (this._downloads ??= new DownloadsApi(this.http));
  }

  /** Emails API (5 operations) */
  get emails(): EmailsApi {
    return (this._emails ??= new EmailsApi(this.http));
  }

  /** Employee Engagement API (6 operations) */
  get employeeEngagement(): EmployeeEngagementApi {
    return (this._employeeEngagement ??= new EmployeeEngagementApi(this.http));
  }

  /** Events API (4 operations) */
  get events(): EventsApi {
    return (this._events ??= new EventsApi(this.http));
  }

  /** External Contacts API (145 operations) */
  get externalContacts(): ExternalContactsApi {
    return (this._externalContacts ??= new ExternalContactsApi(this.http));
  }

  /** Fax API (9 operations) */
  get fax(): FaxApi {
    return (this._fax ??= new FaxApi(this.http));
  }

  /** Flows API (7 operations) */
  get flows(): FlowsApi {
    return (this._flows ??= new FlowsApi(this.http));
  }

  /** Gamification API (78 operations) */
  get gamification(): GamificationApi {
    return (this._gamification ??= new GamificationApi(this.http));
  }

  /** General Data Protection Regulation API (4 operations) */
  get generalDataProtectionRegulation(): GeneralDataProtectionRegulationApi {
    return (this._generalDataProtectionRegulation ??= new GeneralDataProtectionRegulationApi(this.http));
  }

  /** Geolocation API (4 operations) */
  get geolocation(): GeolocationApi {
    return (this._geolocation ??= new GeolocationApi(this.http));
  }

  /** Greetings API (19 operations) */
  get greetings(): GreetingsApi {
    return (this._greetings ??= new GreetingsApi(this.http));
  }

  /** Groups API (14 operations) */
  get groups(): GroupsApi {
    return (this._groups ??= new GroupsApi(this.http));
  }

  /** Identity Provider API (38 operations) */
  get identityProvider(): IdentityProviderApi {
    return (this._identityProvider ??= new IdentityProviderApi(this.http));
  }

  /** Infrastructure as Code API (5 operations) */
  get infrastructureAsCode(): InfrastructureAsCodeApi {
    return (this._infrastructureAsCode ??= new InfrastructureAsCodeApi(this.http));
  }

  /** Integrations API (86 operations) */
  get integrations(): IntegrationsApi {
    return (this._integrations ??= new IntegrationsApi(this.http));
  }

  /** Intents API (17 operations) */
  get intents(): IntentsApi {
    return (this._intents ??= new IntentsApi(this.http));
  }

  /** Journey API (87 operations) */
  get journey(): JourneyApi {
    return (this._journey ??= new JourneyApi(this.http));
  }

  /** Knowledge API (130 operations) */
  get knowledge(): KnowledgeApi {
    return (this._knowledge ??= new KnowledgeApi(this.http));
  }

  /** Language Understanding API (40 operations) */
  get languageUnderstanding(): LanguageUnderstandingApi {
    return (this._languageUnderstanding ??= new LanguageUnderstandingApi(this.http));
  }

  /** Languages API (8 operations) */
  get languages(): LanguagesApi {
    return (this._languages ??= new LanguagesApi(this.http));
  }

  /** Learning API (37 operations) */
  get learning(): LearningApi {
    return (this._learning ??= new LearningApi(this.http));
  }

  /** License API (9 operations) */
  get license(): LicenseApi {
    return (this._license ??= new LicenseApi(this.http));
  }

  /** Locations API (8 operations) */
  get locations(): LocationsApi {
    return (this._locations ??= new LocationsApi(this.http));
  }

  /** Log Capture API (7 operations) */
  get logCapture(): LogCaptureApi {
    return (this._logCapture ??= new LogCaptureApi(this.http));
  }

  /** Messaging API (13 operations) */
  get messaging(): MessagingApi {
    return (this._messaging ??= new MessagingApi(this.http));
  }

  /** Notifications API (8 operations) */
  get notifications(): NotificationsApi {
    return (this._notifications ??= new NotificationsApi(this.http));
  }

  /** OAuth API (13 operations) */
  get oauth(): OauthApi {
    return (this._oauth ??= new OauthApi(this.http));
  }

  /** Objects API (14 operations) */
  get objects(): ObjectsApi {
    return (this._objects ??= new ObjectsApi(this.http));
  }

  /** Operational Events API (4 operations) */
  get operationalEvents(): OperationalEventsApi {
    return (this._operationalEvents ??= new OperationalEventsApi(this.http));
  }

  /** Organization API (19 operations) */
  get organization(): OrganizationApi {
    return (this._organization ??= new OrganizationApi(this.http));
  }

  /** Organization Authorization API (46 operations) */
  get organizationAuthorization(): OrganizationAuthorizationApi {
    return (this._organizationAuthorization ??= new OrganizationAuthorizationApi(this.http));
  }

  /** Outbound API (180 operations) */
  get outbound(): OutboundApi {
    return (this._outbound ??= new OutboundApi(this.http));
  }

  /** Presence API (27 operations) */
  get presence(): PresenceApi {
    return (this._presence ??= new PresenceApi(this.http));
  }

  /** Process Automation API (13 operations) */
  get processAutomation(): ProcessAutomationApi {
    return (this._processAutomation ??= new ProcessAutomationApi(this.http));
  }

  /** Quality API (76 operations) */
  get quality(): QualityApi {
    return (this._quality ??= new QualityApi(this.http));
  }

  /** Recording API (59 operations) */
  get recording(): RecordingApi {
    return (this._recording ??= new RecordingApi(this.http));
  }

  /** Response Management API (25 operations) */
  get responseManagement(): ResponseManagementApi {
    return (this._responseManagement ??= new ResponseManagementApi(this.http));
  }

  /** Routing API (174 operations) */
  get routing(): RoutingApi {
    return (this._routing ??= new RoutingApi(this.http));
  }

  /** SCIM API (30 operations) */
  get scim(): ScimApi {
    return (this._scim ??= new ScimApi(this.http));
  }

  /** Screen Monitoring API (11 operations) */
  get screenMonitoring(): ScreenMonitoringApi {
    return (this._screenMonitoring ??= new ScreenMonitoringApi(this.http));
  }

  /** Scripts API (15 operations) */
  get scripts(): ScriptsApi {
    return (this._scripts ??= new ScriptsApi(this.http));
  }

  /** Search API (23 operations) */
  get search(): SearchApi {
    return (this._search ??= new SearchApi(this.http));
  }

  /** Settings API (14 operations) */
  get settings(): SettingsApi {
    return (this._settings ??= new SettingsApi(this.http));
  }

  /** Social Media API (49 operations) */
  get socialMedia(): SocialMediaApi {
    return (this._socialMedia ??= new SocialMediaApi(this.http));
  }

  /** Speech & Text Analytics API (70 operations) */
  get speechTextAnalytics(): SpeechTextAnalyticsApi {
    return (this._speechTextAnalytics ??= new SpeechTextAnalyticsApi(this.http));
  }

  /** Stations API (3 operations) */
  get stations(): StationsApi {
    return (this._stations ??= new StationsApi(this.http));
  }

  /** Suggest API (4 operations) */
  get suggest(): SuggestApi {
    return (this._suggest ??= new SuggestApi(this.http));
  }

  /** Task Management API (76 operations) */
  get taskManagement(): TaskManagementApi {
    return (this._taskManagement ??= new TaskManagementApi(this.http));
  }

  /** Teams API (10 operations) */
  get teams(): TeamsApi {
    return (this._teams ??= new TeamsApi(this.http));
  }

  /** Telephony API (32 operations) */
  get telephony(): TelephonyApi {
    return (this._telephony ??= new TelephonyApi(this.http));
  }

  /** Telephony Providers Edge API (129 operations) */
  get telephonyProvidersEdge(): TelephonyProvidersEdgeApi {
    return (this._telephonyProvidersEdge ??= new TelephonyProvidersEdgeApi(this.http));
  }

  /** Textbots API (4 operations) */
  get textbots(): TextbotsApi {
    return (this._textbots ??= new TextbotsApi(this.http));
  }

  /** Tokens API (6 operations) */
  get tokens(): TokensApi {
    return (this._tokens ??= new TokensApi(this.http));
  }

  /** Uploads API (11 operations) */
  get uploads(): UploadsApi {
    return (this._uploads ??= new UploadsApi(this.http));
  }

  /** Usage API (11 operations) */
  get usage(): UsageApi {
    return (this._usage ??= new UsageApi(this.http));
  }

  /** User Recordings API (6 operations) */
  get userRecordings(): UserRecordingsApi {
    return (this._userRecordings ??= new UserRecordingsApi(this.http));
  }

  /** Users API (130 operations) */
  get users(): UsersApi {
    return (this._users ??= new UsersApi(this.http));
  }

  /** Users Rules API (9 operations) */
  get usersRules(): UsersRulesApi {
    return (this._usersRules ??= new UsersRulesApi(this.http));
  }

  /** Utilities API (4 operations) */
  get utilities(): UtilitiesApi {
    return (this._utilities ??= new UtilitiesApi(this.http));
  }

  /** Virtual Agents API (11 operations) */
  get virtualAgents(): VirtualAgentsApi {
    return (this._virtualAgents ??= new VirtualAgentsApi(this.http));
  }

  /** Voicemail API (27 operations) */
  get voicemail(): VoicemailApi {
    return (this._voicemail ??= new VoicemailApi(this.http));
  }

  /** Web Deployments API (21 operations) */
  get webDeployments(): WebDeploymentsApi {
    return (this._webDeployments ??= new WebDeploymentsApi(this.http));
  }

  /** WebMessaging API (4 operations) */
  get webmessaging(): WebmessagingApi {
    return (this._webmessaging ??= new WebmessagingApi(this.http));
  }

  /** Workforce Management API (397 operations) */
  get workforceManagement(): WorkforceManagementApi {
    return (this._workforceManagement ??= new WorkforceManagementApi(this.http));
  }

}
