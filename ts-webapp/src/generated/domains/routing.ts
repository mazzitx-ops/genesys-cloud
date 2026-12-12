/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Routing (routing)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Routing_postAnalyticsQueuesObservationsQueryParams {
  /** query */
  body: Schemas.QueueObservationQuery;
}

export interface Routing_postAnalyticsRoutingActivityQueryParams {
  /** query */
  body: Schemas.RoutingActivityQuery;
  query?: {
    /** The desired page size */
    pageSize?: number;
    /** The desired page number */
    pageNumber?: number;
  };
}

export interface Routing_getRoutingAssessmentsParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. Deprecated in favour of pageSize */
    limit?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Queue ID(s) to filter assessments by. */
    queueId?: string[];
  };
}

export interface Routing_postRoutingAssessmentsParams {
  body?: Schemas.CreateBenefitAssessmentRequest;
}

export interface Routing_getRoutingAssessmentsJobsParams {
  query?: {
    /** Division ID(s) to filter assessment jobs by. */
    divisionId?: string[];
  };
}

export interface Routing_postRoutingAssessmentsJobsParams {
  body?: Schemas.CreateBenefitAssessmentJobRequest;
}

export interface Routing_getRoutingAssessmentsJobParams {
  /** Benefit Assessment Job ID */
  jobId: string;
}

export interface Routing_getRoutingAssessmentParams {
  /** Benefit Assessment ID */
  assessmentId: string;
}

export interface Routing_deleteRoutingAssessmentParams {
  /** Benefit Assessment ID */
  assessmentId: string;
}

export interface Routing_patchRoutingConversationParams {
  /** Conversation ID */
  conversationId: string;
  /** Conversation Attributes */
  body: Schemas.RoutingConversationAttributesRequest;
}

export interface Routing_putRoutingDirectroutingbackupSettingsMeParams {
  /** directRoutingBackup */
  body: Schemas.AgentDirectRoutingBackupSettings;
}

export interface Routing_getRoutingEmailDomainsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Exclude MX record data */
    excludeStatus?: boolean;
    /** Optional search filter that, if defined, use the **filter** syntax, eg: **mySearchedPattern**. Note that **** is considered no filter. */
    filter?: string;
    /** Expand options. Valid values: settings */
    expand?: "settings";
  };
}

export interface Routing_postRoutingEmailDomainsParams {
  /** Domain */
  body: Schemas.InboundDomainCreateRequest;
}

export interface Routing_getRoutingEmailDomainParams {
  /** domain ID */
  domainId: string;
  query?: {
    /** Expand options. Valid values: settings */
    expand?: "settings";
  };
}

export interface Routing_patchRoutingEmailDomainParams {
  /** domain ID */
  domainId: string;
  /** Domain settings */
  body: Schemas.InboundDomainPatchRequest;
}

export interface Routing_deleteRoutingEmailDomainParams {
  /** domain ID */
  domainId: string;
}

export interface Routing_getRoutingEmailDomainDkimParams {
  /** domain ID */
  domainId: string;
}

export interface Routing_postRoutingEmailDomainDkimParams {
  /** domain ID */
  domainId: string;
}

export interface Routing_getRoutingEmailDomainMailfromParams {
  /** domain ID */
  domainId: string;
}

export interface Routing_postRoutingEmailDomainMailfromParams {
  /** domain ID */
  domainId: string;
  /** Mail From Settings */
  body: Schemas.MailFromResult;
}

export interface Routing_postRoutingEmailDomainTestconnectionParams {
  /** domain ID */
  domainId: string;
  /** TestMessage */
  body?: Schemas.TestMessage;
}

export interface Routing_patchRoutingEmailDomainValidateParams {
  /** domain ID */
  domainId: string;
  /** Domain settings */
  body: Schemas.InboundDomainPatchRequest;
}

export interface Routing_getRoutingEmailDomainVerificationParams {
  /** domain ID */
  domainId: string;
}

export interface Routing_postRoutingEmailDomainVerificationParams {
  /** domain ID */
  domainId: string;
}

export interface Routing_getRoutingEmailDomainRoutesParams {
  /** email domain */
  domainName: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Filter routes by the route's pattern property */
    pattern?: string;
    /** Which fields, if any, to expand */
    expand?: "identityresolution"[];
  };
}

export interface Routing_postRoutingEmailDomainRoutesParams {
  /** email domain */
  domainName: string;
  /** Route */
  body: Schemas.InboundRoute;
}

export interface Routing_getRoutingEmailDomainRouteParams {
  /** email domain */
  domainName: string;
  /** route ID */
  routeId: string;
  query?: {
    /** Which fields, if any, to expand */
    expand?: "identityresolution"[];
  };
}

export interface Routing_putRoutingEmailDomainRouteParams {
  /** email domain */
  domainName: string;
  /** route ID */
  routeId: string;
  /** Route */
  body: Schemas.InboundRoute;
}

export interface Routing_deleteRoutingEmailDomainRouteParams {
  /** email domain */
  domainName: string;
  /** route ID */
  routeId: string;
}

export interface Routing_getRoutingEmailDomainRouteIdentityresolutionParams {
  /** email domain */
  domainName: string;
  /** route ID */
  routeId: string;
}

export interface Routing_putRoutingEmailDomainRouteIdentityresolutionParams {
  /** email domain */
  domainName: string;
  /** route ID */
  routeId: string;
  body: Schemas.RouteIdentityResolutionConfig;
}

export interface Routing_getRoutingEmailOutboundDomainsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Optional search filter that, if defined, use the **filter** syntax, eg: **mySearchedPattern**. Note that **** is considered no filter. */
    filter?: string;
    /** Expand options. Valid values: settings */
    expand?: "settings";
  };
}

export interface Routing_postRoutingEmailOutboundDomainsParams {
  /** Domain */
  body: Schemas.OutboundDomainCreateRequest;
}

export interface Routing_postRoutingEmailOutboundDomainsSimulatedParams {
  /** Domain */
  body: Schemas.OutboundDomainCreateRequest;
}

export interface Routing_getRoutingEmailOutboundDomainParams {
  /** domain ID */
  domainId: string;
  query?: {
    /** Expand options. Valid values: settings */
    expand?: "settings";
  };
}

export interface Routing_patchRoutingEmailOutboundDomainParams {
  /** domain ID */
  domainId: string;
  /** Domain settings */
  body: Schemas.OutboundDomainPatchRequest;
}

export interface Routing_deleteRoutingEmailOutboundDomainParams {
  /** domain ID */
  domainId: string;
}

export interface Routing_getRoutingEmailOutboundDomainActivationParams {
  /** domain ID */
  domainId: string;
}

export interface Routing_putRoutingEmailOutboundDomainActivationParams {
  /** domain ID */
  domainId: string;
}

export interface Routing_postRoutingEmailOutboundDomainTestconnectionParams {
  /** domain ID */
  domainId: string;
  /** TestMessage */
  body?: Schemas.TestMessage;
}

export interface Routing_getRoutingEmailSettingParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Routing_postRoutingEmailSettingParams {
  /** EmailSetting */
  body: Schemas.EmailSetting;
}

export interface Routing_getRoutingEmailSettingEmailSettingIdParams {
  /** Email Setting ID */
  emailSettingId: string;
}

export interface Routing_patchRoutingEmailSettingEmailSettingIdParams {
  /** Email Setting ID */
  emailSettingId: string;
  /** EmailSetting */
  body: Schemas.EmailSetting;
}

export interface Routing_deleteRoutingEmailSettingEmailSettingIdParams {
  /** Email Setting ID */
  emailSettingId: string;
}

export interface Routing_getRoutingLanguagesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
    /** Name */
    name?: string;
    /** id */
    id?: string[];
  };
}

export interface Routing_postRoutingLanguagesParams {
  /** Language */
  body: Schemas.Language;
}

export interface Routing_getRoutingLanguageParams {
  /** Language ID */
  languageId: string;
}

export interface Routing_deleteRoutingLanguageParams {
  /** Language ID */
  languageId: string;
}

export interface Routing_getRoutingMessageRecipientsParams {
  query?: {
    /** Messenger Type */
    messengerType?: "sms" | "facebook" | "twitter" | "whatsapp" | "open" | "instagram" | "apple" | "linkedin";
    /** Recipient Name */
    name?: string;
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Routing_getRoutingMessageRecipientParams {
  /** Recipient ID */
  recipientId: string;
}

export interface Routing_putRoutingMessageRecipientParams {
  /** Recipient ID */
  recipientId: string;
  /** Recipient */
  body: Schemas.RecipientRequest;
}

export interface Routing_getRoutingPredictorsParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. Deprecated in favour of pageSize */
    limit?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Comma-separated list of queue Ids to filter by. */
    queueId?: string[];
    /** Standard or custom KPI id used to filter predictors. */
    kpiId?: string;
    /** The state used to filter predictors. */
    state?: "Created" | "Error" | "Active";
  };
}

export interface Routing_postRoutingPredictorsParams {
  body?: Schemas.CreatePredictorRequest;
}

export interface Routing_getRoutingPredictorsKeyperformanceindicatorsParams {
  query?: {
    /** The Group of Key Performance Indicators to return */
    kpiGroup?: "Standard" | "Custom";
    /** Parameter to request additional data to return in KPI payload */
    expand?: "queues"[];
  };
}

export interface Routing_postRoutingPredictorsKeyperformanceindicatorsParams {
  /** request */
  body: Schemas.CreateKpiRequest;
}

export interface Routing_getRoutingPredictorsKeyperformanceindicatorParams {
  /** Key Performance Indicator ID */
  kpiId: string;
  query?: {
    /** Parameter to request additional data to return in KPI payload */
    expand?: "queues"[];
  };
}

export interface Routing_patchRoutingPredictorsKeyperformanceindicatorParams {
  /** Key Performance Indicator ID */
  kpiId: string;
  body?: Schemas.UpdateKpiRequest;
}

export interface Routing_deleteRoutingPredictorsKeyperformanceindicatorParams {
  /** Key Performance Indicator ID */
  kpiId: string;
}

export interface Routing_getRoutingPredictorParams {
  /** Predictor ID */
  predictorId: string;
}

export interface Routing_patchRoutingPredictorParams {
  /** Predictor ID */
  predictorId: string;
  body?: Schemas.PatchPredictorRequest;
}

export interface Routing_deleteRoutingPredictorParams {
  /** Predictor ID */
  predictorId: string;
}

export interface Routing_getRoutingPredictorModelsParams {
  /** Predictor ID */
  predictorId: string;
}

export interface Routing_getRoutingPredictorModelFeaturesParams {
  /** Predictor ID */
  predictorId: string;
  /** Model ID */
  modelId: string;
}

export interface Routing_getRoutingQueuesParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Note: results are sorted by name. */
    sortOrder?: "asc" | "desc";
    /** Include only queues with the given name (leading and trailing asterisks allowed) */
    name?: string;
    /** Include only queues with the specified ID(s) */
    id?: string[];
    /** Include only queues in the specified division ID(s) */
    divisionId?: string[];
    /** Include only queues with the specified peer ID(s) */
    peerId?: string[];
    /** Include only queues explicitly associated with the specified canned response library ID */
    cannedResponseLibraryId?: string;
    /** Include only queues with a peer ID */
    hasPeer?: boolean;
    /** Which fields, if any, to expand */
    expand?: "identityresolution"[];
  };
}

export interface Routing_postRoutingQueuesParams {
  /** Queue */
  body: Schemas.CreateQueueRequest;
}

export interface Routing_getRoutingQueuesDivisionviewsParams {
  query?: {
    /** Page size [max value is 100] */
    pageSize?: number;
    /** Page number [max value is 5] */
    pageNumber?: number;
    /** Sort by */
    sortBy?: "name" | "id" | "divisionId";
    /** Sort order */
    sortOrder?: "asc" | "desc";
    /** Name */
    name?: string;
    /** Queue ID(s) */
    id?: string[];
    /** Division ID(s). Including '*' will query for all divisions */
    divisionId?: string[];
  };
}

export interface Routing_getRoutingQueuesDivisionviewsAllParams {
  query?: {
    /** Page size [max value is 500] */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort order */
    sortOrder?: "asc" | "desc";
  };
}

export interface Routing_getRoutingQueuesMeParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Filter by joined status. */
    joined?: "true" | "false";
    /** Note: results are sorted by name. */
    sortOrder?: "asc" | "desc";
  };
}

export interface Routing_getRoutingQueueParams {
  /** Queue ID */
  queueId: string;
  query?: {
    /** Which fields, if any, to expand */
    expand?: ("identityresolution" | "outboundblendingstatus")[];
    /** Force a recount of queue membership. This is an expensive, opt-in operation intended for repairing out-of-sync membership counters. */
    forceMemberRecount?: boolean;
  };
}

export interface Routing_putRoutingQueueParams {
  /** Queue ID */
  queueId: string;
  /** Queue */
  body: Schemas.QueueRequest;
}

export interface Routing_deleteRoutingQueueParams {
  /** Queue ID */
  queueId: string;
  query?: {
    /** forceDelete */
    forceDelete?: boolean;
  };
}

export interface Routing_getRoutingQueueAssistantParams {
  /** Queue ID */
  queueId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: ("assistant" | "copilot")[];
    /** Language variation */
    languageVariation?: string;
    /** Fall back to primary assistant if specified variation is not found */
    fallbackToPrimaryAssistant?: boolean;
  };
}

export interface Routing_getRoutingQueueComparisonperiodsParams {
  /** Queue id */
  queueId: string;
}

export interface Routing_getRoutingQueueComparisonperiodParams {
  /** Queue id */
  queueId: string;
  /** ComparisonPeriod id */
  comparisonPeriodId: string;
}

export interface Routing_getRoutingQueueEstimatedwaittimeParams {
  /** queueId */
  queueId: string;
  query?: {
    /** conversationId */
    conversationId?: string;
  };
}

export interface Routing_getRoutingQueueIdentityresolutionParams {
  /** Queue ID */
  queueId: string;
}

export interface Routing_putRoutingQueueIdentityresolutionParams {
  /** Queue ID */
  queueId: string;
  body: Schemas.IdentityResolutionQueueConfig;
}

export interface Routing_getRoutingQueueMediatypeEstimatedwaittimeParams {
  /** queueId */
  queueId: string;
  /** mediaType */
  mediaType: "all" | "call" | "chat" | "callback" | "email" | "videoComm" | "message";
  query?: {
    /** Unique id that represents the interaction label used with media type for EWT calculation */
    labelId?: string;
  };
}

export interface Routing_getRoutingQueueMembersParams {
  /** Queue ID */
  queueId: string;
  query?: {
    pageNumber?: number;
    /** Max value is 100 */
    pageSize?: number;
    /** Note: results are sorted by name. */
    sortOrder?: "asc" | "desc";
    /** Which fields, if any, to expand. */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent")[];
    /** Filter by queue member name (contains-style search) */
    name?: string;
    /** Filter by profile skill (contains-style search) */
    profileSkills?: string[];
    /** Filter by skill (contains-style search) */
    skills?: string[];
    /** Filter by language (contains-style search) */
    languages?: string[];
    /** Filter by routing status */
    routingStatus?: string[];
    /** Filter by presence */
    presence?: string[];
    /** Filter by member type */
    memberBy?: "user" | "group";
    /** Filter by joined status */
    joined?: "true" | "false";
  };
}

export interface Routing_postRoutingQueueMembersParams {
  /** Queue ID */
  queueId: string;
  /** Queue Members */
  body: Schemas.WritableEntity[];
  query?: {
    /** True to delete queue members */
    delete?: boolean;
  };
}

export interface Routing_patchRoutingQueueMembersParams {
  /** Queue ID */
  queueId: string;
  /** Queue Members */
  body: Schemas.QueueMember[];
}

export interface Routing_patchRoutingQueueMemberParams {
  /** Queue ID */
  queueId: string;
  /** Member ID */
  memberId: string;
  /** Queue Member */
  body: Schemas.QueueMember;
}

export interface Routing_deleteRoutingQueueMemberParams {
  /** Queue ID */
  queueId: string;
  /** Member ID */
  memberId: string;
}

export interface Routing_getRoutingQueueUsersParams {
  /** Queue ID */
  queueId: string;
  query?: {
    pageNumber?: number;
    /** Max value is 100 */
    pageSize?: number;
    /** Note: results are sorted by name. */
    sortOrder?: "asc" | "desc";
    /** Which fields, if any, to expand. */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent")[];
    /** Filter by joined status */
    joined?: boolean;
    /** Filter by queue member name */
    name?: string;
    /** Filter by profile skill */
    profileSkills?: string[];
    /** Filter by skill */
    skills?: string[];
    /** Filter by language */
    languages?: string[];
    /** Filter by routing status */
    routingStatus?: string[];
    /** Filter by presence */
    presence?: string[];
  };
}

export interface Routing_postRoutingQueueUsersParams {
  /** Queue ID */
  queueId: string;
  /** Queue Members */
  body: Schemas.WritableEntity[];
  query?: {
    /** True to delete queue members */
    delete?: boolean;
  };
}

export interface Routing_patchRoutingQueueUsersParams {
  /** Queue ID */
  queueId: string;
  /** Queue Members */
  body: Schemas.QueueMember[];
}

export interface Routing_patchRoutingQueueUserParams {
  /** Queue ID */
  queueId: string;
  /** Member ID */
  memberId: string;
  /** Queue Member */
  body: Schemas.QueueMember;
}

export interface Routing_deleteRoutingQueueUserParams {
  /** Queue ID */
  queueId: string;
  /** Member ID */
  memberId: string;
}

export interface Routing_getRoutingQueueWrapupcodesParams {
  /** Queue ID */
  queueId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Wrapup code's name (trailing asterisks allowed) */
    name?: string;
  };
}

export interface Routing_postRoutingQueueWrapupcodesParams {
  /** Queue ID */
  queueId: string;
  /** List of wrapup codes */
  body: Schemas.WrapUpCodeReference[];
}

export interface Routing_deleteRoutingQueueWrapupcodeParams {
  /** Queue ID */
  queueId: string;
  /** Code ID */
  codeId: string;
}

export interface Routing_putRoutingSettingsParams {
  /** Organization Settings */
  body: Schemas.RoutingSettings;
}

export interface Routing_patchRoutingSettingsContactcenterParams {
  /** Contact Center Settings */
  body: Schemas.ContactCenterSettings;
}

export interface Routing_putRoutingSettingsTranscriptionParams {
  /** Organization Settings */
  body: Schemas.TranscriptionSettings;
}

export interface Routing_patchRoutingSettingsTranscriptionParams {
  /** Organization Settings */
  body: Schemas.TranscriptionSettings;
}

export interface Routing_getRoutingSkillexpressionsParams {
  query?: {
    /** Response format: raw expression or normalized */
    format?: "Raw" | "Normalized";
    /** Include archived */
    includeArchived?: boolean;
    /** Expression ID(s) to filter. Repeat for multiple or use comma-separated list. */
    id?: string[];
  };
}

export interface Routing_deleteRoutingSkillexpressionsParams {
  query?: {
    /** Expression ID(s) to filter. Repeat for multiple or use comma-separated list. */
    id?: string[];
  };
}

export interface Routing_getRoutingSkillexpressionsQueueQueueIdParams {
  /** Queue ID */
  queueId: string;
  query?: {
    /** Response format: raw expression or normalized */
    format?: "Raw" | "Normalized";
    /** Include archived */
    includeArchived?: boolean;
  };
}

export interface Routing_postRoutingSkillexpressionsValidateParams {
  /** Skill expression data to validate */
  body: Schemas.SkillExpressionData;
}

export interface Routing_getRoutingSkillexpressionParams {
  /** Expression ID */
  expressionId: string;
  query?: {
    /** Include archived */
    includeArchived?: boolean;
    /** Response format: raw expression or normalized */
    format?: "Raw" | "Normalized";
  };
}

export interface Routing_deleteRoutingSkillexpressionParams {
  /** Expression ID */
  expressionId: string;
}

export interface Routing_getRoutingSkillgroupsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Return only skill group names whose names start with this value (case-insensitive matching) */
    name?: string;
    /** The cursor that points to the next item */
    after?: string;
    /** The cursor that points to the previous item */
    before?: string;
  };
}

export interface Routing_postRoutingSkillgroupsParams {
  /** Create skill group */
  body: Schemas.SkillGroupWithMemberDivisions;
}

export interface Routing_getRoutingSkillgroupParams {
  /** Skill Group ID */
  skillGroupId: string;
}

export interface Routing_patchRoutingSkillgroupParams {
  /** Skill Group ID */
  skillGroupId: string;
  /** Update skill groups */
  body: Schemas.SkillGroup;
}

export interface Routing_deleteRoutingSkillgroupParams {
  /** Skill Group ID */
  skillGroupId: string;
}

export interface Routing_getRoutingSkillgroupMembersParams {
  /** Skill Group ID */
  skillGroupId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** The cursor that points to the next item */
    after?: string;
    /** The cursor that points to the previous item */
    before?: string;
    /** Expand the name on each user */
    expand?: "entities";
  };
}

export interface Routing_getRoutingSkillgroupMembersDivisionsParams {
  /** Skill Group ID */
  skillGroupId: string;
  query?: {
    /** Expand the name on each user */
    expand?: "entities";
  };
}

export interface Routing_postRoutingSkillgroupMembersDivisionsParams {
  /** Skill Group ID */
  skillGroupId: string;
  body?: Schemas.SkillGroupMemberDivisions;
}

export interface Routing_getRoutingSkillsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Filter for results that start with this value */
    name?: string;
    /** id */
    id?: string[];
  };
}

export interface Routing_postRoutingSkillsParams {
  /** Skill */
  body: Schemas.CreateRoutingSkill;
}

export interface Routing_getRoutingSkillParams {
  /** Skill ID */
  skillId: string;
}

export interface Routing_patchRoutingSkillParams {
  /** Skill ID */
  skillId: string;
  /** updateSkillDivisionRequest */
  body: Schemas.UpdateSkillDivisionRequest;
}

export interface Routing_deleteRoutingSkillParams {
  /** Skill ID */
  skillId: string;
}

export interface Routing_getRoutingSmsAddressesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Routing_postRoutingSmsAddressesParams {
  /** SmsAddress */
  body: Schemas.SmsAddressProvision;
}

export interface Routing_getRoutingSmsAddressParams {
  /** Address ID */
  addressId: string;
}

export interface Routing_deleteRoutingSmsAddressParams {
  /** Address ID */
  addressId: string;
}

export interface Routing_getRoutingSmsAvailablephonenumbersParams {
  query: {
    /** The ISO 3166-1 alpha-2 country code of the county for which available phone numbers should be returned */
    countryCode: string;
    /** Region/province/state that can be used to restrict the numbers returned */
    region?: string;
    /** City that can be used to restrict the numbers returned */
    city?: string;
    /** Area code that can be used to restrict the numbers returned */
    areaCode?: string;
    /** Type of available phone numbers searched */
    phoneNumberType: "local" | "mobile" | "tollfree";
    /** A pattern to match phone numbers. Valid characters are '*' and [0-9a-zA-Z]. The '*' character will match any single digit. */
    pattern?: string;
    /** This indicates whether the phone number requires to have an Address registered. */
    addressRequirement?: "none" | "any" | "local" | "foreign";
  };
}

export interface Routing_getRoutingSmsIdentityresolutionPhonenumberParams {
  /** Address ID */
  addressId: string;
}

export interface Routing_putRoutingSmsIdentityresolutionPhonenumberParams {
  /** Address ID */
  addressId: string;
  body: Schemas.SmsIdentityResolutionConfig;
}

export interface Routing_getRoutingSmsPhonenumbersParams {
  query?: {
    /** Filter on phone number address. Allowable characters are the digits '0-9' and the wild card character '\*'. If just digits are present, a contains search is done on the address pattern. For example, '317' could be matched anywhere in the address. An '\*' will match multiple digits. For example, to match a specific area code within the US a pattern like '1317*' could be used. */
    phoneNumber?: string;
    /** Filter on phone number type */
    phoneNumberType?: ("local" | "mobile" | "tollfree" | "shortcode" | "alphanumeric")[];
    /** Filter on phone number status */
    phoneNumberStatus?: ("active" | "invalid" | "initiated" | "porting" | "pending" | "pending-cancellation")[];
    /** Filter on country code */
    countryCode?: string[];
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Optional field to sort results */
    sortBy?: "phoneNumber" | "countryCode" | "country" | "dateCreated" | "dateModified" | "phoneNumberStatus" | "phoneNumberType" | "purchaseDate" | "supportsMms" | "supportsSms" | "supportsVoice";
    /** Sort order */
    sortOrder?: "ascending" | "descending";
    /** A language tag (which is sometimes referred to as a "locale identifier") to use to localize country field and sort operations */
    language?: string;
    /** Filter on the Genesys Cloud integration id to which the phone number belongs to */
    "integration.id"?: string;
    /** Filter based on the supported content ID */
    "supportedContent.id"?: string;
    /** Which fields, if any, to expand */
    expand?: ("identityresolution" | "supportedContent")[];
  };
}

export interface Routing_postRoutingSmsPhonenumbersParams {
  /** SmsPhoneNumber */
  body: Schemas.SmsPhoneNumberProvision;
}

export interface Routing_postRoutingSmsPhonenumbersImportParams {
  /** SmsPhoneNumber */
  body: Schemas.SmsPhoneNumberImport;
}

export interface Routing_getRoutingSmsPhonenumberParams {
  /** phone number */
  phoneNumberId: string;
  query?: {
    /** Expand response with additional information */
    expand?: "compliance" | "supportedContent";
  };
}

export interface Routing_patchRoutingSmsPhonenumberParams {
  /** phone number */
  phoneNumberId: string;
  /** SmsPhoneNumberPatchRequest */
  body: Schemas.SmsPhoneNumberPatchRequest;
}

export interface Routing_deleteRoutingSmsPhonenumberParams {
  /** phone number */
  phoneNumberId: string;
}

export interface Routing_getRoutingUserDirectroutingbackupSettingsParams {
  /** User ID */
  userId: string;
}

export interface Routing_putRoutingUserDirectroutingbackupSettingsParams {
  /** User ID */
  userId: string;
  /** directRoutingBackup */
  body: Schemas.AgentDirectRoutingBackupSettings;
}

export interface Routing_deleteRoutingUserDirectroutingbackupSettingsParams {
  /** User ID */
  userId: string;
}

export interface Routing_getRoutingUserUtilizationParams {
  /** User ID */
  userId: string;
}

export interface Routing_putRoutingUserUtilizationParams {
  /** User ID */
  userId: string;
  /** utilization */
  body: Schemas.UtilizationRequest;
}

export interface Routing_deleteRoutingUserUtilizationParams {
  /** User ID */
  userId: string;
}

export interface Routing_putRoutingUtilizationParams {
  /** utilization */
  body: Schemas.UtilizationRequest;
}

export interface Routing_getRoutingUtilizationLabelsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort order by name */
    sortOrder?: "ascending" | "descending";
    /** Utilization label's name (Wildcard is supported, e.g., 'label1*', '*label*' */
    name?: string;
  };
}

export interface Routing_postRoutingUtilizationLabelsParams {
  /** UtilizationLabel */
  body: Schemas.CreateUtilizationLabelRequest;
}

export interface Routing_getRoutingUtilizationLabelParams {
  /** Utilization Label ID */
  labelId: string;
}

export interface Routing_putRoutingUtilizationLabelParams {
  /** Utilization Label ID */
  labelId: string;
  /** UtilizationLabel */
  body: Schemas.UpdateUtilizationLabelRequest;
}

export interface Routing_deleteRoutingUtilizationLabelParams {
  /** Utilization Label ID */
  labelId: string;
  query?: {
    /** Remove all label usages (if found) without warning */
    forceDelete?: boolean;
  };
}

export interface Routing_getRoutingUtilizationLabelAgentsParams {
  /** Utilization Label ID */
  labelId: string;
}

export interface Routing_getRoutingWrapupcodesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort by */
    sortBy?: "name" | "id";
    /** Sort order */
    sortOrder?: "ascending" | "descending";
    /** Wrapup code's name ('Sort by' param is ignored unless this field is provided) */
    name?: string;
    /** Filter by wrapup code ID(s) */
    id?: string[];
    /** Filter by division ID(s) */
    divisionId?: string[];
  };
}

export interface Routing_postRoutingWrapupcodesParams {
  /** WrapupCode */
  body: Schemas.WrapupCodeRequest;
}

export interface Routing_getRoutingWrapupcodesDivisionviewsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Name (trailing asterisks allowed) */
    name?: string;
    /** Wrapup code ID(s) */
    id?: string[];
    /** Division ID(s) */
    divisionId?: string[];
    /** Wrapup code state(s) to include */
    includeState?: "Active" | "Deleted" | "ActiveAndDeleted";
  };
}

export interface Routing_getRoutingWrapupcodesDivisionviewParams {
  /** Wrapup Code ID */
  codeId: string;
}

export interface Routing_getRoutingWrapupcodeParams {
  /** Wrapup Code ID */
  codeId: string;
}

export interface Routing_putRoutingWrapupcodeParams {
  /** Wrapup Code ID */
  codeId: string;
  /** WrapupCode */
  body: Schemas.WrapupCodeRequest;
}

export interface Routing_deleteRoutingWrapupcodeParams {
  /** Wrapup Code ID */
  codeId: string;
}

export interface Routing_getUserQueuesParams {
  /** User ID */
  userId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Is joined to the queue */
    joined?: boolean;
    /** Division ID(s) */
    divisionId?: string[];
  };
}

export interface Routing_patchUserQueuesParams {
  /** User ID */
  userId: string;
  /** User Queues */
  body: Schemas.UserQueue[];
  query?: {
    /** Division ID(s) */
    divisionId?: string[];
  };
}

export interface Routing_patchUserQueueParams {
  /** Queue ID */
  queueId: string;
  /** User ID */
  userId: string;
  /** Queue Member */
  body: Schemas.UserQueue;
}

export interface Routing_getUserRoutinglanguagesParams {
  /** User ID */
  userId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Routing_postUserRoutinglanguagesParams {
  /** User ID */
  userId: string;
  /** Language */
  body: Schemas.UserRoutingLanguagePost;
}

export interface Routing_patchUserRoutinglanguagesBulkParams {
  /** User ID */
  userId: string;
  /** Language */
  body: Schemas.UserRoutingLanguagePost[];
}

export interface Routing_patchUserRoutinglanguageParams {
  /** User ID */
  userId: string;
  /** languageId */
  languageId: string;
  /** Language */
  body: Schemas.UserRoutingLanguage;
}

export interface Routing_deleteUserRoutinglanguageParams {
  /** User ID */
  userId: string;
  /** languageId */
  languageId: string;
}

export interface Routing_getUserRoutingskillsParams {
  /** User ID */
  userId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Routing_postUserRoutingskillsParams {
  /** User ID */
  userId: string;
  /** Skill */
  body: Schemas.UserRoutingSkillPost;
}

export interface Routing_putUserRoutingskillsBulkParams {
  /** User ID */
  userId: string;
  /** Skill */
  body: Schemas.UserRoutingSkillPost[];
}

export interface Routing_patchUserRoutingskillsBulkParams {
  /** User ID */
  userId: string;
  /** Skill */
  body: Schemas.UserRoutingSkillPost[];
}

export interface Routing_putUserRoutingskillParams {
  /** User ID */
  userId: string;
  /** skillId */
  skillId: string;
  /** Skill */
  body: Schemas.UserRoutingSkill;
}

export interface Routing_deleteUserRoutingskillParams {
  /** User ID */
  userId: string;
  /** skillId */
  skillId: string;
}

export interface Routing_getUserSkillgroupsParams {
  /** User ID */
  userId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** The cursor that points to the next page */
    after?: string;
    /** The cursor that points to the previous page */
    before?: string;
  };
}

/**
 * Routing API (174 operations).
 * Queues, wrapup codes, skills, email & sms config, predictive routing
 * @see https://developer.genesys.cloud/routing/routing/
 */
export class RoutingApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Query for queue observations
   *
   * `POST /api/v2/analytics/queues/observations/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:queueObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-queues-observations-query
   */
  async postAnalyticsQueuesObservationsQuery(params: Routing_postAnalyticsQueuesObservationsQueryParams, options?: RequestOptions): Promise<Schemas.QueueObservationQueryResponse> {
    return this.http.request<Schemas.QueueObservationQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/queues/observations/query",
      body: params.body,
    });
  }

  /**
   * Query for user activity observations
   *
   * `POST /api/v2/analytics/routing/activity/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:queueObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-routing-activity-query
   */
  async postAnalyticsRoutingActivityQuery(params: Routing_postAnalyticsRoutingActivityQueryParams, options?: RequestOptions): Promise<Schemas.RoutingActivityResponse> {
    return this.http.request<Schemas.RoutingActivityResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/routing/activity/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Retrieve all benefit assessments.
   *
   * `GET /api/v2/routing/assessments`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:assessment:view, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-assessments
   */
  async getRoutingAssessments(params: Routing_getRoutingAssessmentsParams = {}, options?: RequestOptions): Promise<Schemas.AssessmentListing> {
    return this.http.request<Schemas.AssessmentListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/assessments",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { queueId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a benefit assessment.
   *
   * `POST /api/v2/routing/assessments`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:assessment:add, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-assessments
   */
  async postRoutingAssessments(params: Routing_postRoutingAssessmentsParams = {}, options?: RequestOptions): Promise<Schemas.BenefitAssessment> {
    return this.http.request<Schemas.BenefitAssessment>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/assessments",
      body: params.body,
    });
  }

  /**
   * Retrieve all benefit assessment jobs.
   *
   * `GET /api/v2/routing/assessments/jobs`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-assessments-jobs
   */
  async getRoutingAssessmentsJobs(params: Routing_getRoutingAssessmentsJobsParams = {}, options?: RequestOptions): Promise<Schemas.AssessmentJobListing> {
    return this.http.request<Schemas.AssessmentJobListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/assessments/jobs",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a benefit assessment job.
   *
   * Queues with Benefit Assessment results less than 7 days old are skipped. If every queue in the requested divisions has recent results, the request is rejected.
   *
   * `POST /api/v2/routing/assessments/jobs`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:assessment:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-assessments-jobs
   */
  async postRoutingAssessmentsJobs(params: Routing_postRoutingAssessmentsJobsParams = {}, options?: RequestOptions): Promise<Schemas.BenefitAssessmentJob> {
    return this.http.request<Schemas.BenefitAssessmentJob>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/assessments/jobs",
      body: params.body,
    });
  }

  /**
   * Retrieve a single benefit assessments job.
   *
   * `GET /api/v2/routing/assessments/jobs/{jobId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:assessment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-assessments-jobs--jobId-
   */
  async getRoutingAssessmentsJob(params: Routing_getRoutingAssessmentsJobParams, options?: RequestOptions): Promise<Schemas.BenefitAssessmentJob> {
    return this.http.request<Schemas.BenefitAssessmentJob>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/assessments/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Retrieve a single benefit assessment.
   *
   * `GET /api/v2/routing/assessments/{assessmentId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:assessment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-assessments--assessmentId-
   */
  async getRoutingAssessment(params: Routing_getRoutingAssessmentParams, options?: RequestOptions): Promise<Schemas.BenefitAssessment> {
    return this.http.request<Schemas.BenefitAssessment>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/assessments/{assessmentId}",
      pathParams: { assessmentId: params.assessmentId },
    });
  }

  /**
   * Delete single benefit assessment.
   *
   * `DELETE /api/v2/routing/assessments/{assessmentId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:assessment:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-assessments--assessmentId-
   */
  async deleteRoutingAssessment(params: Routing_deleteRoutingAssessmentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/assessments/{assessmentId}",
      pathParams: { assessmentId: params.assessmentId },
    });
  }

  /**
   * Get available media types
   *
   * `GET /api/v2/routing/availablemediatypes`
   * OAuth Scopes: routing, routing:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-availablemediatypes
   */
  async getRoutingAvailablemediatypes(options?: RequestOptions): Promise<Schemas.AvailableMediaTypeEntityListing> {
    return this.http.request<Schemas.AvailableMediaTypeEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/availablemediatypes",
    });
  }

  /**
   * Update attributes of an in-queue conversation
   *
   * Returns an object indicating the updated values of all settable attributes. Supported attributes: skillIds, skillExpression, languageId, and priority.
   *
   * `PATCH /api/v2/routing/conversations/{conversationId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:conversation:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-conversations--conversationId-
   */
  async patchRoutingConversation(params: Routing_patchRoutingConversationParams, options?: RequestOptions): Promise<Schemas.RoutingConversationAttributesResponse> {
    return this.http.request<Schemas.RoutingConversationAttributesResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/conversations/{conversationId}",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Get the user's Direct Routing Backup settings.
   *
   * `GET /api/v2/routing/directroutingbackup/settings/me`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:directRoutingBackup:selfView
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-directroutingbackup-settings-me
   */
  async getRoutingDirectroutingbackupSettingsMe(options?: RequestOptions): Promise<Schemas.AgentDirectRoutingBackupSettings> {
    return this.http.request<Schemas.AgentDirectRoutingBackupSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/directroutingbackup/settings/me",
    });
  }

  /**
   * Update the user's Direct Routing Backup settings.
   *
   * `PUT /api/v2/routing/directroutingbackup/settings/me`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:directRoutingBackup:selfEdit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-directroutingbackup-settings-me
   */
  async putRoutingDirectroutingbackupSettingsMe(params: Routing_putRoutingDirectroutingbackupSettingsMeParams, options?: RequestOptions): Promise<Schemas.AgentDirectRoutingBackupSettings> {
    return this.http.request<Schemas.AgentDirectRoutingBackupSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/directroutingbackup/settings/me",
      body: params.body,
    });
  }

  /**
   * Delete the user's Direct Routing Backup settings and revert to the Direct Routing Queue default.
   *
   * `DELETE /api/v2/routing/directroutingbackup/settings/me`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:directRoutingBackup:selfDelete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-directroutingbackup-settings-me
   */
  async deleteRoutingDirectroutingbackupSettingsMe(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/directroutingbackup/settings/me",
    });
  }

  /**
   * Get domains
   *
   * `GET /api/v2/routing/email/domains`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains
   */
  async getRoutingEmailDomains(params: Routing_getRoutingEmailDomainsParams = {}, options?: RequestOptions): Promise<Schemas.InboundDomainEntityListing> {
    return this.http.request<Schemas.InboundDomainEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/domains",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a domain
   *
   * `POST /api/v2/routing/email/domains`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains
   */
  async postRoutingEmailDomains(params: Routing_postRoutingEmailDomainsParams, options?: RequestOptions): Promise<Schemas.InboundDomain> {
    return this.http.request<Schemas.InboundDomain>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/email/domains",
      body: params.body,
    });
  }

  /**
   * Get domain
   *
   * `GET /api/v2/routing/email/domains/{domainId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:email:manage, routing:email:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainId-
   */
  async getRoutingEmailDomain(params: Routing_getRoutingEmailDomainParams, options?: RequestOptions): Promise<Schemas.InboundDomain> {
    return this.http.request<Schemas.InboundDomain>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/domains/{domainId}",
      pathParams: { domainId: params.domainId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update domain settings
   *
   * `PATCH /api/v2/routing/email/domains/{domainId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-email-domains--domainId-
   */
  async patchRoutingEmailDomain(params: Routing_patchRoutingEmailDomainParams, options?: RequestOptions): Promise<Schemas.InboundDomain> {
    return this.http.request<Schemas.InboundDomain>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/email/domains/{domainId}",
      pathParams: { domainId: params.domainId },
      body: params.body,
    });
  }

  /**
   * Delete a domain
   *
   * `DELETE /api/v2/routing/email/domains/{domainId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-email-domains--domainId-
   */
  async deleteRoutingEmailDomain(params: Routing_deleteRoutingEmailDomainParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/email/domains/{domainId}",
      pathParams: { domainId: params.domainId },
    });
  }

  /**
   * Get domain dkim settings
   *
   * `GET /api/v2/routing/email/domains/{domainId}/dkim`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainId--dkim
   */
  async getRoutingEmailDomainDkim(params: Routing_getRoutingEmailDomainDkimParams, options?: RequestOptions): Promise<Schemas.VerificationResult> {
    return this.http.request<Schemas.VerificationResult>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/domains/{domainId}/dkim",
      pathParams: { domainId: params.domainId },
    });
  }

  /**
   * Restart domain dkim
   *
   * `POST /api/v2/routing/email/domains/{domainId}/dkim`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainId--dkim
   */
  async postRoutingEmailDomainDkim(params: Routing_postRoutingEmailDomainDkimParams, options?: RequestOptions): Promise<Schemas.VerificationResult> {
    return this.http.request<Schemas.VerificationResult>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/email/domains/{domainId}/dkim",
      pathParams: { domainId: params.domainId },
    });
  }

  /**
   * Get domain mail from settings
   *
   * `GET /api/v2/routing/email/domains/{domainId}/mailfrom`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainId--mailfrom
   */
  async getRoutingEmailDomainMailfrom(params: Routing_getRoutingEmailDomainMailfromParams, options?: RequestOptions): Promise<Schemas.MailFromResult> {
    return this.http.request<Schemas.MailFromResult>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/domains/{domainId}/mailfrom",
      pathParams: { domainId: params.domainId },
    });
  }

  /**
   * Set domain mail from settings
   *
   * `POST /api/v2/routing/email/domains/{domainId}/mailfrom`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainId--mailfrom
   */
  async postRoutingEmailDomainMailfrom(params: Routing_postRoutingEmailDomainMailfromParams, options?: RequestOptions): Promise<Schemas.MailFromResult> {
    return this.http.request<Schemas.MailFromResult>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/email/domains/{domainId}/mailfrom",
      pathParams: { domainId: params.domainId },
      body: params.body,
    });
  }

  /**
   * Tests the custom SMTP server integration connection set on this ACD domain
   *
   * The request body is optional. If omitted, this endpoint will just test the connection of the Custom SMTP Server used by the ACD domain. If the body is specified, there will be an attempt to send an email message to the server.
   *
   * `POST /api/v2/routing/email/domains/{domainId}/testconnection`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainId--testconnection
   */
  async postRoutingEmailDomainTestconnection(params: Routing_postRoutingEmailDomainTestconnectionParams, options?: RequestOptions): Promise<Schemas.TestMessage> {
    return this.http.request<Schemas.TestMessage>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/email/domains/{domainId}/testconnection",
      pathParams: { domainId: params.domainId },
      body: params.body,
    });
  }

  /**
   * Validate domain settings
   *
   * `PATCH /api/v2/routing/email/domains/{domainId}/validate`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-email-domains--domainId--validate
   */
  async patchRoutingEmailDomainValidate(params: Routing_patchRoutingEmailDomainValidateParams, options?: RequestOptions): Promise<Schemas.InboundDomain> {
    return this.http.request<Schemas.InboundDomain>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/email/domains/{domainId}/validate",
      pathParams: { domainId: params.domainId },
      body: params.body,
    });
  }

  /**
   * Get domain verification settings
   *
   * `GET /api/v2/routing/email/domains/{domainId}/verification`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainId--verification
   */
  async getRoutingEmailDomainVerification(params: Routing_getRoutingEmailDomainVerificationParams, options?: RequestOptions): Promise<Schemas.VerificationResult> {
    return this.http.request<Schemas.VerificationResult>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/domains/{domainId}/verification",
      pathParams: { domainId: params.domainId },
    });
  }

  /**
   * Restart domain verification
   *
   * `POST /api/v2/routing/email/domains/{domainId}/verification`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainId--verification
   */
  async postRoutingEmailDomainVerification(params: Routing_postRoutingEmailDomainVerificationParams, options?: RequestOptions): Promise<Schemas.VerificationResult> {
    return this.http.request<Schemas.VerificationResult>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/email/domains/{domainId}/verification",
      pathParams: { domainId: params.domainId },
    });
  }

  /**
   * Get routes
   *
   * `GET /api/v2/routing/email/domains/{domainName}/routes`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:email:manage, routing:email:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainName--routes
   */
  async getRoutingEmailDomainRoutes(params: Routing_getRoutingEmailDomainRoutesParams, options?: RequestOptions): Promise<Schemas.InboundRouteEntityListing> {
    return this.http.request<Schemas.InboundRouteEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/domains/{domainName}/routes",
      pathParams: { domainName: params.domainName },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a route
   *
   * `POST /api/v2/routing/email/domains/{domainName}/routes`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-domains--domainName--routes
   */
  async postRoutingEmailDomainRoutes(params: Routing_postRoutingEmailDomainRoutesParams, options?: RequestOptions): Promise<Schemas.InboundRoute> {
    return this.http.request<Schemas.InboundRoute>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/email/domains/{domainName}/routes",
      pathParams: { domainName: params.domainName },
      body: params.body,
    });
  }

  /**
   * Get a route
   *
   * `GET /api/v2/routing/email/domains/{domainName}/routes/{routeId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:email:manage, routing:email:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainName--routes--routeId-
   */
  async getRoutingEmailDomainRoute(params: Routing_getRoutingEmailDomainRouteParams, options?: RequestOptions): Promise<Schemas.InboundRoute> {
    return this.http.request<Schemas.InboundRoute>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/domains/{domainName}/routes/{routeId}",
      pathParams: { domainName: params.domainName, routeId: params.routeId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a route
   *
   * `PUT /api/v2/routing/email/domains/{domainName}/routes/{routeId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-email-domains--domainName--routes--routeId-
   */
  async putRoutingEmailDomainRoute(params: Routing_putRoutingEmailDomainRouteParams, options?: RequestOptions): Promise<Schemas.InboundRoute> {
    return this.http.request<Schemas.InboundRoute>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/email/domains/{domainName}/routes/{routeId}",
      pathParams: { domainName: params.domainName, routeId: params.routeId },
      body: params.body,
    });
  }

  /**
   * Delete a route
   *
   * `DELETE /api/v2/routing/email/domains/{domainName}/routes/{routeId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-email-domains--domainName--routes--routeId-
   */
  async deleteRoutingEmailDomainRoute(params: Routing_deleteRoutingEmailDomainRouteParams, options?: RequestOptions): Promise<void | Schemas.InboundRoute> {
    return this.http.request<void | Schemas.InboundRoute>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/email/domains/{domainName}/routes/{routeId}",
      pathParams: { domainName: params.domainName, routeId: params.routeId },
    });
  }

  /**
   * Get a route identity resolution setting.
   *
   * `GET /api/v2/routing/email/domains/{domainName}/routes/{routeId}/identityresolution`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:email:manage, routing:identityResolutionEmail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-domains--domainName--routes--routeId--identityresolution
   */
  async getRoutingEmailDomainRouteIdentityresolution(params: Routing_getRoutingEmailDomainRouteIdentityresolutionParams, options?: RequestOptions): Promise<Schemas.RouteIdentityResolutionConfig> {
    return this.http.request<Schemas.RouteIdentityResolutionConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/domains/{domainName}/routes/{routeId}/identityresolution",
      pathParams: { domainName: params.domainName, routeId: params.routeId },
    });
  }

  /**
   * Update identity resolution settings for a route.
   *
   * `PUT /api/v2/routing/email/domains/{domainName}/routes/{routeId}/identityresolution`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage, routing:identityResolutionEmail:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-email-domains--domainName--routes--routeId--identityresolution
   */
  async putRoutingEmailDomainRouteIdentityresolution(params: Routing_putRoutingEmailDomainRouteIdentityresolutionParams, options?: RequestOptions): Promise<Schemas.RouteIdentityResolutionConfig> {
    return this.http.request<Schemas.RouteIdentityResolutionConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/email/domains/{domainName}/routes/{routeId}/identityresolution",
      pathParams: { domainName: params.domainName, routeId: params.routeId },
      body: params.body,
    });
  }

  /**
   * Get outbound domains
   *
   * `GET /api/v2/routing/email/outbound/domains`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-outbound-domains
   */
  async getRoutingEmailOutboundDomains(params: Routing_getRoutingEmailOutboundDomainsParams = {}, options?: RequestOptions): Promise<Schemas.OutboundDomainEntityListing> {
    return this.http.request<Schemas.OutboundDomainEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/outbound/domains",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a domain
   *
   * `POST /api/v2/routing/email/outbound/domains`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-outbound-domains
   */
  async postRoutingEmailOutboundDomains(params: Routing_postRoutingEmailOutboundDomainsParams, options?: RequestOptions): Promise<Schemas.EmailOutboundDomainResult> {
    return this.http.request<Schemas.EmailOutboundDomainResult>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/email/outbound/domains",
      body: params.body,
    });
  }

  /**
   * Create a simulated domain
   *
   * `POST /api/v2/routing/email/outbound/domains/simulated`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-outbound-domains-simulated
   */
  async postRoutingEmailOutboundDomainsSimulated(params: Routing_postRoutingEmailOutboundDomainsSimulatedParams, options?: RequestOptions): Promise<Schemas.EmailOutboundDomainResult> {
    return this.http.request<Schemas.EmailOutboundDomainResult>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/email/outbound/domains/simulated",
      body: params.body,
    });
  }

  /**
   * Get domain
   *
   * `GET /api/v2/routing/email/outbound/domains/{domainId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:email:manage, routing:email:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-outbound-domains--domainId-
   */
  async getRoutingEmailOutboundDomain(params: Routing_getRoutingEmailOutboundDomainParams, options?: RequestOptions): Promise<Schemas.OutboundDomain> {
    return this.http.request<Schemas.OutboundDomain>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/outbound/domains/{domainId}",
      pathParams: { domainId: params.domainId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update configurable settings for an email domain, such as changing the sending method (e.g., to or from SMTP).
   *
   * `PATCH /api/v2/routing/email/outbound/domains/{domainId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-email-outbound-domains--domainId-
   */
  async patchRoutingEmailOutboundDomain(params: Routing_patchRoutingEmailOutboundDomainParams, options?: RequestOptions): Promise<Schemas.OutboundDomain> {
    return this.http.request<Schemas.OutboundDomain>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/email/outbound/domains/{domainId}",
      pathParams: { domainId: params.domainId },
      body: params.body,
    });
  }

  /**
   * Delete an outbound domain
   *
   * `DELETE /api/v2/routing/email/outbound/domains/{domainId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-email-outbound-domains--domainId-
   */
  async deleteRoutingEmailOutboundDomain(params: Routing_deleteRoutingEmailOutboundDomainParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/email/outbound/domains/{domainId}",
      pathParams: { domainId: params.domainId },
    });
  }

  /**
   * Get activation status (cname + dkim) of an outbound domain
   *
   * `GET /api/v2/routing/email/outbound/domains/{domainId}/activation`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-outbound-domains--domainId--activation
   */
  async getRoutingEmailOutboundDomainActivation(params: Routing_getRoutingEmailOutboundDomainActivationParams, options?: RequestOptions): Promise<Schemas.EmailOutboundDomainResult> {
    return this.http.request<Schemas.EmailOutboundDomainResult>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/outbound/domains/{domainId}/activation",
      pathParams: { domainId: params.domainId },
    });
  }

  /**
   * Request an activation status (cname + dkim) update of an outbound domain
   *
   * `PUT /api/v2/routing/email/outbound/domains/{domainId}/activation`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-email-outbound-domains--domainId--activation
   */
  async putRoutingEmailOutboundDomainActivation(params: Routing_putRoutingEmailOutboundDomainActivationParams, options?: RequestOptions): Promise<Schemas.EmailOutboundDomainResult> {
    return this.http.request<Schemas.EmailOutboundDomainResult>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/email/outbound/domains/{domainId}/activation",
      pathParams: { domainId: params.domainId },
    });
  }

  /**
   * Tests the custom SMTP server integration connection set on this outbound domain
   *
   * The request body is optional. If omitted, this endpoint will just test the connection of the Custom SMTP Server for the outbound domain. If the body is specified, there will be an attempt to send an email message to the server.
   *
   * `POST /api/v2/routing/email/outbound/domains/{domainId}/testconnection`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-outbound-domains--domainId--testconnection
   */
  async postRoutingEmailOutboundDomainTestconnection(params: Routing_postRoutingEmailOutboundDomainTestconnectionParams, options?: RequestOptions): Promise<Schemas.TestMessage> {
    return this.http.request<Schemas.TestMessage>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/email/outbound/domains/{domainId}/testconnection",
      pathParams: { domainId: params.domainId },
      body: params.body,
    });
  }

  /**
   * Get a paged list of email routing settings.
   *
   * `GET /api/v2/routing/email/setting`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): email:settings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-setting
   */
  async getRoutingEmailSetting(params: Routing_getRoutingEmailSettingParams = {}, options?: RequestOptions): Promise<Schemas.EmailSettingEntityListing> {
    return this.http.request<Schemas.EmailSettingEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/setting",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new email setting. Used to define various settings, that can then be associated with email domains
   *
   * `POST /api/v2/routing/email/setting`
   * OAuth Scopes: routing
   * Permissions (ANY): email:settings:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-email-setting
   */
  async postRoutingEmailSetting(params: Routing_postRoutingEmailSettingParams, options?: RequestOptions): Promise<Schemas.EmailSetting> {
    return this.http.request<Schemas.EmailSetting>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/email/setting",
      body: params.body,
    });
  }

  /**
   * Get email setting. Returns the specified email setting that defines settings for email
   *
   * `GET /api/v2/routing/email/setting/{emailSettingId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): email:settings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-setting--emailSettingId-
   */
  async getRoutingEmailSettingEmailSettingId(params: Routing_getRoutingEmailSettingEmailSettingIdParams, options?: RequestOptions): Promise<Schemas.EmailSetting> {
    return this.http.request<Schemas.EmailSetting>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/setting/{emailSettingId}",
      pathParams: { emailSettingId: params.emailSettingId },
    });
  }

  /**
   * Update an email setting. Modifies the settings for email setting
   *
   * `PATCH /api/v2/routing/email/setting/{emailSettingId}`
   * OAuth Scopes: routing
   * Permissions (ALL): email:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-email-setting--emailSettingId-
   */
  async patchRoutingEmailSettingEmailSettingId(params: Routing_patchRoutingEmailSettingEmailSettingIdParams, options?: RequestOptions): Promise<Schemas.EmailSetting> {
    return this.http.request<Schemas.EmailSetting>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/email/setting/{emailSettingId}",
      pathParams: { emailSettingId: params.emailSettingId },
      body: params.body,
    });
  }

  /**
   * Delete an email setting. Removes the email setting and its associated settings
   *
   * `DELETE /api/v2/routing/email/setting/{emailSettingId}`
   * OAuth Scopes: routing
   * Permissions (ALL): email:settings:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-email-setting--emailSettingId-
   */
  async deleteRoutingEmailSettingEmailSettingId(params: Routing_deleteRoutingEmailSettingEmailSettingIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/email/setting/{emailSettingId}",
      pathParams: { emailSettingId: params.emailSettingId },
    });
  }

  /**
   * Get email setup
   *
   * `GET /api/v2/routing/email/setup`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:email:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-email-setup
   */
  async getRoutingEmailSetup(options?: RequestOptions): Promise<Schemas.EmailSetup> {
    return this.http.request<Schemas.EmailSetup>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/email/setup",
    });
  }

  /**
   * Get the list of supported languages.
   *
   * `GET /api/v2/routing/languages`
   * OAuth Scopes: routing, routing:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-languages
   */
  async getRoutingLanguages(params: Routing_getRoutingLanguagesParams = {}, options?: RequestOptions): Promise<Schemas.LanguageEntityListing> {
    return this.http.request<Schemas.LanguageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/languages",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create Language
   *
   * `POST /api/v2/routing/languages`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:skill:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-languages
   */
  async postRoutingLanguages(params: Routing_postRoutingLanguagesParams, options?: RequestOptions): Promise<Schemas.Language> {
    return this.http.request<Schemas.Language>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/languages",
      body: params.body,
    });
  }

  /**
   * Get a routing language
   *
   * `GET /api/v2/routing/languages/{languageId}`
   * OAuth Scopes: routing, routing:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-languages--languageId-
   */
  async getRoutingLanguage(params: Routing_getRoutingLanguageParams, options?: RequestOptions): Promise<Schemas.Language> {
    return this.http.request<Schemas.Language>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/languages/{languageId}",
      pathParams: { languageId: params.languageId },
    });
  }

  /**
   * Delete a routing language
   *
   * `DELETE /api/v2/routing/languages/{languageId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:skill:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-languages--languageId-
   */
  async deleteRoutingLanguage(params: Routing_deleteRoutingLanguageParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/languages/{languageId}",
      pathParams: { languageId: params.languageId },
    });
  }

  /**
   * Get recipients
   *
   * `GET /api/v2/routing/message/recipients`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:message:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-message-recipients
   */
  async getRoutingMessageRecipients(params: Routing_getRoutingMessageRecipientsParams = {}, options?: RequestOptions): Promise<Schemas.RecipientListing> {
    return this.http.request<Schemas.RecipientListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/message/recipients",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a recipient
   *
   * `GET /api/v2/routing/message/recipients/{recipientId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:message:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-message-recipients--recipientId-
   */
  async getRoutingMessageRecipient(params: Routing_getRoutingMessageRecipientParams, options?: RequestOptions): Promise<Schemas.Recipient> {
    return this.http.request<Schemas.Recipient>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/message/recipients/{recipientId}",
      pathParams: { recipientId: params.recipientId },
    });
  }

  /**
   * Update a recipient
   *
   * `PUT /api/v2/routing/message/recipients/{recipientId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:message:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-message-recipients--recipientId-
   */
  async putRoutingMessageRecipient(params: Routing_putRoutingMessageRecipientParams, options?: RequestOptions): Promise<Schemas.Recipient> {
    return this.http.request<Schemas.Recipient>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/message/recipients/{recipientId}",
      pathParams: { recipientId: params.recipientId },
      body: params.body,
    });
  }

  /**
   * Retrieve all predictors.
   *
   * `GET /api/v2/routing/predictors`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:predictor:view, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors
   */
  async getRoutingPredictors(params: Routing_getRoutingPredictorsParams = {}, options?: RequestOptions): Promise<Schemas.PredictorListing> {
    return this.http.request<Schemas.PredictorListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/predictors",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { queueId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a predictor.
   *
   * `POST /api/v2/routing/predictors`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:predictor:add, routing:queue:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-predictors
   */
  async postRoutingPredictors(params: Routing_postRoutingPredictorsParams = {}, options?: RequestOptions): Promise<Schemas.Predictor> {
    return this.http.request<Schemas.Predictor>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/predictors",
      body: params.body,
    });
  }

  /**
   * Get a list of Key Performance Indicators
   *
   * `GET /api/v2/routing/predictors/keyperformanceindicators`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:keyPerformanceIndicator:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors-keyperformanceindicators
   */
  async getRoutingPredictorsKeyperformanceindicators(params: Routing_getRoutingPredictorsKeyperformanceindicatorsParams = {}, options?: RequestOptions): Promise<Schemas.KeyPerformanceIndicatorEntityListing> {
    return this.http.request<Schemas.KeyPerformanceIndicatorEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/predictors/keyperformanceindicators",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a custom Key Performance Indicator.
   *
   * `POST /api/v2/routing/predictors/keyperformanceindicators`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:keyPerformanceIndicator:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-predictors-keyperformanceindicators
   */
  async postRoutingPredictorsKeyperformanceindicators(params: Routing_postRoutingPredictorsKeyperformanceindicatorsParams, options?: RequestOptions): Promise<Schemas.KeyPerformanceIndicator> {
    return this.http.request<Schemas.KeyPerformanceIndicator>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/predictors/keyperformanceindicators",
      body: params.body,
    });
  }

  /**
   * Retrieve a single Key Performance Indicator.
   *
   * `GET /api/v2/routing/predictors/keyperformanceindicators/{kpiId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:keyPerformanceIndicator:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors-keyperformanceindicators--kpiId-
   */
  async getRoutingPredictorsKeyperformanceindicator(params: Routing_getRoutingPredictorsKeyperformanceindicatorParams, options?: RequestOptions): Promise<Schemas.KeyPerformanceIndicator> {
    return this.http.request<Schemas.KeyPerformanceIndicator>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/predictors/keyperformanceindicators/{kpiId}",
      pathParams: { kpiId: params.kpiId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a custom Key Performance Indicator.
   *
   * `PATCH /api/v2/routing/predictors/keyperformanceindicators/{kpiId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:keyPerformanceIndicator:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-predictors-keyperformanceindicators--kpiId-
   */
  async patchRoutingPredictorsKeyperformanceindicator(params: Routing_patchRoutingPredictorsKeyperformanceindicatorParams, options?: RequestOptions): Promise<Schemas.KeyPerformanceIndicator> {
    return this.http.request<Schemas.KeyPerformanceIndicator>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/predictors/keyperformanceindicators/{kpiId}",
      pathParams: { kpiId: params.kpiId },
      body: params.body,
    });
  }

  /**
   * Delete a custom Key Performance Indicator.
   *
   * `DELETE /api/v2/routing/predictors/keyperformanceindicators/{kpiId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:keyPerformanceIndicator:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-predictors-keyperformanceindicators--kpiId-
   */
  async deleteRoutingPredictorsKeyperformanceindicator(params: Routing_deleteRoutingPredictorsKeyperformanceindicatorParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/predictors/keyperformanceindicators/{kpiId}",
      pathParams: { kpiId: params.kpiId },
    });
  }

  /**
   * Get a list of Key Performance Indicators Types available.
   *
   * `GET /api/v2/routing/predictors/keyperformanceindicatortypes`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:keyPerformanceIndicator:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors-keyperformanceindicatortypes
   */
  async getRoutingPredictorsKeyperformanceindicatortypes(options?: RequestOptions): Promise<Schemas.KeyPerformanceIndicatorType[]> {
    return this.http.request<Schemas.KeyPerformanceIndicatorType[]>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/predictors/keyperformanceindicatortypes",
    });
  }

  /**
   * Retrieve a single predictor.
   *
   * `GET /api/v2/routing/predictors/{predictorId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:predictor:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors--predictorId-
   */
  async getRoutingPredictor(params: Routing_getRoutingPredictorParams, options?: RequestOptions): Promise<Schemas.Predictor> {
    return this.http.request<Schemas.Predictor>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/predictors/{predictorId}",
      pathParams: { predictorId: params.predictorId },
    });
  }

  /**
   * Update single predictor.
   *
   * `PATCH /api/v2/routing/predictors/{predictorId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:predictor:edit, routing:queue:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-predictors--predictorId-
   */
  async patchRoutingPredictor(params: Routing_patchRoutingPredictorParams, options?: RequestOptions): Promise<Schemas.Predictor> {
    return this.http.request<Schemas.Predictor>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/predictors/{predictorId}",
      pathParams: { predictorId: params.predictorId },
      body: params.body,
    });
  }

  /**
   * Delete single predictor.
   *
   * `DELETE /api/v2/routing/predictors/{predictorId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:predictor:delete, routing:queue:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-predictors--predictorId-
   */
  async deleteRoutingPredictor(params: Routing_deleteRoutingPredictorParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/predictors/{predictorId}",
      pathParams: { predictorId: params.predictorId },
    });
  }

  /**
   * Retrieve Predictor Models and Top Features.
   *
   * `GET /api/v2/routing/predictors/{predictorId}/models`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:predictorModel:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors--predictorId--models
   */
  async getRoutingPredictorModels(params: Routing_getRoutingPredictorModelsParams, options?: RequestOptions): Promise<Schemas.PredictorModels> {
    return this.http.request<Schemas.PredictorModels>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/predictors/{predictorId}/models",
      pathParams: { predictorId: params.predictorId },
    });
  }

  /**
   * Retrieve Predictor Model Features.
   *
   * `GET /api/v2/routing/predictors/{predictorId}/models/{modelId}/features`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:predictorModelFeature:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-predictors--predictorId--models--modelId--features
   */
  async getRoutingPredictorModelFeatures(params: Routing_getRoutingPredictorModelFeaturesParams, options?: RequestOptions): Promise<Schemas.PredictorModelFeatureListing> {
    return this.http.request<Schemas.PredictorModelFeatureListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/predictors/{predictorId}/models/{modelId}/features",
      pathParams: { predictorId: params.predictorId, modelId: params.modelId },
    });
  }

  /**
   * Get list of queues.
   *
   * `GET /api/v2/routing/queues`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues
   */
  async getRoutingQueues(params: Routing_getRoutingQueuesParams = {}, options?: RequestOptions): Promise<Schemas.QueueEntityListing> {
    return this.http.request<Schemas.QueueEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi", peerId: "multi", expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a queue
   *
   * `POST /api/v2/routing/queues`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:queue:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-queues
   */
  async postRoutingQueues(params: Routing_postRoutingQueuesParams, options?: RequestOptions): Promise<Schemas.Queue> {
    return this.http.request<Schemas.Queue>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/queues",
      body: params.body,
    });
  }

  /**
   * Get a paged listing of simplified queue objects, filterable by name, queue ID(s), or division ID(s).
   *
   * `GET /api/v2/routing/queues/divisionviews`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:queue:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues-divisionviews
   */
  async getRoutingQueuesDivisionviews(params: Routing_getRoutingQueuesDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.QueueEntityListing> {
    return this.http.request<Schemas.QueueEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a paged listing of simplified queue objects, sorted by name.  Can be used to get a digest of all queues in an organization.
   *
   * `GET /api/v2/routing/queues/divisionviews/all`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:queue:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues-divisionviews-all
   */
  async getRoutingQueuesDivisionviewsAll(params: Routing_getRoutingQueuesDivisionviewsAllParams = {}, options?: RequestOptions): Promise<Schemas.QueueEntityListing> {
    return this.http.request<Schemas.QueueEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/divisionviews/all",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a paged listing of queues the user is a member of.
   *
   * `GET /api/v2/routing/queues/me`
   * OAuth Scopes: routing, routing:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues-me
   */
  async getRoutingQueuesMe(params: Routing_getRoutingQueuesMeParams = {}, options?: RequestOptions): Promise<Schemas.UserQueueEntityListing> {
    return this.http.request<Schemas.UserQueueEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get details about this queue.
   *
   * `GET /api/v2/routing/queues/{queueId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId-
   */
  async getRoutingQueue(params: Routing_getRoutingQueueParams, options?: RequestOptions): Promise<Schemas.Queue> {
    return this.http.request<Schemas.Queue>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/{queueId}",
      pathParams: { queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a queue
   *
   * `PUT /api/v2/routing/queues/{queueId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:queue:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-queues--queueId-
   */
  async putRoutingQueue(params: Routing_putRoutingQueueParams, options?: RequestOptions): Promise<Schemas.Queue> {
    return this.http.request<Schemas.Queue>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/queues/{queueId}",
      pathParams: { queueId: params.queueId },
      body: params.body,
    });
  }

  /**
   * Delete a queue
   *
   * `DELETE /api/v2/routing/queues/{queueId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:queue:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-queues--queueId-
   */
  async deleteRoutingQueue(params: Routing_deleteRoutingQueueParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/queues/{queueId}",
      pathParams: { queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get an assistant associated with a queue.
   *
   * `GET /api/v2/routing/queues/{queueId}/assistant`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ALL): assistants:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--assistant
   */
  async getRoutingQueueAssistant(params: Routing_getRoutingQueueAssistantParams, options?: RequestOptions): Promise<Schemas.AssistantQueue> {
    return this.http.request<Schemas.AssistantQueue>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/{queueId}/assistant",
      pathParams: { queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get list of comparison periods
   *
   * `GET /api/v2/routing/queues/{queueId}/comparisonperiods`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:comparisonPeriod:view, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--comparisonperiods
   */
  async getRoutingQueueComparisonperiods(params: Routing_getRoutingQueueComparisonperiodsParams, options?: RequestOptions): Promise<Schemas.ComparisonPeriodListing> {
    return this.http.request<Schemas.ComparisonPeriodListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/{queueId}/comparisonperiods",
      pathParams: { queueId: params.queueId },
    });
  }

  /**
   * Get a Comparison Period.
   *
   * `GET /api/v2/routing/queues/{queueId}/comparisonperiods/{comparisonPeriodId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:comparisonPeriod:view, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--comparisonperiods--comparisonPeriodId-
   */
  async getRoutingQueueComparisonperiod(params: Routing_getRoutingQueueComparisonperiodParams, options?: RequestOptions): Promise<Schemas.ComparisonPeriod> {
    return this.http.request<Schemas.ComparisonPeriod>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/{queueId}/comparisonperiods/{comparisonPeriodId}",
      pathParams: { queueId: params.queueId, comparisonPeriodId: params.comparisonPeriodId },
    });
  }

  /**
   * Get Estimated Wait Time
   *
   * `GET /api/v2/routing/queues/{queueId}/estimatedwaittime`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--estimatedwaittime
   */
  async getRoutingQueueEstimatedwaittime(params: Routing_getRoutingQueueEstimatedwaittimeParams, options?: RequestOptions): Promise<Schemas.EstimatedWaitTimePredictions> {
    return this.http.request<Schemas.EstimatedWaitTimePredictions>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/{queueId}/estimatedwaittime",
      pathParams: { queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get Queue IdentityResolution Settings.
   *
   * `GET /api/v2/routing/queues/{queueId}/identityresolution`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): queue:identityResolution:view, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--identityresolution
   */
  async getRoutingQueueIdentityresolution(params: Routing_getRoutingQueueIdentityresolutionParams, options?: RequestOptions): Promise<Schemas.IdentityResolutionQueueConfig> {
    return this.http.request<Schemas.IdentityResolutionQueueConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/{queueId}/identityresolution",
      pathParams: { queueId: params.queueId },
    });
  }

  /**
   * Update Queue IdentityResolution Settings.
   *
   * `PUT /api/v2/routing/queues/{queueId}/identityresolution`
   * OAuth Scopes: routing
   * Permissions (ALL): queue:identityResolution:edit, routing:queue:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-queues--queueId--identityresolution
   */
  async putRoutingQueueIdentityresolution(params: Routing_putRoutingQueueIdentityresolutionParams, options?: RequestOptions): Promise<Schemas.IdentityResolutionQueueConfig> {
    return this.http.request<Schemas.IdentityResolutionQueueConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/queues/{queueId}/identityresolution",
      pathParams: { queueId: params.queueId },
      body: params.body,
    });
  }

  /**
   * Get Estimated Wait Time
   *
   * `GET /api/v2/routing/queues/{queueId}/mediatypes/{mediaType}/estimatedwaittime`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--mediatypes--mediaType--estimatedwaittime
   */
  async getRoutingQueueMediatypeEstimatedwaittime(params: Routing_getRoutingQueueMediatypeEstimatedwaittimeParams, options?: RequestOptions): Promise<Schemas.EstimatedWaitTimePredictions> {
    return this.http.request<Schemas.EstimatedWaitTimePredictions>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/{queueId}/mediatypes/{mediaType}/estimatedwaittime",
      pathParams: { queueId: params.queueId, mediaType: params.mediaType },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the members of this queue.
   *
   * `GET /api/v2/routing/queues/{queueId}/members`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:queue:edit, routing:queue:readonly, routing:queue:view, routing:queueMember:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--members
   */
  async getRoutingQueueMembers(params: Routing_getRoutingQueueMembersParams, options?: RequestOptions): Promise<Schemas.QueueMemberEntityListing> {
    return this.http.request<Schemas.QueueMemberEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/{queueId}/members",
      pathParams: { queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", profileSkills: "multi", skills: "multi", languages: "multi", routingStatus: "multi", presence: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Bulk add or delete up to 100 queue members
   *
   * `POST /api/v2/routing/queues/{queueId}/members`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:queue:edit, routing:queueMember:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-queues--queueId--members
   */
  async postRoutingQueueMembers(params: Routing_postRoutingQueueMembersParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/queues/{queueId}/members",
      pathParams: { queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Join or unjoin a set of up to 100 users for a queue
   *
   * Users can only be joined to queues where they have membership. Non-member user-queue pairs in the request will be disregarded. Note: This operation is processed asynchronously and the response data may not reflect the final state. Changes may take time to propagate. Query the GET endpoint after a delay to retrieve the current membership status.
   *
   * `PATCH /api/v2/routing/queues/{queueId}/members`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:queue:edit, routing:queueMember:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-queues--queueId--members
   */
  async patchRoutingQueueMembers(params: Routing_patchRoutingQueueMembersParams, options?: RequestOptions): Promise<Schemas.QueueMemberEntityListing> {
    return this.http.request<Schemas.QueueMemberEntityListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/queues/{queueId}/members",
      pathParams: { queueId: params.queueId },
      body: params.body,
    });
  }

  /**
   * Update the ring number OR joined status for a queue member.
   *
   * `PATCH /api/v2/routing/queues/{queueId}/members/{memberId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:queue:edit, routing:queueMember:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-queues--queueId--members--memberId-
   */
  async patchRoutingQueueMember(params: Routing_patchRoutingQueueMemberParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/queues/{queueId}/members/{memberId}",
      pathParams: { queueId: params.queueId, memberId: params.memberId },
      body: params.body,
    });
  }

  /**
   * Delete a queue member.
   *
   * `DELETE /api/v2/routing/queues/{queueId}/members/{memberId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:queue:edit, routing:queueMember:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-queues--queueId--members--memberId-
   */
  async deleteRoutingQueueMember(params: Routing_deleteRoutingQueueMemberParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/queues/{queueId}/members/{memberId}",
      pathParams: { queueId: params.queueId, memberId: params.memberId },
    });
  }

  /**
   * DEPRECATED: use GET /routing/queues/{queueId}/members.  Get the members of this queue.
   *
   * `GET /api/v2/routing/queues/{queueId}/users`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:queue:view, routing:queueMember:manage
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--users
   */
  async getRoutingQueueUsers(params: Routing_getRoutingQueueUsersParams, options?: RequestOptions): Promise<Schemas.QueueMemberEntityListingV1> {
    return this.http.request<Schemas.QueueMemberEntityListingV1>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/{queueId}/users",
      pathParams: { queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", profileSkills: "multi", skills: "multi", languages: "multi", routingStatus: "multi", presence: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * DEPRECATED: use POST /routing/queues/{queueId}/members.  Bulk add or delete up to 100 queue members.
   *
   * `POST /api/v2/routing/queues/{queueId}/users`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:queue:edit, routing:queueMember:manage
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-queues--queueId--users
   */
  async postRoutingQueueUsers(params: Routing_postRoutingQueueUsersParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/queues/{queueId}/users",
      pathParams: { queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * DEPRECATED: use PATCH /routing/queues/{queueId}/members.  Join or unjoin a set of users for a queue.
   *
   * `PATCH /api/v2/routing/queues/{queueId}/users`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:queue:edit, routing:queueMember:manage
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-queues--queueId--users
   */
  async patchRoutingQueueUsers(params: Routing_patchRoutingQueueUsersParams, options?: RequestOptions): Promise<Schemas.QueueMemberEntityListingV1> {
    return this.http.request<Schemas.QueueMemberEntityListingV1>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/queues/{queueId}/users",
      pathParams: { queueId: params.queueId },
      body: params.body,
    });
  }

  /**
   * DEPRECATED: use PATCH /routing/queues/{queueId}/members/{memberId}.  Update the ring number OR joined status for a User in a Queue.
   *
   * `PATCH /api/v2/routing/queues/{queueId}/users/{memberId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:queue:edit, routing:queueMember:manage
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-queues--queueId--users--memberId-
   */
  async patchRoutingQueueUser(params: Routing_patchRoutingQueueUserParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/queues/{queueId}/users/{memberId}",
      pathParams: { queueId: params.queueId, memberId: params.memberId },
      body: params.body,
    });
  }

  /**
   * DEPRECATED: use DELETE /routing/queues/{queueId}/members/{memberId}.  Delete queue member.
   *
   * `DELETE /api/v2/routing/queues/{queueId}/users/{memberId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:queue:edit, routing:queueMember:manage
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-queues--queueId--users--memberId-
   */
  async deleteRoutingQueueUser(params: Routing_deleteRoutingQueueUserParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/queues/{queueId}/users/{memberId}",
      pathParams: { queueId: params.queueId, memberId: params.memberId },
    });
  }

  /**
   * Get the wrap-up codes for a queue
   *
   * `GET /api/v2/routing/queues/{queueId}/wrapupcodes`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-queues--queueId--wrapupcodes
   */
  async getRoutingQueueWrapupcodes(params: Routing_getRoutingQueueWrapupcodesParams, options?: RequestOptions): Promise<Schemas.WrapupCodeEntityListing> {
    return this.http.request<Schemas.WrapupCodeEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/queues/{queueId}/wrapupcodes",
      pathParams: { queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add up to 100 wrap-up codes to a queue
   *
   * `POST /api/v2/routing/queues/{queueId}/wrapupcodes`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:queue:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-queues--queueId--wrapupcodes
   */
  async postRoutingQueueWrapupcodes(params: Routing_postRoutingQueueWrapupcodesParams, options?: RequestOptions): Promise<Schemas.WrapupCode[]> {
    return this.http.request<Schemas.WrapupCode[]>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/queues/{queueId}/wrapupcodes",
      pathParams: { queueId: params.queueId },
      body: params.body,
    });
  }

  /**
   * Delete a wrap-up code from a queue
   *
   * `DELETE /api/v2/routing/queues/{queueId}/wrapupcodes/{codeId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:queue:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-queues--queueId--wrapupcodes--codeId-
   */
  async deleteRoutingQueueWrapupcode(params: Routing_deleteRoutingQueueWrapupcodeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/queues/{queueId}/wrapupcodes/{codeId}",
      pathParams: { queueId: params.queueId, codeId: params.codeId },
    });
  }

  /**
   * Get an organization's routing settings
   *
   * `GET /api/v2/routing/settings`
   * OAuth Scopes: routing, routing:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-settings
   */
  async getRoutingSettings(options?: RequestOptions): Promise<Schemas.RoutingSettings> {
    return this.http.request<Schemas.RoutingSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/settings",
    });
  }

  /**
   * Update an organization's routing settings
   *
   * `PUT /api/v2/routing/settings`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-settings
   */
  async putRoutingSettings(params: Routing_putRoutingSettingsParams, options?: RequestOptions): Promise<Schemas.RoutingSettings> {
    return this.http.request<Schemas.RoutingSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/settings",
      body: params.body,
    });
  }

  /**
   * Delete an organization's routing settings
   *
   * `DELETE /api/v2/routing/settings`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-settings
   */
  async deleteRoutingSettings(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/settings",
    });
  }

  /**
   * Get Contact Center Settings
   *
   * `GET /api/v2/routing/settings/contactcenter`
   * OAuth Scopes: routing, routing:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-settings-contactcenter
   */
  async getRoutingSettingsContactcenter(options?: RequestOptions): Promise<Schemas.ContactCenterSettings> {
    return this.http.request<Schemas.ContactCenterSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/settings/contactcenter",
    });
  }

  /**
   * Update Contact Center Settings
   *
   * `PATCH /api/v2/routing/settings/contactcenter`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-settings-contactcenter
   */
  async patchRoutingSettingsContactcenter(params: Routing_patchRoutingSettingsContactcenterParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/settings/contactcenter",
      body: params.body,
    });
  }

  /**
   * Get Transcription Settings
   *
   * `GET /api/v2/routing/settings/transcription`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:transcriptionSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-settings-transcription
   */
  async getRoutingSettingsTranscription(options?: RequestOptions): Promise<Schemas.TranscriptionSettings> {
    return this.http.request<Schemas.TranscriptionSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/settings/transcription",
    });
  }

  /**
   * Update Transcription Settings
   *
   * `PUT /api/v2/routing/settings/transcription`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:transcriptionSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-settings-transcription
   */
  async putRoutingSettingsTranscription(params: Routing_putRoutingSettingsTranscriptionParams, options?: RequestOptions): Promise<Schemas.TranscriptionSettings> {
    return this.http.request<Schemas.TranscriptionSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/settings/transcription",
      body: params.body,
    });
  }

  /**
   * Patch Transcription Settings
   *
   * `PATCH /api/v2/routing/settings/transcription`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:transcriptionSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-settings-transcription
   */
  async patchRoutingSettingsTranscription(params: Routing_patchRoutingSettingsTranscriptionParams, options?: RequestOptions): Promise<Schemas.TranscriptionSettings> {
    return this.http.request<Schemas.TranscriptionSettings>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/settings/transcription",
      body: params.body,
    });
  }

  /**
   * Get skill expressions
   *
   * `GET /api/v2/routing/skillexpressions`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:skillExpressions:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillexpressions
   */
  async getRoutingSkillexpressions(params: Routing_getRoutingSkillexpressionsParams = {}, options?: RequestOptions): Promise<Schemas.SkillExpressionEntityListing> {
    return this.http.request<Schemas.SkillExpressionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/skillexpressions",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Archive a set of skill expressions to remove them from the set of active expressions
   *
   * `DELETE /api/v2/routing/skillexpressions`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:skillExpressions:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-skillexpressions
   */
  async deleteRoutingSkillexpressions(params: Routing_deleteRoutingSkillexpressionsParams = {}, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/skillexpressions",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get skill expressions associated with a queue
   *
   * `GET /api/v2/routing/skillexpressions/queue/{queueId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:skillExpressions:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillexpressions-queue--queueId-
   */
  async getRoutingSkillexpressionsQueueQueueId(params: Routing_getRoutingSkillexpressionsQueueQueueIdParams, options?: RequestOptions): Promise<Schemas.SkillExpressionEntityListing> {
    return this.http.request<Schemas.SkillExpressionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/skillexpressions/queue/{queueId}",
      pathParams: { queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Validate and normalize a skill expression
   *
   * `POST /api/v2/routing/skillexpressions/validate`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:skillExpressions:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-skillexpressions-validate
   */
  async postRoutingSkillexpressionsValidate(params: Routing_postRoutingSkillexpressionsValidateParams, options?: RequestOptions): Promise<Schemas.SkillExpressionValidationResult> {
    return this.http.request<Schemas.SkillExpressionValidationResult>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/skillexpressions/validate",
      body: params.body,
    });
  }

  /**
   * Get a skill expression by ID
   *
   * `GET /api/v2/routing/skillexpressions/{expressionId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:skillExpressions:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillexpressions--expressionId-
   */
  async getRoutingSkillexpression(params: Routing_getRoutingSkillexpressionParams, options?: RequestOptions): Promise<Schemas.SkillExpression> {
    return this.http.request<Schemas.SkillExpression>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/skillexpressions/{expressionId}",
      pathParams: { expressionId: params.expressionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Archive a skill expression to remove it from the set of active expressions
   *
   * `DELETE /api/v2/routing/skillexpressions/{expressionId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:skillExpressions:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-skillexpressions--expressionId-
   */
  async deleteRoutingSkillexpression(params: Routing_deleteRoutingSkillexpressionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/skillexpressions/{expressionId}",
      pathParams: { expressionId: params.expressionId },
    });
  }

  /**
   * Get skill group listing
   *
   * `GET /api/v2/routing/skillgroups`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:skillGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillgroups
   */
  async getRoutingSkillgroups(params: Routing_getRoutingSkillgroupsParams = {}, options?: RequestOptions): Promise<Schemas.SkillGroupEntityListing> {
    return this.http.request<Schemas.SkillGroupEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/skillgroups",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a skill group
   *
   * `POST /api/v2/routing/skillgroups`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:skillGroup:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-skillgroups
   */
  async postRoutingSkillgroups(params: Routing_postRoutingSkillgroupsParams, options?: RequestOptions): Promise<Schemas.SkillGroupWithMemberDivisions> {
    return this.http.request<Schemas.SkillGroupWithMemberDivisions>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/skillgroups",
      body: params.body,
    });
  }

  /**
   * Get skill group
   *
   * `GET /api/v2/routing/skillgroups/{skillGroupId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:skillGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillgroups--skillGroupId-
   */
  async getRoutingSkillgroup(params: Routing_getRoutingSkillgroupParams, options?: RequestOptions): Promise<Schemas.SkillGroup> {
    return this.http.request<Schemas.SkillGroup>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/skillgroups/{skillGroupId}",
      pathParams: { skillGroupId: params.skillGroupId },
    });
  }

  /**
   * Update skill group definition
   *
   * `PATCH /api/v2/routing/skillgroups/{skillGroupId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:skillGroup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-skillgroups--skillGroupId-
   */
  async patchRoutingSkillgroup(params: Routing_patchRoutingSkillgroupParams, options?: RequestOptions): Promise<Schemas.SkillGroup> {
    return this.http.request<Schemas.SkillGroup>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/skillgroups/{skillGroupId}",
      pathParams: { skillGroupId: params.skillGroupId },
      body: params.body,
    });
  }

  /**
   * Remove skill group definition
   *
   * `DELETE /api/v2/routing/skillgroups/{skillGroupId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:skillGroup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-skillgroups--skillGroupId-
   */
  async deleteRoutingSkillgroup(params: Routing_deleteRoutingSkillgroupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/skillgroups/{skillGroupId}",
      pathParams: { skillGroupId: params.skillGroupId },
    });
  }

  /**
   * Get skill group members
   *
   * `GET /api/v2/routing/skillgroups/{skillGroupId}/members`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:skillGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillgroups--skillGroupId--members
   */
  async getRoutingSkillgroupMembers(params: Routing_getRoutingSkillgroupMembersParams, options?: RequestOptions): Promise<Schemas.SkillGroupMemberEntityListing> {
    return this.http.request<Schemas.SkillGroupMemberEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/skillgroups/{skillGroupId}/members",
      pathParams: { skillGroupId: params.skillGroupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get list of member divisions for this skill group.
   *
   * `GET /api/v2/routing/skillgroups/{skillGroupId}/members/divisions`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:skillGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skillgroups--skillGroupId--members-divisions
   */
  async getRoutingSkillgroupMembersDivisions(params: Routing_getRoutingSkillgroupMembersDivisionsParams, options?: RequestOptions): Promise<Schemas.SkillGroupMemberDivisionList> {
    return this.http.request<Schemas.SkillGroupMemberDivisionList>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/skillgroups/{skillGroupId}/members/divisions",
      pathParams: { skillGroupId: params.skillGroupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add or remove member divisions for this skill group.
   *
   * `POST /api/v2/routing/skillgroups/{skillGroupId}/members/divisions`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:skillGroup:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-skillgroups--skillGroupId--members-divisions
   */
  async postRoutingSkillgroupMembersDivisions(params: Routing_postRoutingSkillgroupMembersDivisionsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/skillgroups/{skillGroupId}/members/divisions",
      pathParams: { skillGroupId: params.skillGroupId },
      body: params.body,
    });
  }

  /**
   * Get the list of routing skills. View permission enforcement only applies to skills assigned to a division.
   *
   * `GET /api/v2/routing/skills`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:skill:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skills
   */
  async getRoutingSkills(params: Routing_getRoutingSkillsParams = {}, options?: RequestOptions): Promise<Schemas.SkillEntityListing> {
    return this.http.request<Schemas.SkillEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/skills",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create Skill
   *
   * `POST /api/v2/routing/skills`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:skill:create, routing:skill:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-skills
   */
  async postRoutingSkills(params: Routing_postRoutingSkillsParams, options?: RequestOptions): Promise<Schemas.RoutingSkill> {
    return this.http.request<Schemas.RoutingSkill>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/skills",
      body: params.body,
    });
  }

  /**
   * Get Routing Skill
   *
   * `GET /api/v2/routing/skills/{skillId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:skill:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-skills--skillId-
   */
  async getRoutingSkill(params: Routing_getRoutingSkillParams, options?: RequestOptions): Promise<Schemas.RoutingSkill> {
    return this.http.request<Schemas.RoutingSkill>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/skills/{skillId}",
      pathParams: { skillId: params.skillId },
    });
  }

  /**
   * Update Routing Skill Division
   *
   * `PATCH /api/v2/routing/skills/{skillId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:skill:update
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-skills--skillId-
   */
  async patchRoutingSkill(params: Routing_patchRoutingSkillParams, options?: RequestOptions): Promise<Schemas.RoutingSkill> {
    return this.http.request<Schemas.RoutingSkill>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/skills/{skillId}",
      pathParams: { skillId: params.skillId },
      body: params.body,
    });
  }

  /**
   * Delete Routing Skill
   *
   * `DELETE /api/v2/routing/skills/{skillId}`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:skill:delete, routing:skill:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-skills--skillId-
   */
  async deleteRoutingSkill(params: Routing_deleteRoutingSkillParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/skills/{skillId}",
      pathParams: { skillId: params.skillId },
    });
  }

  /**
   * Get a list of Addresses for SMS
   *
   * `GET /api/v2/routing/sms/addresses`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): sms:phoneNumber:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-addresses
   */
  async getRoutingSmsAddresses(params: Routing_getRoutingSmsAddressesParams = {}, options?: RequestOptions): Promise<Schemas.SmsAddressEntityListing> {
    return this.http.request<Schemas.SmsAddressEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/sms/addresses",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Provision an Address for SMS
   *
   * `POST /api/v2/routing/sms/addresses`
   * OAuth Scopes: routing
   * Permissions (ALL): sms:phoneNumber:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-sms-addresses
   */
  async postRoutingSmsAddresses(params: Routing_postRoutingSmsAddressesParams, options?: RequestOptions): Promise<Schemas.SmsAddress> {
    return this.http.request<Schemas.SmsAddress>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/sms/addresses",
      body: params.body,
    });
  }

  /**
   * Get an Address by Id for SMS
   *
   * `GET /api/v2/routing/sms/addresses/{addressId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): sms:phoneNumber:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-addresses--addressId-
   */
  async getRoutingSmsAddress(params: Routing_getRoutingSmsAddressParams, options?: RequestOptions): Promise<Schemas.SmsAddress> {
    return this.http.request<Schemas.SmsAddress>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/sms/addresses/{addressId}",
      pathParams: { addressId: params.addressId },
    });
  }

  /**
   * Delete an Address by Id for SMS
   *
   * `DELETE /api/v2/routing/sms/addresses/{addressId}`
   * OAuth Scopes: routing
   * Permissions (ALL): sms:phoneNumber:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-sms-addresses--addressId-
   */
  async deleteRoutingSmsAddress(params: Routing_deleteRoutingSmsAddressParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/sms/addresses/{addressId}",
      pathParams: { addressId: params.addressId },
    });
  }

  /**
   * Get a list of available phone numbers for SMS provisioning.
   *
   * This request will return up to 30 random phone numbers matching the criteria specified.  To get additional phone numbers repeat the request.
   *
   * `GET /api/v2/routing/sms/availablephonenumbers`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): sms:phoneNumber:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-availablephonenumbers
   */
  async getRoutingSmsAvailablephonenumbers(params: Routing_getRoutingSmsAvailablephonenumbersParams, options?: RequestOptions): Promise<Schemas.SMSAvailablePhoneNumberEntityListing> {
    return this.http.request<Schemas.SMSAvailablePhoneNumberEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/sms/availablephonenumbers",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a SMS identity resolution settings.
   *
   * `GET /api/v2/routing/sms/identityresolution/phonenumbers/{addressId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): sms:identityResolution:view, sms:phoneNumber:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-identityresolution-phonenumbers--addressId-
   */
  async getRoutingSmsIdentityresolutionPhonenumber(params: Routing_getRoutingSmsIdentityresolutionPhonenumberParams, options?: RequestOptions): Promise<Schemas.SmsIdentityResolutionConfig> {
    return this.http.request<Schemas.SmsIdentityResolutionConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/sms/identityresolution/phonenumbers/{addressId}",
      pathParams: { addressId: params.addressId },
    });
  }

  /**
   * Update an SMS identity resolution settings.
   *
   * `PUT /api/v2/routing/sms/identityresolution/phonenumbers/{addressId}`
   * OAuth Scopes: routing
   * Permissions (ALL): sms:identityResolution:edit, sms:phoneNumber:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-sms-identityresolution-phonenumbers--addressId-
   */
  async putRoutingSmsIdentityresolutionPhonenumber(params: Routing_putRoutingSmsIdentityresolutionPhonenumberParams, options?: RequestOptions): Promise<Schemas.SmsIdentityResolutionConfig> {
    return this.http.request<Schemas.SmsIdentityResolutionConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/sms/identityresolution/phonenumbers/{addressId}",
      pathParams: { addressId: params.addressId },
      body: params.body,
    });
  }

  /**
   * Get a list of provisioned phone numbers.
   *
   * When no supported content profile is explicitly set, the system uses the "SMS Default" profile. This default profile allows all media types (*\/*) for inbound messages and specific image types (image/gif, image/jpeg, image/png) for outbound messages. The "SMS Default" profile does not have an ID and cannot be modified. To customize media filtering, create and assign a custom supported content profile.
   *
   * `GET /api/v2/routing/sms/phonenumbers`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): sms:phoneNumber:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-phonenumbers
   */
  async getRoutingSmsPhonenumbers(params: Routing_getRoutingSmsPhonenumbersParams = {}, options?: RequestOptions): Promise<Schemas.SmsPhoneNumberEntityListing> {
    return this.http.request<Schemas.SmsPhoneNumberEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/sms/phonenumbers",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { phoneNumberType: "multi", phoneNumberStatus: "multi", countryCode: "multi", expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Provision a phone number for SMS
   *
   * When provisioning an MMS-capable phone number, if no supported content profile is specified in the request, the system automatically assigns the "SMS Default" profile. This default profile allows all media types (*\/*) for inbound messages and specific image types (image/gif, image/jpeg, image/png) for outbound messages. To use custom media filtering, specify a supported content profile ID in the request body.
   *
   * `POST /api/v2/routing/sms/phonenumbers`
   * OAuth Scopes: routing
   * Permissions (ALL): sms:phoneNumber:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-sms-phonenumbers
   */
  async postRoutingSmsPhonenumbers(params: Routing_postRoutingSmsPhonenumbersParams, options?: RequestOptions): Promise<Schemas.SmsPhoneNumber> {
    return this.http.request<Schemas.SmsPhoneNumber>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/sms/phonenumbers",
      body: params.body,
    });
  }

  /**
   * Imports a phone number for SMS
   *
   * `POST /api/v2/routing/sms/phonenumbers/import`
   * OAuth Scopes: routing
   * Permissions (ALL): sms:phoneNumber:byoImport
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-sms-phonenumbers-import
   */
  async postRoutingSmsPhonenumbersImport(params: Routing_postRoutingSmsPhonenumbersImportParams, options?: RequestOptions): Promise<Schemas.SmsPhoneNumber> {
    return this.http.request<Schemas.SmsPhoneNumber>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/sms/phonenumbers/import",
      body: params.body,
    });
  }

  /**
   * Get a phone number provisioned for SMS.
   *
   * When no supported content profile is explicitly set on an MMS-capable phone number, the system uses the "SMS Default" profile. This default profile allows all media types (*\/*) for inbound messages and specific image types (image/gif, image/jpeg, image/png) for outbound messages. The "SMS Default" profile does not have an ID and cannot be modified. To customize media filtering, create and assign a custom supported content profile using the PATCH endpoint.
   *
   * `GET /api/v2/routing/sms/phonenumbers/{phoneNumberId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): sms:phoneNumber:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-sms-phonenumbers--phoneNumberId-
   */
  async getRoutingSmsPhonenumber(params: Routing_getRoutingSmsPhonenumberParams, options?: RequestOptions): Promise<Schemas.SmsPhoneNumber> {
    return this.http.request<Schemas.SmsPhoneNumber>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/sms/phonenumbers/{phoneNumberId}",
      pathParams: { phoneNumberId: params.phoneNumberId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a phone number provisioned for SMS.
   *
   * Use this endpoint to assign a custom supported content profile to an MMS-capable phone number. If no supported content profile is set, the phone number uses the "SMS Default" profile, which allows all media types (*\/*) for inbound messages and specific image types (image/gif, image/jpeg, image/png) for outbound messages. To customize media filtering, provide a supported content profile ID in the request body.
   *
   * `PATCH /api/v2/routing/sms/phonenumbers/{phoneNumberId}`
   * OAuth Scopes: routing
   * Permissions (ALL): sms:phoneNumber:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-routing-sms-phonenumbers--phoneNumberId-
   */
  async patchRoutingSmsPhonenumber(params: Routing_patchRoutingSmsPhonenumberParams, options?: RequestOptions): Promise<Schemas.SmsPhoneNumber> {
    return this.http.request<Schemas.SmsPhoneNumber>({
      ...options,
      method: "PATCH",
      path: "/api/v2/routing/sms/phonenumbers/{phoneNumberId}",
      pathParams: { phoneNumberId: params.phoneNumberId },
      body: params.body,
    });
  }

  /**
   * Delete a phone number provisioned for SMS.
   *
   * `DELETE /api/v2/routing/sms/phonenumbers/{phoneNumberId}`
   * OAuth Scopes: routing
   * Permissions (ALL): sms:phoneNumber:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-sms-phonenumbers--phoneNumberId-
   */
  async deleteRoutingSmsPhonenumber(params: Routing_deleteRoutingSmsPhonenumberParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/sms/phonenumbers/{phoneNumberId}",
      pathParams: { phoneNumberId: params.phoneNumberId },
    });
  }

  /**
   * Get the user's Direct Routing Backup settings.
   *
   * `GET /api/v2/routing/users/{userId}/directroutingbackup/settings`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:directRoutingBackup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-users--userId--directroutingbackup-settings
   */
  async getRoutingUserDirectroutingbackupSettings(params: Routing_getRoutingUserDirectroutingbackupSettingsParams, options?: RequestOptions): Promise<Schemas.AgentDirectRoutingBackupSettings> {
    return this.http.request<Schemas.AgentDirectRoutingBackupSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/users/{userId}/directroutingbackup/settings",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update the user's Direct Routing Backup settings.
   *
   * `PUT /api/v2/routing/users/{userId}/directroutingbackup/settings`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:directRoutingBackup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-users--userId--directroutingbackup-settings
   */
  async putRoutingUserDirectroutingbackupSettings(params: Routing_putRoutingUserDirectroutingbackupSettingsParams, options?: RequestOptions): Promise<Schemas.AgentDirectRoutingBackupSettings> {
    return this.http.request<Schemas.AgentDirectRoutingBackupSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/users/{userId}/directroutingbackup/settings",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Delete the user's Direct Routing Backup settings and revert to the Direct Routing Queue default.
   *
   * `DELETE /api/v2/routing/users/{userId}/directroutingbackup/settings`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:directRoutingBackup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-users--userId--directroutingbackup-settings
   */
  async deleteRoutingUserDirectroutingbackupSettings(params: Routing_deleteRoutingUserDirectroutingbackupSettingsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/users/{userId}/directroutingbackup/settings",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Get the user's max utilization settings.  If not configured, the organization-wide default is returned.
   *
   * `GET /api/v2/routing/users/{userId}/utilization`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:utilization:manage, routing:utilization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-users--userId--utilization
   */
  async getRoutingUserUtilization(params: Routing_getRoutingUserUtilizationParams, options?: RequestOptions): Promise<Schemas.AgentMaxUtilizationResponse> {
    return this.http.request<Schemas.AgentMaxUtilizationResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/users/{userId}/utilization",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update the user's max utilization settings.  Include only those media types requiring custom configuration. Any omitted media types will be set to the organization's default values.
   *
   * `PUT /api/v2/routing/users/{userId}/utilization`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:utilization:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-users--userId--utilization
   */
  async putRoutingUserUtilization(params: Routing_putRoutingUserUtilizationParams, options?: RequestOptions): Promise<Schemas.AgentMaxUtilizationResponse> {
    return this.http.request<Schemas.AgentMaxUtilizationResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/users/{userId}/utilization",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Delete the user's max utilization settings and revert to the organization-wide default.
   *
   * `DELETE /api/v2/routing/users/{userId}/utilization`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:utilization:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-users--userId--utilization
   */
  async deleteRoutingUserUtilization(params: Routing_deleteRoutingUserUtilizationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/users/{userId}/utilization",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Get the organization-wide max utilization settings.
   *
   * `GET /api/v2/routing/utilization`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:utilization:manage, routing:utilization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-utilization
   */
  async getRoutingUtilization(options?: RequestOptions): Promise<Schemas.UtilizationResponse> {
    return this.http.request<Schemas.UtilizationResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/utilization",
    });
  }

  /**
   * Update the organization-wide max utilization settings.  Include only those media types requiring custom configuration. Any omitted media types will be set to the system default values.
   *
   * `PUT /api/v2/routing/utilization`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:utilization:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-utilization
   */
  async putRoutingUtilization(params: Routing_putRoutingUtilizationParams, options?: RequestOptions): Promise<Schemas.UtilizationResponse> {
    return this.http.request<Schemas.UtilizationResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/utilization",
      body: params.body,
    });
  }

  /**
   * Delete the organization-wide max utilization settings and revert to the system default.
   *
   * `DELETE /api/v2/routing/utilization`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:utilization:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-utilization
   */
  async deleteRoutingUtilization(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/utilization",
    });
  }

  /**
   * Get list of utilization labels
   *
   * `GET /api/v2/routing/utilization/labels`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:utilization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-utilization-labels
   */
  async getRoutingUtilizationLabels(params: Routing_getRoutingUtilizationLabelsParams = {}, options?: RequestOptions): Promise<Schemas.UtilizationLabelEntityListing> {
    return this.http.request<Schemas.UtilizationLabelEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/utilization/labels",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a utilization label
   *
   * `POST /api/v2/routing/utilization/labels`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:utilization:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-utilization-labels
   */
  async postRoutingUtilizationLabels(params: Routing_postRoutingUtilizationLabelsParams, options?: RequestOptions): Promise<Schemas.UtilizationLabel> {
    return this.http.request<Schemas.UtilizationLabel>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/utilization/labels",
      body: params.body,
    });
  }

  /**
   * Get details about this utilization label
   *
   * `GET /api/v2/routing/utilization/labels/{labelId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:utilization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-utilization-labels--labelId-
   */
  async getRoutingUtilizationLabel(params: Routing_getRoutingUtilizationLabelParams, options?: RequestOptions): Promise<Schemas.UtilizationLabel> {
    return this.http.request<Schemas.UtilizationLabel>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/utilization/labels/{labelId}",
      pathParams: { labelId: params.labelId },
    });
  }

  /**
   * Update a utilization label
   *
   * `PUT /api/v2/routing/utilization/labels/{labelId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:utilization:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-utilization-labels--labelId-
   */
  async putRoutingUtilizationLabel(params: Routing_putRoutingUtilizationLabelParams, options?: RequestOptions): Promise<Schemas.UtilizationLabel> {
    return this.http.request<Schemas.UtilizationLabel>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/utilization/labels/{labelId}",
      pathParams: { labelId: params.labelId },
      body: params.body,
    });
  }

  /**
   * Delete a utilization label
   *
   * `DELETE /api/v2/routing/utilization/labels/{labelId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:utilization:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-utilization-labels--labelId-
   */
  async deleteRoutingUtilizationLabel(params: Routing_deleteRoutingUtilizationLabelParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/utilization/labels/{labelId}",
      pathParams: { labelId: params.labelId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get list of agent ids associated with a utilization label
   *
   * `GET /api/v2/routing/utilization/labels/{labelId}/agents`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:utilization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-utilization-labels--labelId--agents
   */
  async getRoutingUtilizationLabelAgents(params: Routing_getRoutingUtilizationLabelAgentsParams, options?: RequestOptions): Promise<{ [key: string]: unknown }[]> {
    return this.http.request<{ [key: string]: unknown }[]>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/utilization/labels/{labelId}/agents",
      pathParams: { labelId: params.labelId },
    });
  }

  /**
   * Get list of wrapup codes.
   *
   * `GET /api/v2/routing/wrapupcodes`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:wrapupCode:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-wrapupcodes
   */
  async getRoutingWrapupcodes(params: Routing_getRoutingWrapupcodesParams = {}, options?: RequestOptions): Promise<Schemas.WrapupCodeEntityListing> {
    return this.http.request<Schemas.WrapupCodeEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/wrapupcodes",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a wrap-up code
   *
   * `POST /api/v2/routing/wrapupcodes`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:wrapupCode:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-routing-wrapupcodes
   */
  async postRoutingWrapupcodes(params: Routing_postRoutingWrapupcodesParams, options?: RequestOptions): Promise<Schemas.WrapupCode> {
    return this.http.request<Schemas.WrapupCode>({
      ...options,
      method: "POST",
      path: "/api/v2/routing/wrapupcodes",
      body: params.body,
    });
  }

  /**
   * Get a paged listing of simplified wrapup code objects, filterable by name, wrapup code ID(s), or division ID(s).
   *
   * Specifying both name and ID parameters is not supported.
   *
   * `GET /api/v2/routing/wrapupcodes/divisionviews`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:wrapupCode:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-wrapupcodes-divisionviews
   */
  async getRoutingWrapupcodesDivisionviews(params: Routing_getRoutingWrapupcodesDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.WrapupCodeEntityListing> {
    return this.http.request<Schemas.WrapupCodeEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/wrapupcodes/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a simplified wrap-up code.
   *
   * `GET /api/v2/routing/wrapupcodes/divisionviews/{codeId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:wrapupCode:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-wrapupcodes-divisionviews--codeId-
   */
  async getRoutingWrapupcodesDivisionview(params: Routing_getRoutingWrapupcodesDivisionviewParams, options?: RequestOptions): Promise<Schemas.WrapupCode> {
    return this.http.request<Schemas.WrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/wrapupcodes/divisionviews/{codeId}",
      pathParams: { codeId: params.codeId },
    });
  }

  /**
   * Get details about this wrap-up code.
   *
   * `GET /api/v2/routing/wrapupcodes/{codeId}`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ALL): routing:wrapupCode:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-routing-wrapupcodes--codeId-
   */
  async getRoutingWrapupcode(params: Routing_getRoutingWrapupcodeParams, options?: RequestOptions): Promise<Schemas.WrapupCode> {
    return this.http.request<Schemas.WrapupCode>({
      ...options,
      method: "GET",
      path: "/api/v2/routing/wrapupcodes/{codeId}",
      pathParams: { codeId: params.codeId },
    });
  }

  /**
   * Update wrap-up code
   *
   * `PUT /api/v2/routing/wrapupcodes/{codeId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:wrapupCode:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-routing-wrapupcodes--codeId-
   */
  async putRoutingWrapupcode(params: Routing_putRoutingWrapupcodeParams, options?: RequestOptions): Promise<Schemas.WrapupCode> {
    return this.http.request<Schemas.WrapupCode>({
      ...options,
      method: "PUT",
      path: "/api/v2/routing/wrapupcodes/{codeId}",
      pathParams: { codeId: params.codeId },
      body: params.body,
    });
  }

  /**
   * Delete wrap-up code
   *
   * `DELETE /api/v2/routing/wrapupcodes/{codeId}`
   * OAuth Scopes: routing
   * Permissions (ALL): routing:wrapupCode:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-routing-wrapupcodes--codeId-
   */
  async deleteRoutingWrapupcode(params: Routing_deleteRoutingWrapupcodeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/routing/wrapupcodes/{codeId}",
      pathParams: { codeId: params.codeId },
    });
  }

  /**
   * Get queues for user
   *
   * `GET /api/v2/users/{userId}/queues`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--queues
   */
  async getUserQueues(params: Routing_getUserQueuesParams, options?: RequestOptions): Promise<Schemas.UserQueueEntityListing> {
    return this.http.request<Schemas.UserQueueEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/queues",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Join or unjoin a set of queues for a user
   *
   * Users can only be joined to queues where they have membership. Non-member user-queue pairs in the request will be disregarded. Note: This operation is processed asynchronously and the response data may not reflect the final state. Changes may take time to propagate. Query the GET endpoint after a delay to retrieve the current membership status.
   *
   * `PATCH /api/v2/users/{userId}/queues`
   * OAuth Scopes: users
   * Permissions (ANY): routing:queue:join, routing:queueMember:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--queues
   */
  async patchUserQueues(params: Routing_patchUserQueuesParams, options?: RequestOptions): Promise<Schemas.UserQueueEntityListing> {
    return this.http.request<Schemas.UserQueueEntityListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/queues",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Join or unjoin a queue for a user
   *
   * `PATCH /api/v2/users/{userId}/queues/{queueId}`
   * OAuth Scopes: users
   * Permissions (ANY): routing:queue:join, routing:queueMember:manage
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--queues--queueId-
   */
  async patchUserQueue(params: Routing_patchUserQueueParams, options?: RequestOptions): Promise<Schemas.UserQueue> {
    return this.http.request<Schemas.UserQueue>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/queues/{queueId}",
      pathParams: { queueId: params.queueId, userId: params.userId },
      body: params.body,
    });
  }

  /**
   * List routing languages assigned to a user
   *
   * `GET /api/v2/users/{userId}/routinglanguages`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--routinglanguages
   */
  async getUserRoutinglanguages(params: Routing_getUserRoutinglanguagesParams, options?: RequestOptions): Promise<Schemas.UserLanguageEntityListing> {
    return this.http.request<Schemas.UserLanguageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/routinglanguages",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Assign a routing language to a user
   *
   * `POST /api/v2/users/{userId}/routinglanguages`
   * OAuth Scopes: users
   * Permissions (ANY): routing:language:assign, routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--routinglanguages
   */
  async postUserRoutinglanguages(params: Routing_postUserRoutinglanguagesParams, options?: RequestOptions): Promise<Schemas.UserRoutingLanguage> {
    return this.http.request<Schemas.UserRoutingLanguage>({
      ...options,
      method: "POST",
      path: "/api/v2/users/{userId}/routinglanguages",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Assign multiple routing languages to a user. Max 50 routing languages in request body
   *
   * `PATCH /api/v2/users/{userId}/routinglanguages/bulk`
   * OAuth Scopes: users
   * Permissions (ANY): routing:language:assign, routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--routinglanguages-bulk
   */
  async patchUserRoutinglanguagesBulk(params: Routing_patchUserRoutinglanguagesBulkParams, options?: RequestOptions): Promise<Schemas.UserLanguageEntityListing> {
    return this.http.request<Schemas.UserLanguageEntityListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/routinglanguages/bulk",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Update an assigned routing language's proficiency
   *
   * `PATCH /api/v2/users/{userId}/routinglanguages/{languageId}`
   * OAuth Scopes: users
   * Permissions (ANY): routing:language:assign, routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--routinglanguages--languageId-
   */
  async patchUserRoutinglanguage(params: Routing_patchUserRoutinglanguageParams, options?: RequestOptions): Promise<Schemas.UserRoutingLanguage> {
    return this.http.request<Schemas.UserRoutingLanguage>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/routinglanguages/{languageId}",
      pathParams: { userId: params.userId, languageId: params.languageId },
      body: params.body,
    });
  }

  /**
   * Remove a routing language from a user
   *
   * `DELETE /api/v2/users/{userId}/routinglanguages/{languageId}`
   * OAuth Scopes: users
   * Permissions (ANY): routing:language:assign, routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--routinglanguages--languageId-
   */
  async deleteUserRoutinglanguage(params: Routing_deleteUserRoutinglanguageParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/{userId}/routinglanguages/{languageId}",
      pathParams: { userId: params.userId, languageId: params.languageId },
    });
  }

  /**
   * List routing skills assigned to a user
   *
   * `GET /api/v2/users/{userId}/routingskills`
   * OAuth Scopes: users, users:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--routingskills
   */
  async getUserRoutingskills(params: Routing_getUserRoutingskillsParams, options?: RequestOptions): Promise<Schemas.UserSkillEntityListing> {
    return this.http.request<Schemas.UserSkillEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/routingskills",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Assign a routing skill to a user
   *
   * `POST /api/v2/users/{userId}/routingskills`
   * OAuth Scopes: users
   * Permissions (ALL): routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--routingskills
   */
  async postUserRoutingskills(params: Routing_postUserRoutingskillsParams, options?: RequestOptions): Promise<Schemas.UserRoutingSkill> {
    return this.http.request<Schemas.UserRoutingSkill>({
      ...options,
      method: "POST",
      path: "/api/v2/users/{userId}/routingskills",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Assign multiple routing skills to a user, replacing any current assignments
   *
   * `PUT /api/v2/users/{userId}/routingskills/bulk`
   * OAuth Scopes: users
   * Permissions (ALL): routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--routingskills-bulk
   */
  async putUserRoutingskillsBulk(params: Routing_putUserRoutingskillsBulkParams, options?: RequestOptions): Promise<Schemas.UserSkillEntityListing> {
    return this.http.request<Schemas.UserSkillEntityListing>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/routingskills/bulk",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Assign multiple routing skills to a user
   *
   * `PATCH /api/v2/users/{userId}/routingskills/bulk`
   * OAuth Scopes: users
   * Permissions (ALL): routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--routingskills-bulk
   */
  async patchUserRoutingskillsBulk(params: Routing_patchUserRoutingskillsBulkParams, options?: RequestOptions): Promise<Schemas.UserSkillEntityListing> {
    return this.http.request<Schemas.UserSkillEntityListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/routingskills/bulk",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Update an assigned routing skill's proficiency
   *
   * `PUT /api/v2/users/{userId}/routingskills/{skillId}`
   * OAuth Scopes: users
   * Permissions (ALL): routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--routingskills--skillId-
   */
  async putUserRoutingskill(params: Routing_putUserRoutingskillParams, options?: RequestOptions): Promise<Schemas.UserRoutingSkill> {
    return this.http.request<Schemas.UserRoutingSkill>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{userId}/routingskills/{skillId}",
      pathParams: { userId: params.userId, skillId: params.skillId },
      body: params.body,
    });
  }

  /**
   * Remove a routing skill from a user
   *
   * `DELETE /api/v2/users/{userId}/routingskills/{skillId}`
   * OAuth Scopes: users
   * Permissions (ALL): routing:skill:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--routingskills--skillId-
   */
  async deleteUserRoutingskill(params: Routing_deleteUserRoutingskillParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/{userId}/routingskills/{skillId}",
      pathParams: { userId: params.userId, skillId: params.skillId },
    });
  }

  /**
   * Get skill groups for a user
   *
   * `GET /api/v2/users/{userId}/skillgroups`
   * OAuth Scopes: routing, routing:readonly
   * Permissions (ANY): routing:skillGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--skillgroups
   */
  async getUserSkillgroups(params: Routing_getUserSkillgroupsParams, options?: RequestOptions): Promise<Schemas.UserSkillGroupEntityListing> {
    return this.http.request<Schemas.UserSkillGroupEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/skillgroups",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
