/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Outbound (outbound)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Outbound_getOutboundAttemptlimitsParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Whether to return an empty page when there are no results for that page */
    allowEmptyResult?: boolean;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_postOutboundAttemptlimitsParams {
  /** AttemptLimits */
  body: Schemas.AttemptLimits;
}

export interface Outbound_getOutboundAttemptlimitParams {
  /** Attempt limits ID */
  attemptLimitsId: string;
}

export interface Outbound_putOutboundAttemptlimitParams {
  /** Attempt limits ID */
  attemptLimitsId: string;
  /** AttemptLimits */
  body: Schemas.AttemptLimits;
}

export interface Outbound_deleteOutboundAttemptlimitParams {
  /** Attempt limits ID */
  attemptLimitsId: string;
}

export interface Outbound_getOutboundCallabletimesetsParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Whether to return an empty page when there are no results for that page */
    allowEmptyResult?: boolean;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_postOutboundCallabletimesetsParams {
  /** DialerCallableTimeSet */
  body: Schemas.CallableTimeSet;
}

export interface Outbound_getOutboundCallabletimesetParams {
  /** Callable Time Set ID */
  callableTimeSetId: string;
}

export interface Outbound_putOutboundCallabletimesetParams {
  /** Callable Time Set ID */
  callableTimeSetId: string;
  /** DialerCallableTimeSet */
  body: Schemas.CallableTimeSet;
}

export interface Outbound_deleteOutboundCallabletimesetParams {
  /** Callable Time Set ID */
  callableTimeSetId: string;
}

export interface Outbound_getOutboundCallanalysisresponsesetsParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Whether to return an empty page when there are no results for that page */
    allowEmptyResult?: boolean;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_postOutboundCallanalysisresponsesetsParams {
  /** ResponseSet */
  body: Schemas.ResponseSet;
}

export interface Outbound_getOutboundCallanalysisresponsesetParams {
  /** Call Analysis Response Set ID */
  callAnalysisSetId: string;
}

export interface Outbound_putOutboundCallanalysisresponsesetParams {
  /** Call Analysis Response Set ID */
  callAnalysisSetId: string;
  /** ResponseSet */
  body: Schemas.ResponseSet;
}

export interface Outbound_deleteOutboundCallanalysisresponsesetParams {
  /** Call Analysis Response Set ID */
  callAnalysisSetId: string;
}

export interface Outbound_getOutboundCampaignrulesParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Whether to return an empty page when there are no results for that page */
    allowEmptyResult?: boolean;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_postOutboundCampaignrulesParams {
  /** CampaignRule */
  body: Schemas.CampaignRule;
}

export interface Outbound_getOutboundCampaignruleParams {
  /** Campaign Rule ID */
  campaignRuleId: string;
}

export interface Outbound_putOutboundCampaignruleParams {
  /** Campaign Rule ID */
  campaignRuleId: string;
  /** CampaignRule */
  body: Schemas.CampaignRule;
}

export interface Outbound_deleteOutboundCampaignruleParams {
  /** Campaign Rule ID */
  campaignRuleId: string;
}

export interface Outbound_getOutboundCampaignsParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** id */
    id?: string[];
    /** Contact List ID */
    contactListId?: string;
    /** DNC list ID */
    dncListIds?: string;
    /** Distribution queue ID */
    distributionQueueId?: string;
    /** Edge group ID */
    edgeGroupId?: string;
    /** Call analysis response set ID */
    callAnalysisResponseSetId?: string;
    /** Division ID(s) */
    divisionId?: string[];
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_postOutboundCampaignsParams {
  /** Campaign */
  body: Schemas.Campaign;
  query?: {
    /** Use maxCallsPerAgent with decimal precision */
    useMaxCallsPerAgentDecimal?: "true" | "false";
  };
}

export interface Outbound_getOutboundCampaignsAllParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Campaign ID(s) */
    id?: string[];
    /** Campaign name(s) */
    name?: string;
    /** Division ID(s) */
    divisionId?: string[];
    /** Media type(s) */
    mediaType?: ("email" | "sms" | "voice" | "whatsapp")[];
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_getOutboundCampaignsAllDivisionviewsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Campaign ID(s) */
    id?: string[];
    /** Campaign name(s) */
    name?: string;
    /** Division ID(s) */
    divisionId?: string[];
    /** Media type(s) */
    mediaType?: ("email" | "sms" | "voice" | "whatsapp")[];
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_getOutboundCampaignsDivisionviewsParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** id */
    id?: string[];
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_getOutboundCampaignsDivisionviewParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_postOutboundCampaignsPerformanceQueryParams {
  /** Campaign IDs. Maximum of 50 IDs allowed. */
  body: string[];
}

export interface Outbound_postOutboundCampaignsProgressParams {
  /** Campaign IDs */
  body: string[];
}

export interface Outbound_getOutboundCampaignParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_putOutboundCampaignParams {
  /** Campaign ID */
  campaignId: string;
  /** Campaign */
  body: Schemas.Campaign;
  query?: {
    /** Use maxCallsPerAgent with decimal precision */
    useMaxCallsPerAgentDecimal?: "true" | "false";
  };
}

export interface Outbound_patchOutboundCampaignParams {
  /** Campaign ID */
  campaignId: string;
  /** CampaignPatchRequest */
  body: Schemas.CampaignPatchRequest;
}

export interface Outbound_deleteOutboundCampaignParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_postOutboundCampaignAgentownedmappingpreviewParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_getOutboundCampaignAgentownedmappingpreviewResultsParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_putOutboundCampaignAgentParams {
  /** Campaign ID */
  campaignId: string;
  /** Agent's user ID */
  userId: string;
  /** agent */
  body: Schemas.Agent;
}

export interface Outbound_postOutboundCampaignCallbackScheduleParams {
  /** Campaign ID */
  campaignId: string;
  /** ContactCallbackRequest */
  body: Schemas.ContactCallbackRequest;
}

export interface Outbound_getOutboundCampaignDiagnosticsParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_getOutboundCampaignInteractionsParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_getOutboundCampaignLinedistributionParams {
  /** Campaign ID */
  campaignId: string;
  query?: {
    /** If true will return only active Campaigns */
    includeOnlyActiveCampaigns?: boolean;
    /** Edge group to be used in line distribution calculations instead of current Campaign's Edge Group. Campaign's Site and Edge Group are mutually exclusive. */
    edgeGroupId?: string;
    /** Site to be used in line distribution calculations instead of current Campaign's Site.  Campaign's Site and Edge Group are mutually exclusive. */
    siteId?: string;
    /** Enable usage of weight, this value overrides current Campaign's setting in line distribution calculations */
    useWeight?: boolean;
    /** Relative weight to be used in line distribution calculations instead of current Campaign's relative weight */
    relativeWeight?: number;
    /** The number of outbound lines to be used in line distribution calculations, instead of current Campaign's Outbound Lines Count */
    outboundLineCount?: number;
  };
}

export interface Outbound_getOutboundCampaignProgressParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_deleteOutboundCampaignProgressParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_getOutboundCampaignSkillcombinationsParams {
  /** Campaign ID */
  campaignId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Outbound_postOutboundCampaignStartParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_getOutboundCampaignStatsParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_postOutboundCampaignStopParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_getOutboundContactlistfiltersParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Whether to return an empty page when there are no results for that page */
    allowEmptyResult?: boolean;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
    /** Contact List ID */
    contactListId?: string;
  };
}

export interface Outbound_postOutboundContactlistfiltersParams {
  /** ContactListFilter */
  body: Schemas.ContactListFilter;
}

export interface Outbound_postOutboundContactlistfiltersBulkRetrieveParams {
  /** The contact list filters to retrieve */
  body: Schemas.ContactListFilterBulkRetrieveBody;
}

export interface Outbound_postOutboundContactlistfiltersPreviewParams {
  /** ContactListFilter */
  body: Schemas.ContactListFilter;
}

export interface Outbound_getOutboundContactlistfilterParams {
  /** Contact List Filter ID */
  contactListFilterId: string;
}

export interface Outbound_putOutboundContactlistfilterParams {
  /** Contact List Filter ID */
  contactListFilterId: string;
  /** ContactListFilter */
  body: Schemas.ContactListFilter;
}

export interface Outbound_deleteOutboundContactlistfilterParams {
  /** Contact List Filter ID */
  contactListFilterId: string;
}

export interface Outbound_getOutboundContactlistsParams {
  query?: {
    /** Include import status */
    includeImportStatus?: boolean;
    /** Include size */
    includeSize?: boolean;
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Whether to return an empty page when there are no results for that page */
    allowEmptyResult?: boolean;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** id */
    id?: string[];
    /** Division ID(s) */
    divisionId?: string[];
    /** Filter by time zone */
    timeZone?: string;
    /** Filter by expiration date. Supports filter type prefixes, e.g. greaterthan:2025-01-01T00:00:00Z. Multiple values narrow the range. See https://developer.genesys.cloud/routing/outbound/filter-type */
    dateExpiration?: string[];
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_postOutboundContactlistsParams {
  /** ContactList */
  body: Schemas.ContactList;
}

export interface Outbound_deleteOutboundContactlistsParams {
  query: {
    /** contact list id(s) to delete */
    id: string[];
  };
}

export interface Outbound_postOutboundContactlistsBulkUpdateParams {
  /** Contact lists bulk edit request. */
  body: Schemas.ContactListsBulkEditRequest;
}

export interface Outbound_getOutboundContactlistsDivisionviewsParams {
  query?: {
    /** Include import status */
    includeImportStatus?: boolean;
    /** Include size */
    includeSize?: boolean;
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** id */
    id?: string[];
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_getOutboundContactlistsDivisionviewParams {
  /** Contactlist ID */
  contactListId: string;
  query?: {
    /** Include import status */
    includeImportStatus?: boolean;
    /** Include size */
    includeSize?: boolean;
  };
}

export interface Outbound_postOutboundContactlistsUploadsParams {
  /** contactListUploadUrlRequest */
  body: Schemas.ContactListUploadUrlRequest;
}

export interface Outbound_getOutboundContactlistParams {
  /** ContactList ID */
  contactListId: string;
  query?: {
    /** Import status */
    includeImportStatus?: boolean;
    /** Include size */
    includeSize?: boolean;
  };
}

export interface Outbound_putOutboundContactlistParams {
  /** ContactList ID */
  contactListId: string;
  /** ContactList */
  body: Schemas.ContactList;
}

export interface Outbound_deleteOutboundContactlistParams {
  /** ContactList ID */
  contactListId: string;
}

export interface Outbound_postOutboundContactlistClearParams {
  /** Contact List ID */
  contactListId: string;
}

export interface Outbound_postOutboundContactlistContactsParams {
  /** Contact List ID */
  contactListId: string;
  /** Contact */
  body: Schemas.WritableDialerContact[];
  query?: {
    /** Contact priority. True means the contact(s) will be dialed next; false means the contact will go to the end of the contact queue. */
    priority?: boolean;
    /** Clear system data. True means the system columns (attempts, callable status, etc) stored on the contact will be cleared if the contact already exists; false means they won't. */
    clearSystemData?: boolean;
    /** Do not queue. True means that updated contacts will not have their positions in the queue altered, so contacts that have already been dialed will not be redialed. For new contacts, this parameter has no effect; False means that updated contacts will be re-queued, according to the 'priority' parameter. */
    doNotQueue?: boolean;
  };
}

export interface Outbound_deleteOutboundContactlistContactsParams {
  /** Contact List ID */
  contactListId: string;
  query: {
    /** ContactIds to delete. */
    contactIds: string[];
  };
}

export interface Outbound_postOutboundContactlistContactsBulkParams {
  /** Contact List ID */
  contactListId: string;
  /** ContactIds to get. */
  body: string[];
}

export interface Outbound_getOutboundContactlistContactsBulkJobsParams {
  /** Contact List ID */
  contactListId: string;
}

export interface Outbound_getOutboundContactlistContactsBulkJobParams {
  /** Contact List ID */
  contactListId: string;
  /** Job ID */
  jobId: string;
}

export interface Outbound_postOutboundContactlistContactsBulkRemoveParams {
  /** Contact List ID */
  contactListId: string;
  /** Contact filter information. */
  body: Schemas.ContactBulkSearchParameters;
}

export interface Outbound_postOutboundContactlistContactsBulkUpdateParams {
  /** Contact List ID */
  contactListId: string;
  /** Contact bulk edit request information. */
  body: Schemas.ContactBulkEditRequest;
}

export interface Outbound_postOutboundContactlistContactsSearchParams {
  /** Contact List ID */
  contactListId: string;
  /** Contact search parameters. */
  body: Schemas.ContactListingRequest;
}

export interface Outbound_postOutboundContactlistContactsSearchCountsParams {
  /** Contact List ID */
  contactListId: string;
  /** Contact count parameters. */
  body: Schemas.ContactSearchCountRequest;
}

export interface Outbound_getOutboundContactlistContactParams {
  /** Contact List ID */
  contactListId: string;
  /** Contact ID */
  contactId: string;
}

export interface Outbound_putOutboundContactlistContactParams {
  /** Contact List ID */
  contactListId: string;
  /** Contact ID */
  contactId: string;
  /** Contact */
  body: Schemas.DialerContact;
}

export interface Outbound_deleteOutboundContactlistContactParams {
  /** Contact List ID */
  contactListId: string;
  /** Contact ID */
  contactId: string;
}

export interface Outbound_getOutboundContactlistExportParams {
  /** ContactList ID */
  contactListId: string;
  query?: {
    /** Redirect to download uri */
    download?: string;
  };
}

export interface Outbound_postOutboundContactlistExportParams {
  /** ContactList ID */
  contactListId: string;
  /** Export information to get */
  body?: Schemas.ContactsExportRequest;
}

export interface Outbound_getOutboundContactlistImportstatusParams {
  /** ContactList ID */
  contactListId: string;
}

export interface Outbound_getOutboundContactlistTimezonemappingpreviewParams {
  /** ContactList ID */
  contactListId: string;
}

export interface Outbound_getOutboundContactlisttemplatesParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Whether to return an empty page when there are no results for that page */
    allowEmptyResult?: boolean;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** Filter by time zone */
    timeZone?: string;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_postOutboundContactlisttemplatesParams {
  /** ContactListTemplate */
  body: Schemas.ContactListTemplate;
}

export interface Outbound_deleteOutboundContactlisttemplatesParams {
  query: {
    /** contact list template id(s) to delete */
    id: string[];
  };
}

export interface Outbound_postOutboundContactlisttemplatesBulkAddParams {
  /** contact list template(s) to add */
  body: Schemas.ContactListTemplate[];
}

export interface Outbound_postOutboundContactlisttemplatesBulkRetrieveParams {
  /** contact list templates to get */
  body: Schemas.ContactListTemplateBulkRetrieveBody;
}

export interface Outbound_getOutboundContactlisttemplateParams {
  /** ContactListTemplate ID */
  contactListTemplateId: string;
}

export interface Outbound_putOutboundContactlisttemplateParams {
  /** ContactListTemplate ID */
  contactListTemplateId: string;
  /** ContactListTemplate */
  body: Schemas.ContactListTemplate;
}

export interface Outbound_deleteOutboundContactlisttemplateParams {
  /** ContactListTemplate ID */
  contactListTemplateId: string;
}

export interface Outbound_postOutboundConversationDncParams {
  /** Conversation ID */
  conversationId: string;
}

export interface Outbound_postOutboundDiagnosticsCampaignsCurrentstateBulkParams {
  /** Campaign IDs to retrieve diagnostic state for. */
  body: Schemas.CampaignDiagnosticCurrentStateBulkRetrieveBody;
}

export interface Outbound_getOutboundDiagnosticsCampaignCurrentstateParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_getOutboundDiagnosticsCampaignSummaryParams {
  /** Campaign ID */
  campaignId: string;
  query: {
    /** Start datetime (ISO 8601 or Unix epoch) */
    start: string;
    /** End datetime (ISO 8601 or Unix epoch) */
    end: string;
  };
}

export interface Outbound_getOutboundDigitalrulesetsParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** The field to sort by */
    sortBy?: "name";
    /** The direction to sort */
    sortOrder?: "ascending" | "descending";
    /** Name */
    name?: string;
    /** A list of digital rule set ids to bulk fetch */
    id?: string[];
  };
}

export interface Outbound_postOutboundDigitalrulesetsParams {
  /** Digital Rule Set */
  body: Schemas.DigitalRuleSet;
}

export interface Outbound_getOutboundDigitalrulesetParams {
  /** The Digital Rule Set ID */
  digitalRuleSetId: string;
}

export interface Outbound_putOutboundDigitalrulesetParams {
  /** The Digital Rule Set ID */
  digitalRuleSetId: string;
  /** Digital Rule Set */
  body: Schemas.DigitalRuleSet;
}

export interface Outbound_deleteOutboundDigitalrulesetParams {
  /** The Digital Rule Set ID */
  digitalRuleSetId: string;
}

export interface Outbound_getOutboundDnclistsParams {
  query?: {
    /** Import status */
    includeImportStatus?: boolean;
    /** Include size */
    includeSize?: boolean;
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Whether to return an empty page when there are no results for that page */
    allowEmptyResult?: boolean;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** DncSourceType */
    dncSourceType?: "rds" | "rds_custom" | "dnc.com" | "gryphon";
    /** Division ID(s) */
    divisionId?: string[];
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_postOutboundDnclistsParams {
  /** DncList */
  body: Schemas.DncListCreate;
}

export interface Outbound_getOutboundDnclistsDivisionviewsParams {
  query?: {
    /** Include import status */
    includeImportStatus?: boolean;
    /** Include size */
    includeSize?: boolean;
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** DncSourceType */
    dncSourceType?: "rds" | "rds_custom" | "dnc.com" | "gryphon";
    /** id */
    id?: string[];
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_getOutboundDnclistsDivisionviewParams {
  /** Dnclist ID */
  dncListId: string;
  query?: {
    /** Include import status */
    includeImportStatus?: boolean;
    /** Include size */
    includeSize?: boolean;
  };
}

export interface Outbound_postOutboundDnclistsUploadsParams {
  /** dncListUploadUrlRequest */
  body: Schemas.DNCListUploadUrlRequest;
}

export interface Outbound_getOutboundDnclistParams {
  /** DncList ID */
  dncListId: string;
  query?: {
    /** Import status */
    includeImportStatus?: boolean;
    /** Include size */
    includeSize?: boolean;
  };
}

export interface Outbound_putOutboundDnclistParams {
  /** DncList ID */
  dncListId: string;
  /** DncList */
  body: Schemas.DncList;
}

export interface Outbound_deleteOutboundDnclistParams {
  /** DncList ID */
  dncListId: string;
}

export interface Outbound_patchOutboundDnclistCustomexclusioncolumnsParams {
  /** DncList ID */
  dncListId: string;
  /** DNC Custom exclusion column entries */
  body: Schemas.DncPatchCustomExclusionColumnsRequest;
}

export interface Outbound_deleteOutboundDnclistCustomexclusioncolumnsParams {
  /** DncList ID */
  dncListId: string;
  query?: {
    /** Set to true to only remove DNC entries that are expired */
    expiredOnly?: boolean;
  };
}

export interface Outbound_postOutboundDnclistEmailaddressesParams {
  /** DncList ID */
  dncListId: string;
  /** DNC email addresses */
  body: string[];
}

export interface Outbound_patchOutboundDnclistEmailaddressesParams {
  /** DncList ID */
  dncListId: string;
  /** DNC Emails */
  body: Schemas.DncPatchEmailsRequest;
}

export interface Outbound_deleteOutboundDnclistEmailaddressesParams {
  /** DncList ID */
  dncListId: string;
  query?: {
    /** Set to true to only remove DNC entries that are expired */
    expiredOnly?: boolean;
  };
}

export interface Outbound_getOutboundDnclistExportParams {
  /** DncList ID */
  dncListId: string;
  query?: {
    /** Redirect to download uri */
    download?: string;
  };
}

export interface Outbound_postOutboundDnclistExportParams {
  /** DncList ID */
  dncListId: string;
}

export interface Outbound_getOutboundDnclistImportstatusParams {
  /** DncList ID */
  dncListId: string;
}

export interface Outbound_postOutboundDnclistPhonenumbersParams {
  /** DncList ID */
  dncListId: string;
  /** DNC Phone Numbers */
  body: string[];
  query?: {
    /** Expiration date for DNC phone numbers in yyyy-MM-ddTHH:mmZ format */
    expirationDateTime?: string;
  };
}

export interface Outbound_patchOutboundDnclistPhonenumbersParams {
  /** DncList ID */
  dncListId: string;
  /** DNC Phone Numbers */
  body: Schemas.DncPatchPhoneNumbersRequest;
}

export interface Outbound_deleteOutboundDnclistPhonenumbersParams {
  /** DncList ID */
  dncListId: string;
  query?: {
    /** Set to true to only remove DNC entries that are expired */
    expiredOnly?: boolean;
  };
}

export interface Outbound_patchOutboundDnclistWhatsappnumbersParams {
  /** DncList ID */
  dncListId: string;
  /** DNC whatsApp numbers */
  body: Schemas.DncPatchWhatsAppNumbersRequest;
}

export interface Outbound_deleteOutboundDnclistWhatsappnumbersParams {
  /** DncList ID */
  dncListId: string;
  query?: {
    /** Set to true to only remove DNC whatsApp numbers that are expired */
    expiredOnly?: boolean;
  };
}

export interface Outbound_getOutboundEventsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Category */
    category?: string;
    /** Level */
    level?: string;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_getOutboundEventParams {
  /** Event Log ID */
  eventId: string;
}

export interface Outbound_getOutboundFilespecificationtemplatesParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Whether to return an empty page when there are no results for that page */
    allowEmptyResult?: boolean;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_postOutboundFilespecificationtemplatesParams {
  /** FileSpecificationTemplate */
  body: Schemas.FileSpecificationTemplate;
}

export interface Outbound_deleteOutboundFilespecificationtemplatesBulkParams {
  query: {
    /** File Specification template id(s) to delete */
    id: string[];
  };
}

export interface Outbound_getOutboundFilespecificationtemplateParams {
  /** File Specification Template ID */
  fileSpecificationTemplateId: string;
}

export interface Outbound_putOutboundFilespecificationtemplateParams {
  /** File Specification Template ID */
  fileSpecificationTemplateId: string;
  /** fileSpecificationTemplate */
  body: Schemas.FileSpecificationTemplate;
}

export interface Outbound_deleteOutboundFilespecificationtemplateParams {
  /** File Specification Template ID */
  fileSpecificationTemplateId: string;
}

export interface Outbound_getOutboundImporttemplatesParams {
  query?: {
    /** Import status */
    includeImportStatus?: boolean;
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Whether to return an empty page when there are no results for that page */
    allowEmptyResult?: boolean;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
    /** Contact List Template ID */
    contactListTemplateId?: string;
  };
}

export interface Outbound_postOutboundImporttemplatesParams {
  /** ImportTemplate */
  body: Schemas.ImportTemplate;
}

export interface Outbound_deleteOutboundImporttemplatesParams {
  query: {
    /** import template id(s) to delete */
    id: string[];
  };
}

export interface Outbound_postOutboundImporttemplatesBulkAddParams {
  /** import template(s) to add */
  body: Schemas.ImportTemplate[];
}

export interface Outbound_getOutboundImporttemplateParams {
  /** Import Template ID */
  importTemplateId: string;
  query?: {
    /** Import status */
    includeImportStatus?: boolean;
  };
}

export interface Outbound_putOutboundImporttemplateParams {
  /** Import Template ID */
  importTemplateId: string;
  /** importTemplate */
  body: Schemas.ImportTemplate;
}

export interface Outbound_deleteOutboundImporttemplateParams {
  /** Import Template ID */
  importTemplateId: string;
}

export interface Outbound_getOutboundImporttemplateImportstatusParams {
  /** importTemplateId */
  importTemplateId: string;
  query?: {
    /** listNamePrefix */
    listNamePrefix?: string;
  };
}

export interface Outbound_getOutboundMessagingcampaignsParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** The field to sort by */
    sortBy?: "campaignStatus" | "name" | "type";
    /** The direction to sort */
    sortOrder?: "ascending" | "descending";
    /** Name */
    name?: string;
    /** Contact List ID */
    contactListId?: string;
    /** Division ID(s) */
    divisionId?: string[];
    /** Campaign Type */
    type?: "EMAIL" | "SMS" | "WHATSAPP";
    /** Sender SMS Phone Number */
    senderSmsPhoneNumber?: string;
    /** A list of messaging campaign ids to bulk fetch */
    id?: string[];
    /** Content template ID */
    contentTemplateId?: string;
    /** Campaign Status */
    campaignStatus?: "on" | "stopping" | "off" | "complete" | "invalid" | "forced_off" | "forced_stopping";
    /** Ruleset ID(s) */
    ruleSetIds?: string[];
  };
}

export interface Outbound_postOutboundMessagingcampaignsParams {
  /** Messaging Campaign */
  body: Schemas.MessagingCampaign;
}

export interface Outbound_getOutboundMessagingcampaignsDivisionviewsParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** The direction to sort */
    sortOrder?: "ascending" | "descending";
    /** Name */
    name?: string;
    /** Campaign Type */
    type?: "EMAIL" | "SMS" | "WHATSAPP";
    /** id */
    id?: string[];
    /** Sender SMS Phone Number */
    senderSmsPhoneNumber?: string;
    /** Content template ID */
    contentTemplateId?: string;
    /** Campaign Status */
    campaignStatus?: "on" | "stopping" | "off" | "complete" | "invalid" | "forced_off" | "forced_stopping";
  };
}

export interface Outbound_getOutboundMessagingcampaignsDivisionviewParams {
  /** The Messaging Campaign ID */
  messagingCampaignId: string;
}

export interface Outbound_postOutboundMessagingcampaignsProgressParams {
  /** Messaging Campaign IDs */
  body: string[];
}

export interface Outbound_getOutboundMessagingcampaignParams {
  /** The Messaging Campaign ID */
  messagingCampaignId: string;
}

export interface Outbound_putOutboundMessagingcampaignParams {
  /** The Messaging Campaign ID */
  messagingCampaignId: string;
  /** MessagingCampaign */
  body: Schemas.MessagingCampaign;
}

export interface Outbound_deleteOutboundMessagingcampaignParams {
  /** The Messaging Campaign ID */
  messagingCampaignId: string;
}

export interface Outbound_getOutboundMessagingcampaignDiagnosticsParams {
  /** The Messaging Campaign ID */
  messagingCampaignId: string;
}

export interface Outbound_getOutboundMessagingcampaignProgressParams {
  /** The Messaging Campaign ID */
  messagingCampaignId: string;
}

export interface Outbound_deleteOutboundMessagingcampaignProgressParams {
  /** The Messaging Campaign ID */
  messagingCampaignId: string;
}

export interface Outbound_postOutboundMessagingcampaignStartParams {
  /** The Messaging Campaign ID */
  messagingCampaignId: string;
}

export interface Outbound_postOutboundMessagingcampaignStopParams {
  /** The Messaging Campaign ID */
  messagingCampaignId: string;
}

export interface Outbound_getOutboundRulesetsParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Whether to return an empty page when there are no results for that page */
    allowEmptyResult?: boolean;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_postOutboundRulesetsParams {
  /** RuleSet */
  body: Schemas.RuleSet;
}

export interface Outbound_getOutboundRulesetParams {
  /** Rule Set ID */
  ruleSetId: string;
}

export interface Outbound_putOutboundRulesetParams {
  /** Rule Set ID */
  ruleSetId: string;
  /** RuleSet */
  body: Schemas.RuleSet;
}

export interface Outbound_deleteOutboundRulesetParams {
  /** Rule Set ID */
  ruleSetId: string;
}

export interface Outbound_getOutboundSchedulesCampaignParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_putOutboundSchedulesCampaignParams {
  /** Campaign ID */
  campaignId: string;
  /** CampaignSchedule */
  body: Schemas.CampaignSchedule;
}

export interface Outbound_deleteOutboundSchedulesCampaignParams {
  /** Campaign ID */
  campaignId: string;
}

export interface Outbound_getOutboundSchedulesEmailcampaignParams {
  /** Email Campaign ID */
  emailCampaignId: string;
}

export interface Outbound_putOutboundSchedulesEmailcampaignParams {
  /** Email Campaign ID */
  emailCampaignId: string;
  /** EmailCampaignSchedule */
  body: Schemas.EmailCampaignSchedule;
}

export interface Outbound_deleteOutboundSchedulesEmailcampaignParams {
  /** Email Campaign ID */
  emailCampaignId: string;
}

export interface Outbound_getOutboundSchedulesMessagingcampaignParams {
  /** Messaging Campaign ID */
  messagingCampaignId: string;
}

export interface Outbound_putOutboundSchedulesMessagingcampaignParams {
  /** Messaging Campaign ID */
  messagingCampaignId: string;
  /** MessagingCampaignSchedule */
  body: Schemas.MessagingCampaignSchedule;
}

export interface Outbound_deleteOutboundSchedulesMessagingcampaignParams {
  /** Messaging Campaign ID */
  messagingCampaignId: string;
}

export interface Outbound_getOutboundSchedulesSequenceParams {
  /** Sequence ID */
  sequenceId: string;
}

export interface Outbound_putOutboundSchedulesSequenceParams {
  /** Sequence ID */
  sequenceId: string;
  /** SequenceSchedule */
  body: Schemas.SequenceSchedule;
}

export interface Outbound_deleteOutboundSchedulesSequenceParams {
  /** Sequence ID */
  sequenceId: string;
}

export interface Outbound_getOutboundSchedulesWhatsappcampaignParams {
  /** WhatsApp Campaign ID */
  whatsAppCampaignId: string;
}

export interface Outbound_putOutboundSchedulesWhatsappcampaignParams {
  /** WhatsApp Campaign ID */
  whatsAppCampaignId: string;
  /** WhatsAppCampaignSchedule */
  body: Schemas.WhatsAppCampaignSchedule;
}

export interface Outbound_deleteOutboundSchedulesWhatsappcampaignParams {
  /** WhatsApp Campaign ID */
  whatsAppCampaignId: string;
}

export interface Outbound_getOutboundSequencesParams {
  query?: {
    /** Page size. The max that will be returned is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Whether to return an empty page when there are no results for that page */
    allowEmptyResult?: boolean;
    /** Filter type */
    filterType?: "Equals" | "RegEx" | "Contains" | "Prefix" | "LessThan" | "LessThanEqualTo" | "GreaterThan" | "GreaterThanEqualTo" | "BeginsWith" | "EndsWith";
    /** Name */
    name?: string;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Outbound_postOutboundSequencesParams {
  /** Organization */
  body: Schemas.CampaignSequence;
}

export interface Outbound_getOutboundSequenceParams {
  /** Campaign Sequence ID */
  sequenceId: string;
}

export interface Outbound_putOutboundSequenceParams {
  /** Campaign Sequence ID */
  sequenceId: string;
  /** Organization */
  body: Schemas.CampaignSequence;
}

export interface Outbound_deleteOutboundSequenceParams {
  /** Campaign Sequence ID */
  sequenceId: string;
}

export interface Outbound_patchOutboundSettingsParams {
  /** outboundSettings */
  body: Schemas.OutboundSettings;
  query?: {
    /** Use maxCallsPerAgent with decimal precision */
    useMaxCallsPerAgentDecimal?: "true" | "false";
  };
}

export interface Outbound_putOutboundWrapupcodemappingsParams {
  /** wrapUpCodeMapping */
  body: Schemas.WrapUpCodeMapping;
}

/**
 * Outbound API (180 operations).
 * @see https://developer.genesys.cloud/routing/outbound/
 */
export class OutboundApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Query attempt limits list
   *
   * `GET /api/v2/outbound/attemptlimits`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:attemptLimits:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-attemptlimits
   */
  async getOutboundAttemptlimits(params: Outbound_getOutboundAttemptlimitsParams = {}, options?: RequestOptions): Promise<Schemas.AttemptLimitsEntityListing> {
    return this.http.request<Schemas.AttemptLimitsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/attemptlimits",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create attempt limits
   *
   * `POST /api/v2/outbound/attemptlimits`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:attemptLimits:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-attemptlimits
   */
  async postOutboundAttemptlimits(params: Outbound_postOutboundAttemptlimitsParams, options?: RequestOptions): Promise<Schemas.AttemptLimits> {
    return this.http.request<Schemas.AttemptLimits>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/attemptlimits",
      body: params.body,
    });
  }

  /**
   * Get attempt limits
   *
   * `GET /api/v2/outbound/attemptlimits/{attemptLimitsId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:attemptLimits:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-attemptlimits--attemptLimitsId-
   */
  async getOutboundAttemptlimit(params: Outbound_getOutboundAttemptlimitParams, options?: RequestOptions): Promise<Schemas.AttemptLimits> {
    return this.http.request<Schemas.AttemptLimits>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/attemptlimits/{attemptLimitsId}",
      pathParams: { attemptLimitsId: params.attemptLimitsId },
    });
  }

  /**
   * Update attempt limits
   *
   * `PUT /api/v2/outbound/attemptlimits/{attemptLimitsId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:attemptLimits:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-attemptlimits--attemptLimitsId-
   */
  async putOutboundAttemptlimit(params: Outbound_putOutboundAttemptlimitParams, options?: RequestOptions): Promise<Schemas.AttemptLimits> {
    return this.http.request<Schemas.AttemptLimits>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/attemptlimits/{attemptLimitsId}",
      pathParams: { attemptLimitsId: params.attemptLimitsId },
      body: params.body,
    });
  }

  /**
   * Delete attempt limits
   *
   * `DELETE /api/v2/outbound/attemptlimits/{attemptLimitsId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:attemptLimits:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-attemptlimits--attemptLimitsId-
   */
  async deleteOutboundAttemptlimit(params: Outbound_deleteOutboundAttemptlimitParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/attemptlimits/{attemptLimitsId}",
      pathParams: { attemptLimitsId: params.attemptLimitsId },
    });
  }

  /**
   * Query callable time set list
   *
   * `GET /api/v2/outbound/callabletimesets`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:callableTimeSet:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-callabletimesets
   */
  async getOutboundCallabletimesets(params: Outbound_getOutboundCallabletimesetsParams = {}, options?: RequestOptions): Promise<Schemas.CallableTimeSetEntityListing> {
    return this.http.request<Schemas.CallableTimeSetEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/callabletimesets",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create callable time set
   *
   * `POST /api/v2/outbound/callabletimesets`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:callableTimeSet:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-callabletimesets
   */
  async postOutboundCallabletimesets(params: Outbound_postOutboundCallabletimesetsParams, options?: RequestOptions): Promise<Schemas.CallableTimeSet> {
    return this.http.request<Schemas.CallableTimeSet>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/callabletimesets",
      body: params.body,
    });
  }

  /**
   * Get callable time set
   *
   * `GET /api/v2/outbound/callabletimesets/{callableTimeSetId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:callableTimeSet:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-callabletimesets--callableTimeSetId-
   */
  async getOutboundCallabletimeset(params: Outbound_getOutboundCallabletimesetParams, options?: RequestOptions): Promise<Schemas.CallableTimeSet> {
    return this.http.request<Schemas.CallableTimeSet>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/callabletimesets/{callableTimeSetId}",
      pathParams: { callableTimeSetId: params.callableTimeSetId },
    });
  }

  /**
   * Update callable time set
   *
   * `PUT /api/v2/outbound/callabletimesets/{callableTimeSetId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:callableTimeSet:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-callabletimesets--callableTimeSetId-
   */
  async putOutboundCallabletimeset(params: Outbound_putOutboundCallabletimesetParams, options?: RequestOptions): Promise<Schemas.CallableTimeSet> {
    return this.http.request<Schemas.CallableTimeSet>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/callabletimesets/{callableTimeSetId}",
      pathParams: { callableTimeSetId: params.callableTimeSetId },
      body: params.body,
    });
  }

  /**
   * Delete callable time set
   *
   * `DELETE /api/v2/outbound/callabletimesets/{callableTimeSetId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:callableTimeSet:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-callabletimesets--callableTimeSetId-
   */
  async deleteOutboundCallabletimeset(params: Outbound_deleteOutboundCallabletimesetParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/callabletimesets/{callableTimeSetId}",
      pathParams: { callableTimeSetId: params.callableTimeSetId },
    });
  }

  /**
   * Query a list of dialer call analysis response sets.
   *
   * `GET /api/v2/outbound/callanalysisresponsesets`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:responseSet:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-callanalysisresponsesets
   */
  async getOutboundCallanalysisresponsesets(params: Outbound_getOutboundCallanalysisresponsesetsParams = {}, options?: RequestOptions): Promise<Schemas.ResponseSetEntityListing> {
    return this.http.request<Schemas.ResponseSetEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/callanalysisresponsesets",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a dialer call analysis response set.
   *
   * `POST /api/v2/outbound/callanalysisresponsesets`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:responseSet:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-callanalysisresponsesets
   */
  async postOutboundCallanalysisresponsesets(params: Outbound_postOutboundCallanalysisresponsesetsParams, options?: RequestOptions): Promise<Schemas.ResponseSet> {
    return this.http.request<Schemas.ResponseSet>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/callanalysisresponsesets",
      body: params.body,
    });
  }

  /**
   * Get a dialer call analysis response set.
   *
   * `GET /api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:responseSet:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-callanalysisresponsesets--callAnalysisSetId-
   */
  async getOutboundCallanalysisresponseset(params: Outbound_getOutboundCallanalysisresponsesetParams, options?: RequestOptions): Promise<Schemas.ResponseSet> {
    return this.http.request<Schemas.ResponseSet>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}",
      pathParams: { callAnalysisSetId: params.callAnalysisSetId },
    });
  }

  /**
   * Update a dialer call analysis response set.
   *
   * `PUT /api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:responseSet:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-callanalysisresponsesets--callAnalysisSetId-
   */
  async putOutboundCallanalysisresponseset(params: Outbound_putOutboundCallanalysisresponsesetParams, options?: RequestOptions): Promise<Schemas.ResponseSet> {
    return this.http.request<Schemas.ResponseSet>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}",
      pathParams: { callAnalysisSetId: params.callAnalysisSetId },
      body: params.body,
    });
  }

  /**
   * Delete a dialer call analysis response set.
   *
   * `DELETE /api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:responseSet:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-callanalysisresponsesets--callAnalysisSetId-
   */
  async deleteOutboundCallanalysisresponseset(params: Outbound_deleteOutboundCallanalysisresponsesetParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}",
      pathParams: { callAnalysisSetId: params.callAnalysisSetId },
    });
  }

  /**
   * Query Campaign Rule list
   *
   * `GET /api/v2/outbound/campaignrules`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaignRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaignrules
   */
  async getOutboundCampaignrules(params: Outbound_getOutboundCampaignrulesParams = {}, options?: RequestOptions): Promise<Schemas.CampaignRuleEntityListing> {
    return this.http.request<Schemas.CampaignRuleEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaignrules",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create Campaign Rule
   *
   * `POST /api/v2/outbound/campaignrules`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaignRule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaignrules
   */
  async postOutboundCampaignrules(params: Outbound_postOutboundCampaignrulesParams, options?: RequestOptions): Promise<Schemas.CampaignRule> {
    return this.http.request<Schemas.CampaignRule>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/campaignrules",
      body: params.body,
    });
  }

  /**
   * Get Campaign Rule
   *
   * `GET /api/v2/outbound/campaignrules/{campaignRuleId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaignRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaignrules--campaignRuleId-
   */
  async getOutboundCampaignrule(params: Outbound_getOutboundCampaignruleParams, options?: RequestOptions): Promise<Schemas.CampaignRule> {
    return this.http.request<Schemas.CampaignRule>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaignrules/{campaignRuleId}",
      pathParams: { campaignRuleId: params.campaignRuleId },
    });
  }

  /**
   * Update Campaign Rule
   *
   * `PUT /api/v2/outbound/campaignrules/{campaignRuleId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaignRule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-campaignrules--campaignRuleId-
   */
  async putOutboundCampaignrule(params: Outbound_putOutboundCampaignruleParams, options?: RequestOptions): Promise<Schemas.CampaignRule> {
    return this.http.request<Schemas.CampaignRule>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/campaignrules/{campaignRuleId}",
      pathParams: { campaignRuleId: params.campaignRuleId },
      body: params.body,
    });
  }

  /**
   * Delete Campaign Rule
   *
   * `DELETE /api/v2/outbound/campaignrules/{campaignRuleId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaignRule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-campaignrules--campaignRuleId-
   */
  async deleteOutboundCampaignrule(params: Outbound_deleteOutboundCampaignruleParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/campaignrules/{campaignRuleId}",
      pathParams: { campaignRuleId: params.campaignRuleId },
    });
  }

  /**
   * Query a list of dialer campaigns.
   *
   * `GET /api/v2/outbound/campaigns`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns
   */
  async getOutboundCampaigns(params: Outbound_getOutboundCampaignsParams = {}, options?: RequestOptions): Promise<Schemas.CampaignEntityListing> {
    return this.http.request<Schemas.CampaignEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a campaign.
   *
   * `POST /api/v2/outbound/campaigns`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaign:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns
   */
  async postOutboundCampaigns(params: Outbound_postOutboundCampaignsParams, options?: RequestOptions): Promise<Schemas.Campaign> {
    return this.http.request<Schemas.Campaign>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/campaigns",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query across all types of campaigns by division
   *
   * `GET /api/v2/outbound/campaigns/all`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:view, outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns-all
   */
  async getOutboundCampaignsAll(params: Outbound_getOutboundCampaignsAllParams = {}, options?: RequestOptions): Promise<Schemas.CommonCampaignEntityListing> {
    return this.http.request<Schemas.CommonCampaignEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns/all",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi", mediaType: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Query across all types of campaigns
   *
   * `GET /api/v2/outbound/campaigns/all/divisionviews`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:search, outbound:emailCampaign:search, outbound:messagingCampaign:search, outbound:whatsAppCampaign:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns-all-divisionviews
   */
  async getOutboundCampaignsAllDivisionviews(params: Outbound_getOutboundCampaignsAllDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.CommonCampaignDivisionViewEntityListing> {
    return this.http.request<Schemas.CommonCampaignDivisionViewEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns/all/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi", mediaType: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Query a list of basic Campaign information objects
   *
   * This returns a simplified version of a Campaign, consisting of name and division.
   *
   * `GET /api/v2/outbound/campaigns/divisionviews`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ALL): outbound:campaign:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns-divisionviews
   */
  async getOutboundCampaignsDivisionviews(params: Outbound_getOutboundCampaignsDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.CampaignDivisionViewListing> {
    return this.http.request<Schemas.CampaignDivisionViewListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a basic Campaign information object
   *
   * This returns a simplified version of a Campaign, consisting of name and division.
   *
   * `GET /api/v2/outbound/campaigns/divisionviews/{campaignId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ALL): outbound:campaign:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns-divisionviews--campaignId-
   */
  async getOutboundCampaignsDivisionview(params: Outbound_getOutboundCampaignsDivisionviewParams, options?: RequestOptions): Promise<Schemas.CampaignDivisionView> {
    return this.http.request<Schemas.CampaignDivisionView>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns/divisionviews/{campaignId}",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Get performance data for a list of campaigns
   *
   * `POST /api/v2/outbound/campaigns/performance/query`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:view, outbound:performance:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns-performance-query
   */
  async postOutboundCampaignsPerformanceQuery(params: Outbound_postOutboundCampaignsPerformanceQueryParams, options?: RequestOptions): Promise<Schemas.CampaignPerformanceDataListing> {
    return this.http.request<Schemas.CampaignPerformanceDataListing>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/campaigns/performance/query",
      body: params.body,
    });
  }

  /**
   * Get progress for a list of campaigns
   *
   * `POST /api/v2/outbound/campaigns/progress`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns-progress
   */
  async postOutboundCampaignsProgress(params: Outbound_postOutboundCampaignsProgressParams, options?: RequestOptions): Promise<Schemas.CampaignProgress[]> {
    return this.http.request<Schemas.CampaignProgress[]>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/campaigns/progress",
      body: params.body,
    });
  }

  /**
   * Get dialer campaign.
   *
   * `GET /api/v2/outbound/campaigns/{campaignId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId-
   */
  async getOutboundCampaign(params: Outbound_getOutboundCampaignParams, options?: RequestOptions): Promise<Schemas.Campaign> {
    return this.http.request<Schemas.Campaign>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns/{campaignId}",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Update a campaign.
   *
   * `PUT /api/v2/outbound/campaigns/{campaignId}`
   * OAuth Scopes: outbound
   * Permissions (ALL): outbound:campaign:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-campaigns--campaignId-
   */
  async putOutboundCampaign(params: Outbound_putOutboundCampaignParams, options?: RequestOptions): Promise<Schemas.Campaign> {
    return this.http.request<Schemas.Campaign>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/campaigns/{campaignId}",
      pathParams: { campaignId: params.campaignId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Update a campaign.
   *
   * `PATCH /api/v2/outbound/campaigns/{campaignId}`
   * OAuth Scopes: outbound
   * Permissions (ALL): outbound:campaign:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-campaigns--campaignId-
   */
  async patchOutboundCampaign(params: Outbound_patchOutboundCampaignParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/outbound/campaigns/{campaignId}",
      pathParams: { campaignId: params.campaignId },
      body: params.body,
    });
  }

  /**
   * Delete a campaign.
   *
   * `DELETE /api/v2/outbound/campaigns/{campaignId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaign:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-campaigns--campaignId-
   */
  async deleteOutboundCampaign(params: Outbound_deleteOutboundCampaignParams, options?: RequestOptions): Promise<Schemas.Campaign> {
    return this.http.request<Schemas.Campaign>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/campaigns/{campaignId}",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Initiate request for a preview of how agents will be mapped to this campaign's contact list.
   *
   * `POST /api/v2/outbound/campaigns/{campaignId}/agentownedmappingpreview`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ALL): directory:user:view, outbound:campaign:view, outbound:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns--campaignId--agentownedmappingpreview
   */
  async postOutboundCampaignAgentownedmappingpreview(params: Outbound_postOutboundCampaignAgentownedmappingpreviewParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/campaigns/{campaignId}/agentownedmappingpreview",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Get a preview of how agents will be mapped to this campaign's contact list.
   *
   * `GET /api/v2/outbound/campaigns/{campaignId}/agentownedmappingpreview/results`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ALL): outbound:campaign:view, outbound:contact:view, routing:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--agentownedmappingpreview-results
   */
  async getOutboundCampaignAgentownedmappingpreviewResults(params: Outbound_getOutboundCampaignAgentownedmappingpreviewResultsParams, options?: RequestOptions): Promise<Schemas.AgentOwnedMappingPreviewListing | void> {
    return this.http.request<Schemas.AgentOwnedMappingPreviewListing | void>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns/{campaignId}/agentownedmappingpreview/results",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Send notification that an agent's state changed
   *
   * New agent state.
   *
   * `PUT /api/v2/outbound/campaigns/{campaignId}/agents/{userId}`
   * OAuth Scopes: outbound
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-campaigns--campaignId--agents--userId-
   */
  async putOutboundCampaignAgent(params: Outbound_putOutboundCampaignAgentParams, options?: RequestOptions): Promise<string> {
    return this.http.request<string>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/campaigns/{campaignId}/agents/{userId}",
      pathParams: { campaignId: params.campaignId, userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Schedule a Callback for a Dialer Campaign (Deprecated)
   *
   * This endpoint is deprecated and may have unexpected results. Please use "/conversations/{conversationId}/participants/{participantId}/callbacks instead."
   *
   * `POST /api/v2/outbound/campaigns/{campaignId}/callback/schedule`
   * OAuth Scopes: outbound
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns--campaignId--callback-schedule
   */
  async postOutboundCampaignCallbackSchedule(params: Outbound_postOutboundCampaignCallbackScheduleParams, options?: RequestOptions): Promise<Schemas.ContactCallbackRequest> {
    return this.http.request<Schemas.ContactCallbackRequest>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/campaigns/{campaignId}/callback/schedule",
      pathParams: { campaignId: params.campaignId },
      body: params.body,
    });
  }

  /**
   * Get campaign diagnostics
   *
   * `GET /api/v2/outbound/campaigns/{campaignId}/diagnostics`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--diagnostics
   */
  async getOutboundCampaignDiagnostics(params: Outbound_getOutboundCampaignDiagnosticsParams, options?: RequestOptions): Promise<Schemas.CampaignDiagnostics> {
    return this.http.request<Schemas.CampaignDiagnostics>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns/{campaignId}/diagnostics",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Get dialer campaign interactions.
   *
   * `GET /api/v2/outbound/campaigns/{campaignId}/interactions`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--interactions
   */
  async getOutboundCampaignInteractions(params: Outbound_getOutboundCampaignInteractionsParams, options?: RequestOptions): Promise<Schemas.CampaignInteractions> {
    return this.http.request<Schemas.CampaignInteractions>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns/{campaignId}/interactions",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Get line distribution information for campaigns using same Edge Group or Site as given campaign
   *
   * `GET /api/v2/outbound/campaigns/{campaignId}/linedistribution`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:lineDistribution:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--linedistribution
   */
  async getOutboundCampaignLinedistribution(params: Outbound_getOutboundCampaignLinedistributionParams, options?: RequestOptions): Promise<Schemas.CampaignOutboundLinesDistribution> {
    return this.http.request<Schemas.CampaignOutboundLinesDistribution>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns/{campaignId}/linedistribution",
      pathParams: { campaignId: params.campaignId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get campaign progress
   *
   * `GET /api/v2/outbound/campaigns/{campaignId}/progress`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--progress
   */
  async getOutboundCampaignProgress(params: Outbound_getOutboundCampaignProgressParams, options?: RequestOptions): Promise<Schemas.CampaignProgress> {
    return this.http.request<Schemas.CampaignProgress>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns/{campaignId}/progress",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Reset campaign progress and recycle the campaign
   *
   * `DELETE /api/v2/outbound/campaigns/{campaignId}/progress`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaign:edit, outbound:campaign:recycle
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-campaigns--campaignId--progress
   */
  async deleteOutboundCampaignProgress(params: Outbound_deleteOutboundCampaignProgressParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/campaigns/{campaignId}/progress",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Get the remaining and total contact count for each skill combination in a skills campaign
   *
   * `GET /api/v2/outbound/campaigns/{campaignId}/skillcombinations`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--skillcombinations
   */
  async getOutboundCampaignSkillcombinations(params: Outbound_getOutboundCampaignSkillcombinationsParams, options?: RequestOptions): Promise<Schemas.PagedSkillCombinationListing> {
    return this.http.request<Schemas.PagedSkillCombinationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns/{campaignId}/skillcombinations",
      pathParams: { campaignId: params.campaignId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Start the campaign
   *
   * `POST /api/v2/outbound/campaigns/{campaignId}/start`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaign:start
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns--campaignId--start
   */
  async postOutboundCampaignStart(params: Outbound_postOutboundCampaignStartParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/campaigns/{campaignId}/start",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Get statistics about a Dialer Campaign
   *
   * `GET /api/v2/outbound/campaigns/{campaignId}/stats`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--stats
   */
  async getOutboundCampaignStats(params: Outbound_getOutboundCampaignStatsParams, options?: RequestOptions): Promise<Schemas.CampaignStats> {
    return this.http.request<Schemas.CampaignStats>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/campaigns/{campaignId}/stats",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Stop the campaign
   *
   * `POST /api/v2/outbound/campaigns/{campaignId}/stop`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaign:stop
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns--campaignId--stop
   */
  async postOutboundCampaignStop(params: Outbound_postOutboundCampaignStopParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/campaigns/{campaignId}/stop",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Query Contact list filters
   *
   * `GET /api/v2/outbound/contactlistfilters`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contactListFilter:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlistfilters
   */
  async getOutboundContactlistfilters(params: Outbound_getOutboundContactlistfiltersParams = {}, options?: RequestOptions): Promise<Schemas.ContactListFilterEntityListing> {
    return this.http.request<Schemas.ContactListFilterEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlistfilters",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create Contact List Filter
   *
   * `POST /api/v2/outbound/contactlistfilters`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactListFilter:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlistfilters
   */
  async postOutboundContactlistfilters(params: Outbound_postOutboundContactlistfiltersParams, options?: RequestOptions): Promise<Schemas.ContactListFilter> {
    return this.http.request<Schemas.ContactListFilter>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlistfilters",
      body: params.body,
    });
  }

  /**
   * Retrieve multiple contact list filters
   *
   * `POST /api/v2/outbound/contactlistfilters/bulk/retrieve`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contactListFilter:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlistfilters-bulk-retrieve
   */
  async postOutboundContactlistfiltersBulkRetrieve(params: Outbound_postOutboundContactlistfiltersBulkRetrieveParams, options?: RequestOptions): Promise<Schemas.ContactListFilterEntityListing> {
    return this.http.request<Schemas.ContactListFilterEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlistfilters/bulk/retrieve",
      body: params.body,
    });
  }

  /**
   * Get a preview of the output of a contact list filter
   *
   * `POST /api/v2/outbound/contactlistfilters/preview`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlistfilters-preview
   */
  async postOutboundContactlistfiltersPreview(params: Outbound_postOutboundContactlistfiltersPreviewParams, options?: RequestOptions): Promise<Schemas.FilterPreviewResponse> {
    return this.http.request<Schemas.FilterPreviewResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlistfilters/preview",
      body: params.body,
    });
  }

  /**
   * Get Contact list filter
   *
   * `GET /api/v2/outbound/contactlistfilters/{contactListFilterId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contactListFilter:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlistfilters--contactListFilterId-
   */
  async getOutboundContactlistfilter(params: Outbound_getOutboundContactlistfilterParams, options?: RequestOptions): Promise<Schemas.ContactListFilter> {
    return this.http.request<Schemas.ContactListFilter>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlistfilters/{contactListFilterId}",
      pathParams: { contactListFilterId: params.contactListFilterId },
    });
  }

  /**
   * Update Contact List Filter
   *
   * `PUT /api/v2/outbound/contactlistfilters/{contactListFilterId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactListFilter:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-contactlistfilters--contactListFilterId-
   */
  async putOutboundContactlistfilter(params: Outbound_putOutboundContactlistfilterParams, options?: RequestOptions): Promise<Schemas.ContactListFilter> {
    return this.http.request<Schemas.ContactListFilter>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/contactlistfilters/{contactListFilterId}",
      pathParams: { contactListFilterId: params.contactListFilterId },
      body: params.body,
    });
  }

  /**
   * Delete Contact List Filter
   *
   * `DELETE /api/v2/outbound/contactlistfilters/{contactListFilterId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactListFilter:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlistfilters--contactListFilterId-
   */
  async deleteOutboundContactlistfilter(params: Outbound_deleteOutboundContactlistfilterParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/contactlistfilters/{contactListFilterId}",
      pathParams: { contactListFilterId: params.contactListFilterId },
    });
  }

  /**
   * Query a list of contact lists.
   *
   * Any ContactList field can be used as a query parameter to filter results. Multiple values can be specified for a field, and filter type prefixes can be used inline. Example: dateCreated=greaterthan:2025-01-01T00:00:00.000Z&dateCreated=lessthan:2027-01-01T00:00:00.000Z. See https://developer.genesys.cloud/routing/outbound/filter-type for available filter types.
   *
   * `GET /api/v2/outbound/contactlists`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contactList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists
   */
  async getOutboundContactlists(params: Outbound_getOutboundContactlistsParams = {}, options?: RequestOptions): Promise<Schemas.ContactListEntityListing> {
    return this.http.request<Schemas.ContactListEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlists",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", divisionId: "multi", dateExpiration: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a contact List.
   *
   * `POST /api/v2/outbound/contactlists`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactList:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists
   */
  async postOutboundContactlists(params: Outbound_postOutboundContactlistsParams, options?: RequestOptions): Promise<Schemas.ContactList> {
    return this.http.request<Schemas.ContactList>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlists",
      body: params.body,
    });
  }

  /**
   * Delete multiple contact lists.
   *
   * `DELETE /api/v2/outbound/contactlists`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactList:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlists
   */
  async deleteOutboundContactlists(params: Outbound_deleteOutboundContactlistsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/contactlists",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Bulk update contact lists.
   *
   * A maximum of 100 contact lists can be updated per request.
   *
   * `POST /api/v2/outbound/contactlists/bulk/update`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactList:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists-bulk-update
   */
  async postOutboundContactlistsBulkUpdate(params: Outbound_postOutboundContactlistsBulkUpdateParams, options?: RequestOptions): Promise<Schemas.ContactListsBulkEditResponse> {
    return this.http.request<Schemas.ContactListsBulkEditResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlists/bulk/update",
      body: params.body,
    });
  }

  /**
   * Query a list of simplified contact list objects.
   *
   * This return a simplified version of contact lists, consisting of the name, division, column names, phone columns, import status, and size.
   *
   * `GET /api/v2/outbound/contactlists/divisionviews`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ALL): outbound:contactList:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists-divisionviews
   */
  async getOutboundContactlistsDivisionviews(params: Outbound_getOutboundContactlistsDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.ContactListDivisionViewListing> {
    return this.http.request<Schemas.ContactListDivisionViewListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlists/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a basic ContactList information object
   *
   * This returns a simplified version of a ContactList, consisting of the name, division, column names, phone columns, import status, and size.
   *
   * `GET /api/v2/outbound/contactlists/divisionviews/{contactListId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ALL): outbound:contactList:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists-divisionviews--contactListId-
   */
  async getOutboundContactlistsDivisionview(params: Outbound_getOutboundContactlistsDivisionviewParams, options?: RequestOptions): Promise<Schemas.ContactListDivisionView> {
    return this.http.request<Schemas.ContactListDivisionView>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlists/divisionviews/{contactListId}",
      pathParams: { contactListId: params.contactListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Generate presigned upload URL for contact list.
   *
   * `POST /api/v2/outbound/contactlists/uploads`
   * OAuth Scopes: upload
   * Permissions (ANY): outbound:contactList:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists-uploads
   */
  async postOutboundContactlistsUploads(params: Outbound_postOutboundContactlistsUploadsParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlists/uploads",
      body: params.body,
    });
  }

  /**
   * Get a dialer contact list.
   *
   * `GET /api/v2/outbound/contactlists/{contactListId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contactList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId-
   */
  async getOutboundContactlist(params: Outbound_getOutboundContactlistParams, options?: RequestOptions): Promise<Schemas.ContactList> {
    return this.http.request<Schemas.ContactList>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlists/{contactListId}",
      pathParams: { contactListId: params.contactListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a contact list.
   *
   * `PUT /api/v2/outbound/contactlists/{contactListId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactList:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-contactlists--contactListId-
   */
  async putOutboundContactlist(params: Outbound_putOutboundContactlistParams, options?: RequestOptions): Promise<Schemas.ContactList> {
    return this.http.request<Schemas.ContactList>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/contactlists/{contactListId}",
      pathParams: { contactListId: params.contactListId },
      body: params.body,
    });
  }

  /**
   * Delete a contact list.
   *
   * `DELETE /api/v2/outbound/contactlists/{contactListId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactList:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlists--contactListId-
   */
  async deleteOutboundContactlist(params: Outbound_deleteOutboundContactlistParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/contactlists/{contactListId}",
      pathParams: { contactListId: params.contactListId },
    });
  }

  /**
   * Deletes all contacts out of a list. All outstanding recalls or rule-scheduled callbacks for non-preview campaigns configured with the contactlist will be cancelled.
   *
   * `POST /api/v2/outbound/contactlists/{contactListId}/clear`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contact:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--clear
   */
  async postOutboundContactlistClear(params: Outbound_postOutboundContactlistClearParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlists/{contactListId}/clear",
      pathParams: { contactListId: params.contactListId },
    });
  }

  /**
   * Add contacts to a contact list.
   *
   * `POST /api/v2/outbound/contactlists/{contactListId}/contacts`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contact:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts
   */
  async postOutboundContactlistContacts(params: Outbound_postOutboundContactlistContactsParams, options?: RequestOptions): Promise<Schemas.DialerContact[]> {
    return this.http.request<Schemas.DialerContact[]>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlists/{contactListId}/contacts",
      pathParams: { contactListId: params.contactListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Delete contacts from a contact list. Only contacts that are not in use by any campaign will be deleted
   *
   * `DELETE /api/v2/outbound/contactlists/{contactListId}/contacts`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contact:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlists--contactListId--contacts
   */
  async deleteOutboundContactlistContacts(params: Outbound_deleteOutboundContactlistContactsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/contactlists/{contactListId}/contacts",
      pathParams: { contactListId: params.contactListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { contactIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get contacts from a contact list.
   *
   * `POST /api/v2/outbound/contactlists/{contactListId}/contacts/bulk`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-bulk
   */
  async postOutboundContactlistContactsBulk(params: Outbound_postOutboundContactlistContactsBulkParams, options?: RequestOptions): Promise<Schemas.DialerContact[]> {
    return this.http.request<Schemas.DialerContact[]>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlists/{contactListId}/contacts/bulk",
      pathParams: { contactListId: params.contactListId },
      body: params.body,
    });
  }

  /**
   * Get 10 most recent bulk operation jobs associated with contact list.
   *
   * `GET /api/v2/outbound/contactlists/{contactListId}/contacts/bulk/jobs`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contactList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--contacts-bulk-jobs
   */
  async getOutboundContactlistContactsBulkJobs(params: Outbound_getOutboundContactlistContactsBulkJobsParams, options?: RequestOptions): Promise<Schemas.ContactsBulkOperationJobListing> {
    return this.http.request<Schemas.ContactsBulkOperationJobListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlists/{contactListId}/contacts/bulk/jobs",
      pathParams: { contactListId: params.contactListId },
    });
  }

  /**
   * Get bulk operation job.
   *
   * `GET /api/v2/outbound/contactlists/{contactListId}/contacts/bulk/jobs/{jobId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contactList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--contacts-bulk-jobs--jobId-
   */
  async getOutboundContactlistContactsBulkJob(params: Outbound_getOutboundContactlistContactsBulkJobParams, options?: RequestOptions): Promise<Schemas.ContactsBulkOperationJob> {
    return this.http.request<Schemas.ContactsBulkOperationJob>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlists/{contactListId}/contacts/bulk/jobs/{jobId}",
      pathParams: { contactListId: params.contactListId, jobId: params.jobId },
    });
  }

  /**
   * Start an async job to delete contacts using a filter.
   *
   * `POST /api/v2/outbound/contactlists/{contactListId}/contacts/bulk/remove`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contact:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-bulk-remove
   */
  async postOutboundContactlistContactsBulkRemove(params: Outbound_postOutboundContactlistContactsBulkRemoveParams, options?: RequestOptions): Promise<Schemas.ContactsBulkOperationJob> {
    return this.http.request<Schemas.ContactsBulkOperationJob>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlists/{contactListId}/contacts/bulk/remove",
      pathParams: { contactListId: params.contactListId },
      body: params.body,
    });
  }

  /**
   * Start an async job to bulk edit contacts.
   *
   * `POST /api/v2/outbound/contactlists/{contactListId}/contacts/bulk/update`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contact:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-bulk-update
   */
  async postOutboundContactlistContactsBulkUpdate(params: Outbound_postOutboundContactlistContactsBulkUpdateParams, options?: RequestOptions): Promise<Schemas.ContactsBulkOperationJob> {
    return this.http.request<Schemas.ContactsBulkOperationJob>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlists/{contactListId}/contacts/bulk/update",
      pathParams: { contactListId: params.contactListId },
      body: params.body,
    });
  }

  /**
   * Query contacts from a contact list.
   *
   * `POST /api/v2/outbound/contactlists/{contactListId}/contacts/search`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-search
   */
  async postOutboundContactlistContactsSearch(params: Outbound_postOutboundContactlistContactsSearchParams, options?: RequestOptions): Promise<Schemas.ContactListingResponse> {
    return this.http.request<Schemas.ContactListingResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlists/{contactListId}/contacts/search",
      pathParams: { contactListId: params.contactListId },
      body: params.body,
    });
  }

  /**
   * Count contacts from a contact list matching filter criteria.
   *
   * `POST /api/v2/outbound/contactlists/{contactListId}/contacts/search/counts`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-search-counts
   */
  async postOutboundContactlistContactsSearchCounts(params: Outbound_postOutboundContactlistContactsSearchCountsParams, options?: RequestOptions): Promise<Schemas.ContactSearchCountResponse> {
    return this.http.request<Schemas.ContactSearchCountResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlists/{contactListId}/contacts/search/counts",
      pathParams: { contactListId: params.contactListId },
      body: params.body,
    });
  }

  /**
   * Get a contact.
   *
   * `GET /api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contact:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--contacts--contactId-
   */
  async getOutboundContactlistContact(params: Outbound_getOutboundContactlistContactParams, options?: RequestOptions): Promise<Schemas.DialerContact> {
    return this.http.request<Schemas.DialerContact>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}",
      pathParams: { contactListId: params.contactListId, contactId: params.contactId },
    });
  }

  /**
   * Update a contact.
   *
   * `PUT /api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contact:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-contactlists--contactListId--contacts--contactId-
   */
  async putOutboundContactlistContact(params: Outbound_putOutboundContactlistContactParams, options?: RequestOptions): Promise<Schemas.DialerContact> {
    return this.http.request<Schemas.DialerContact>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}",
      pathParams: { contactListId: params.contactListId, contactId: params.contactId },
      body: params.body,
    });
  }

  /**
   * Delete a contact.
   *
   * `DELETE /api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contact:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlists--contactListId--contacts--contactId-
   */
  async deleteOutboundContactlistContact(params: Outbound_deleteOutboundContactlistContactParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}",
      pathParams: { contactListId: params.contactListId, contactId: params.contactId },
    });
  }

  /**
   * Get the URI of a contact list export.
   *
   * `GET /api/v2/outbound/contactlists/{contactListId}/export`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ALL): outbound:contact:view, outbound:contactList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--export
   */
  async getOutboundContactlistExport(params: Outbound_getOutboundContactlistExportParams, options?: RequestOptions): Promise<Schemas.ExportUri> {
    return this.http.request<Schemas.ExportUri>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlists/{contactListId}/export",
      pathParams: { contactListId: params.contactListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Initiate the export of a contact list.
   *
   * Returns 200 if received OK.
   *
   * `POST /api/v2/outbound/contactlists/{contactListId}/export`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ALL): outbound:contact:view, outbound:contactList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--export
   */
  async postOutboundContactlistExport(params: Outbound_postOutboundContactlistExportParams, options?: RequestOptions): Promise<Schemas.DomainEntityRef> {
    return this.http.request<Schemas.DomainEntityRef>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlists/{contactListId}/export",
      pathParams: { contactListId: params.contactListId },
      body: params.body,
    });
  }

  /**
   * Get dialer contactList import status.
   *
   * `GET /api/v2/outbound/contactlists/{contactListId}/importstatus`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contactList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--importstatus
   */
  async getOutboundContactlistImportstatus(params: Outbound_getOutboundContactlistImportstatusParams, options?: RequestOptions): Promise<Schemas.ImportStatus> {
    return this.http.request<Schemas.ImportStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlists/{contactListId}/importstatus",
      pathParams: { contactListId: params.contactListId },
    });
  }

  /**
   * Preview the result of applying Automatic Time Zone Mapping to a contact list
   *
   * `GET /api/v2/outbound/contactlists/{contactListId}/timezonemappingpreview`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contactList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--timezonemappingpreview
   */
  async getOutboundContactlistTimezonemappingpreview(params: Outbound_getOutboundContactlistTimezonemappingpreviewParams, options?: RequestOptions): Promise<Schemas.TimeZoneMappingPreview> {
    return this.http.request<Schemas.TimeZoneMappingPreview>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlists/{contactListId}/timezonemappingpreview",
      pathParams: { contactListId: params.contactListId },
    });
  }

  /**
   * Query a list of contact list templates
   *
   * `GET /api/v2/outbound/contactlisttemplates`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contactListTemplate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlisttemplates
   */
  async getOutboundContactlisttemplates(params: Outbound_getOutboundContactlisttemplatesParams = {}, options?: RequestOptions): Promise<Schemas.ContactListTemplateEntityListing> {
    return this.http.request<Schemas.ContactListTemplateEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlisttemplates",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create Contact List Template
   *
   * `POST /api/v2/outbound/contactlisttemplates`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactListTemplate:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlisttemplates
   */
  async postOutboundContactlisttemplates(params: Outbound_postOutboundContactlisttemplatesParams, options?: RequestOptions): Promise<Schemas.ContactListTemplate> {
    return this.http.request<Schemas.ContactListTemplate>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlisttemplates",
      body: params.body,
    });
  }

  /**
   * Delete multiple contact list templates.
   *
   * `DELETE /api/v2/outbound/contactlisttemplates`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactListTemplate:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlisttemplates
   */
  async deleteOutboundContactlisttemplates(params: Outbound_deleteOutboundContactlisttemplatesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/contactlisttemplates",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Add multiple contact list templates
   *
   * `POST /api/v2/outbound/contactlisttemplates/bulk/add`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactListTemplate:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlisttemplates-bulk-add
   */
  async postOutboundContactlisttemplatesBulkAdd(params: Outbound_postOutboundContactlisttemplatesBulkAddParams, options?: RequestOptions): Promise<Schemas.ContactListTemplateEntityListing> {
    return this.http.request<Schemas.ContactListTemplateEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlisttemplates/bulk/add",
      body: params.body,
    });
  }

  /**
   * Get multiple contact list templates
   *
   * `POST /api/v2/outbound/contactlisttemplates/bulk/retrieve`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contactListTemplate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlisttemplates-bulk-retrieve
   */
  async postOutboundContactlisttemplatesBulkRetrieve(params: Outbound_postOutboundContactlisttemplatesBulkRetrieveParams, options?: RequestOptions): Promise<Schemas.ContactListTemplateEntityListing> {
    return this.http.request<Schemas.ContactListTemplateEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/contactlisttemplates/bulk/retrieve",
      body: params.body,
    });
  }

  /**
   * Get Contact List Template
   *
   * `GET /api/v2/outbound/contactlisttemplates/{contactListTemplateId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:contactListTemplate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlisttemplates--contactListTemplateId-
   */
  async getOutboundContactlisttemplate(params: Outbound_getOutboundContactlisttemplateParams, options?: RequestOptions): Promise<Schemas.ContactListTemplate> {
    return this.http.request<Schemas.ContactListTemplate>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/contactlisttemplates/{contactListTemplateId}",
      pathParams: { contactListTemplateId: params.contactListTemplateId },
    });
  }

  /**
   * Update a contact list template.
   *
   * `PUT /api/v2/outbound/contactlisttemplates/{contactListTemplateId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactListTemplate:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-contactlisttemplates--contactListTemplateId-
   */
  async putOutboundContactlisttemplate(params: Outbound_putOutboundContactlisttemplateParams, options?: RequestOptions): Promise<Schemas.ContactListTemplate> {
    return this.http.request<Schemas.ContactListTemplate>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/contactlisttemplates/{contactListTemplateId}",
      pathParams: { contactListTemplateId: params.contactListTemplateId },
      body: params.body,
    });
  }

  /**
   * Delete Contact List Template
   *
   * `DELETE /api/v2/outbound/contactlisttemplates/{contactListTemplateId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:contactListTemplate:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlisttemplates--contactListTemplateId-
   */
  async deleteOutboundContactlisttemplate(params: Outbound_deleteOutboundContactlisttemplateParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/contactlisttemplates/{contactListTemplateId}",
      pathParams: { contactListTemplateId: params.contactListTemplateId },
    });
  }

  /**
   * Add phone numbers to a Dialer DNC list.
   *
   * `POST /api/v2/outbound/conversations/{conversationId}/dnc`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dnc:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-conversations--conversationId--dnc
   */
  async postOutboundConversationDnc(params: Outbound_postOutboundConversationDncParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/conversations/{conversationId}/dnc",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Get current state for multiple campaigns
   *
   * `POST /api/v2/outbound/diagnostics/campaigns/currentstate/bulk`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaignDiagnosticCurrentState:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-diagnostics-campaigns-currentstate-bulk
   */
  async postOutboundDiagnosticsCampaignsCurrentstateBulk(params: Outbound_postOutboundDiagnosticsCampaignsCurrentstateBulkParams, options?: RequestOptions): Promise<Schemas.CampaignDiagnosticCurrentStateEntityListing> {
    return this.http.request<Schemas.CampaignDiagnosticCurrentStateEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/diagnostics/campaigns/currentstate/bulk",
      body: params.body,
    });
  }

  /**
   * Get current state for a campaign
   *
   * `GET /api/v2/outbound/diagnostics/campaigns/{campaignId}/currentstate`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaignDiagnosticCurrentState:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-diagnostics-campaigns--campaignId--currentstate
   */
  async getOutboundDiagnosticsCampaignCurrentstate(params: Outbound_getOutboundDiagnosticsCampaignCurrentstateParams, options?: RequestOptions): Promise<Schemas.CampaignDiagnosticCurrentState> {
    return this.http.request<Schemas.CampaignDiagnosticCurrentState>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/diagnostics/campaigns/{campaignId}/currentstate",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Get diagnostic summary for a single campaign
   *
   * `GET /api/v2/outbound/diagnostics/campaigns/{campaignId}/summary`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaignDiagnostic:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-diagnostics-campaigns--campaignId--summary
   */
  async getOutboundDiagnosticsCampaignSummary(params: Outbound_getOutboundDiagnosticsCampaignSummaryParams, options?: RequestOptions): Promise<Schemas.CampaignDiagnosticSummary> {
    return this.http.request<Schemas.CampaignDiagnosticSummary>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/diagnostics/campaigns/{campaignId}/summary",
      pathParams: { campaignId: params.campaignId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query a list of Outbound Digital Rule Sets
   *
   * `GET /api/v2/outbound/digitalrulesets`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:digitalRuleSet:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-digitalrulesets
   */
  async getOutboundDigitalrulesets(params: Outbound_getOutboundDigitalrulesetsParams = {}, options?: RequestOptions): Promise<Schemas.DigitalRuleSetEntityListing> {
    return this.http.request<Schemas.DigitalRuleSetEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/digitalrulesets",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create an Outbound Digital Rule Set
   *
   * `POST /api/v2/outbound/digitalrulesets`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:digitalRuleSet:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-digitalrulesets
   */
  async postOutboundDigitalrulesets(params: Outbound_postOutboundDigitalrulesetsParams, options?: RequestOptions): Promise<Schemas.DigitalRuleSet> {
    return this.http.request<Schemas.DigitalRuleSet>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/digitalrulesets",
      body: params.body,
    });
  }

  /**
   * Get an Outbound Digital Rule Set
   *
   * `GET /api/v2/outbound/digitalrulesets/{digitalRuleSetId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:digitalRuleSet:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-digitalrulesets--digitalRuleSetId-
   */
  async getOutboundDigitalruleset(params: Outbound_getOutboundDigitalrulesetParams, options?: RequestOptions): Promise<Schemas.DigitalRuleSet> {
    return this.http.request<Schemas.DigitalRuleSet>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/digitalrulesets/{digitalRuleSetId}",
      pathParams: { digitalRuleSetId: params.digitalRuleSetId },
    });
  }

  /**
   * Update an Outbound Digital Rule Set
   *
   * `PUT /api/v2/outbound/digitalrulesets/{digitalRuleSetId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:digitalRuleSet:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-digitalrulesets--digitalRuleSetId-
   */
  async putOutboundDigitalruleset(params: Outbound_putOutboundDigitalrulesetParams, options?: RequestOptions): Promise<Schemas.DigitalRuleSet> {
    return this.http.request<Schemas.DigitalRuleSet>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/digitalrulesets/{digitalRuleSetId}",
      pathParams: { digitalRuleSetId: params.digitalRuleSetId },
      body: params.body,
    });
  }

  /**
   * Delete an Outbound Digital Rule Set
   *
   * `DELETE /api/v2/outbound/digitalrulesets/{digitalRuleSetId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:digitalRuleSet:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-digitalrulesets--digitalRuleSetId-
   */
  async deleteOutboundDigitalruleset(params: Outbound_deleteOutboundDigitalrulesetParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/digitalrulesets/{digitalRuleSetId}",
      pathParams: { digitalRuleSetId: params.digitalRuleSetId },
    });
  }

  /**
   * Query dialer DNC lists
   *
   * `GET /api/v2/outbound/dnclists`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:dncList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists
   */
  async getOutboundDnclists(params: Outbound_getOutboundDnclistsParams = {}, options?: RequestOptions): Promise<Schemas.DncListEntityListing> {
    return this.http.request<Schemas.DncListEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/dnclists",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create dialer DNC list
   *
   * `POST /api/v2/outbound/dnclists`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dncList:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists
   */
  async postOutboundDnclists(params: Outbound_postOutboundDnclistsParams, options?: RequestOptions): Promise<Schemas.DncList> {
    return this.http.request<Schemas.DncList>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/dnclists",
      body: params.body,
    });
  }

  /**
   * Query a list of simplified dnc list objects.
   *
   * This return a simplified version of dnc lists, consisting of the name, division, import status, and size.
   *
   * `GET /api/v2/outbound/dnclists/divisionviews`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ALL): outbound:dncList:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists-divisionviews
   */
  async getOutboundDnclistsDivisionviews(params: Outbound_getOutboundDnclistsDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.DncListDivisionViewListing> {
    return this.http.request<Schemas.DncListDivisionViewListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/dnclists/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a basic DncList information object
   *
   * This returns a simplified version of a DncList, consisting of the name, division, import status, and size.
   *
   * `GET /api/v2/outbound/dnclists/divisionviews/{dncListId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ALL): outbound:dncList:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists-divisionviews--dncListId-
   */
  async getOutboundDnclistsDivisionview(params: Outbound_getOutboundDnclistsDivisionviewParams, options?: RequestOptions): Promise<Schemas.DncListDivisionView> {
    return this.http.request<Schemas.DncListDivisionView>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/dnclists/divisionviews/{dncListId}",
      pathParams: { dncListId: params.dncListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Generate presigned upload URL for dnc list.
   *
   * `POST /api/v2/outbound/dnclists/uploads`
   * OAuth Scopes: upload
   * Permissions (ANY): outbound:dncList:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists-uploads
   */
  async postOutboundDnclistsUploads(params: Outbound_postOutboundDnclistsUploadsParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/dnclists/uploads",
      body: params.body,
    });
  }

  /**
   * Get dialer DNC list
   *
   * `GET /api/v2/outbound/dnclists/{dncListId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:dncList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists--dncListId-
   */
  async getOutboundDnclist(params: Outbound_getOutboundDnclistParams, options?: RequestOptions): Promise<Schemas.DncList> {
    return this.http.request<Schemas.DncList>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/dnclists/{dncListId}",
      pathParams: { dncListId: params.dncListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update dialer DNC list
   *
   * `PUT /api/v2/outbound/dnclists/{dncListId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dncList:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-dnclists--dncListId-
   */
  async putOutboundDnclist(params: Outbound_putOutboundDnclistParams, options?: RequestOptions): Promise<Schemas.DncList> {
    return this.http.request<Schemas.DncList>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/dnclists/{dncListId}",
      pathParams: { dncListId: params.dncListId },
      body: params.body,
    });
  }

  /**
   * Delete dialer DNC list
   *
   * `DELETE /api/v2/outbound/dnclists/{dncListId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dncList:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId-
   */
  async deleteOutboundDnclist(params: Outbound_deleteOutboundDnclistParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/dnclists/{dncListId}",
      pathParams: { dncListId: params.dncListId },
    });
  }

  /**
   * Add entries to or delete entries from a DNC list.
   *
   * Only Internal DNC lists may be deleted from
   *
   * `PATCH /api/v2/outbound/dnclists/{dncListId}/customexclusioncolumns`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dnc:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-dnclists--dncListId--customexclusioncolumns
   */
  async patchOutboundDnclistCustomexclusioncolumns(params: Outbound_patchOutboundDnclistCustomexclusioncolumnsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/outbound/dnclists/{dncListId}/customexclusioncolumns",
      pathParams: { dncListId: params.dncListId },
      body: params.body,
    });
  }

  /**
   * Deletes all or expired custom exclusion column entries from a DNC list.
   *
   * This operation is only for Internal DNC lists of custom exclusion column entries
   *
   * `DELETE /api/v2/outbound/dnclists/{dncListId}/customexclusioncolumns`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dnc:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId--customexclusioncolumns
   */
  async deleteOutboundDnclistCustomexclusioncolumns(params: Outbound_deleteOutboundDnclistCustomexclusioncolumnsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/dnclists/{dncListId}/customexclusioncolumns",
      pathParams: { dncListId: params.dncListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add email addresses to a DNC list.
   *
   * Only Internal DNC lists may be appended to
   *
   * `POST /api/v2/outbound/dnclists/{dncListId}/emailaddresses`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dnc:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists--dncListId--emailaddresses
   */
  async postOutboundDnclistEmailaddresses(params: Outbound_postOutboundDnclistEmailaddressesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/dnclists/{dncListId}/emailaddresses",
      pathParams: { dncListId: params.dncListId },
      body: params.body,
    });
  }

  /**
   * Add emails to or Delete emails from a DNC list.
   *
   * Only Internal DNC lists may be added to or deleted from
   *
   * `PATCH /api/v2/outbound/dnclists/{dncListId}/emailaddresses`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dnc:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-dnclists--dncListId--emailaddresses
   */
  async patchOutboundDnclistEmailaddresses(params: Outbound_patchOutboundDnclistEmailaddressesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/outbound/dnclists/{dncListId}/emailaddresses",
      pathParams: { dncListId: params.dncListId },
      body: params.body,
    });
  }

  /**
   * Deletes all or expired email addresses from a DNC list.
   *
   * This operation is Only for Internal DNC lists of email addresses
   *
   * `DELETE /api/v2/outbound/dnclists/{dncListId}/emailaddresses`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dnc:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId--emailaddresses
   */
  async deleteOutboundDnclistEmailaddresses(params: Outbound_deleteOutboundDnclistEmailaddressesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/dnclists/{dncListId}/emailaddresses",
      pathParams: { dncListId: params.dncListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the URI of a DNC list export.
   *
   * `GET /api/v2/outbound/dnclists/{dncListId}/export`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ALL): outbound:dnc:view, outbound:dncList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists--dncListId--export
   */
  async getOutboundDnclistExport(params: Outbound_getOutboundDnclistExportParams, options?: RequestOptions): Promise<Schemas.ExportUri> {
    return this.http.request<Schemas.ExportUri>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/dnclists/{dncListId}/export",
      pathParams: { dncListId: params.dncListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Initiate the export of a dnc list.
   *
   * Returns 200 if received OK.
   *
   * `POST /api/v2/outbound/dnclists/{dncListId}/export`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ALL): outbound:dnc:view, outbound:dncList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists--dncListId--export
   */
  async postOutboundDnclistExport(params: Outbound_postOutboundDnclistExportParams, options?: RequestOptions): Promise<Schemas.DomainEntityRef> {
    return this.http.request<Schemas.DomainEntityRef>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/dnclists/{dncListId}/export",
      pathParams: { dncListId: params.dncListId },
    });
  }

  /**
   * Get dialer dncList import status.
   *
   * `GET /api/v2/outbound/dnclists/{dncListId}/importstatus`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:dncList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists--dncListId--importstatus
   */
  async getOutboundDnclistImportstatus(params: Outbound_getOutboundDnclistImportstatusParams, options?: RequestOptions): Promise<Schemas.ImportStatus> {
    return this.http.request<Schemas.ImportStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/dnclists/{dncListId}/importstatus",
      pathParams: { dncListId: params.dncListId },
    });
  }

  /**
   * Add phone numbers to a DNC list.
   *
   * Only Internal DNC lists may be appended to
   *
   * `POST /api/v2/outbound/dnclists/{dncListId}/phonenumbers`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dnc:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists--dncListId--phonenumbers
   */
  async postOutboundDnclistPhonenumbers(params: Outbound_postOutboundDnclistPhonenumbersParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/dnclists/{dncListId}/phonenumbers",
      pathParams: { dncListId: params.dncListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Add numbers to or delete numbers from a DNC list.
   *
   * Only Internal DNC lists may be added to deleted from
   *
   * `PATCH /api/v2/outbound/dnclists/{dncListId}/phonenumbers`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dnc:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-dnclists--dncListId--phonenumbers
   */
  async patchOutboundDnclistPhonenumbers(params: Outbound_patchOutboundDnclistPhonenumbersParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/outbound/dnclists/{dncListId}/phonenumbers",
      pathParams: { dncListId: params.dncListId },
      body: params.body,
    });
  }

  /**
   * Deletes all or expired phone numbers from a DNC list.
   *
   * This operation is Only for Internal DNC lists of phone numbers
   *
   * `DELETE /api/v2/outbound/dnclists/{dncListId}/phonenumbers`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dnc:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId--phonenumbers
   */
  async deleteOutboundDnclistPhonenumbers(params: Outbound_deleteOutboundDnclistPhonenumbersParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/dnclists/{dncListId}/phonenumbers",
      pathParams: { dncListId: params.dncListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add entries to or delete entries from a DNC list.
   *
   * Only Internal DNC lists may be deleted from
   *
   * `PATCH /api/v2/outbound/dnclists/{dncListId}/whatsappnumbers`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dnc:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-dnclists--dncListId--whatsappnumbers
   */
  async patchOutboundDnclistWhatsappnumbers(params: Outbound_patchOutboundDnclistWhatsappnumbersParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/outbound/dnclists/{dncListId}/whatsappnumbers",
      pathParams: { dncListId: params.dncListId },
      body: params.body,
    });
  }

  /**
   * Deletes all or expired whatsApp numbers from a DNC list.
   *
   * This operation is only for Internal DNC lists of whatsApp numbers
   *
   * `DELETE /api/v2/outbound/dnclists/{dncListId}/whatsappnumbers`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:dnc:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId--whatsappnumbers
   */
  async deleteOutboundDnclistWhatsappnumbers(params: Outbound_deleteOutboundDnclistWhatsappnumbersParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/dnclists/{dncListId}/whatsappnumbers",
      pathParams: { dncListId: params.dncListId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query Event Logs
   *
   * `GET /api/v2/outbound/events`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:eventLog:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-events
   */
  async getOutboundEvents(params: Outbound_getOutboundEventsParams = {}, options?: RequestOptions): Promise<Schemas.DialerEventEntityListing> {
    return this.http.request<Schemas.DialerEventEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/events",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get Dialer Event
   *
   * `GET /api/v2/outbound/events/{eventId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:eventLog:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-events--eventId-
   */
  async getOutboundEvent(params: Outbound_getOutboundEventParams, options?: RequestOptions): Promise<Schemas.EventLog> {
    return this.http.request<Schemas.EventLog>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/events/{eventId}",
      pathParams: { eventId: params.eventId },
    });
  }

  /**
   * Query File Specification Templates
   *
   * `GET /api/v2/outbound/filespecificationtemplates`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:fileSpecificationTemplate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-filespecificationtemplates
   */
  async getOutboundFilespecificationtemplates(params: Outbound_getOutboundFilespecificationtemplatesParams = {}, options?: RequestOptions): Promise<Schemas.FileSpecificationTemplateEntityListing> {
    return this.http.request<Schemas.FileSpecificationTemplateEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/filespecificationtemplates",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create File Specification Template
   *
   * `POST /api/v2/outbound/filespecificationtemplates`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:fileSpecificationTemplate:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-filespecificationtemplates
   */
  async postOutboundFilespecificationtemplates(params: Outbound_postOutboundFilespecificationtemplatesParams, options?: RequestOptions): Promise<Schemas.FileSpecificationTemplate> {
    return this.http.request<Schemas.FileSpecificationTemplate>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/filespecificationtemplates",
      body: params.body,
    });
  }

  /**
   * Delete multiple file specification templates.
   *
   * `DELETE /api/v2/outbound/filespecificationtemplates/bulk`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:fileSpecificationTemplate:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-filespecificationtemplates-bulk
   */
  async deleteOutboundFilespecificationtemplatesBulk(params: Outbound_deleteOutboundFilespecificationtemplatesBulkParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/filespecificationtemplates/bulk",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get File Specification Template
   *
   * `GET /api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:fileSpecificationTemplate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-filespecificationtemplates--fileSpecificationTemplateId-
   */
  async getOutboundFilespecificationtemplate(params: Outbound_getOutboundFilespecificationtemplateParams, options?: RequestOptions): Promise<Schemas.FileSpecificationTemplate> {
    return this.http.request<Schemas.FileSpecificationTemplate>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}",
      pathParams: { fileSpecificationTemplateId: params.fileSpecificationTemplateId },
    });
  }

  /**
   * Update File Specification Template
   *
   * `PUT /api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:fileSpecificationTemplate:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-filespecificationtemplates--fileSpecificationTemplateId-
   */
  async putOutboundFilespecificationtemplate(params: Outbound_putOutboundFilespecificationtemplateParams, options?: RequestOptions): Promise<Schemas.FileSpecificationTemplate> {
    return this.http.request<Schemas.FileSpecificationTemplate>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}",
      pathParams: { fileSpecificationTemplateId: params.fileSpecificationTemplateId },
      body: params.body,
    });
  }

  /**
   * Delete File Specification Template
   *
   * `DELETE /api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:fileSpecificationTemplate:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-filespecificationtemplates--fileSpecificationTemplateId-
   */
  async deleteOutboundFilespecificationtemplate(params: Outbound_deleteOutboundFilespecificationtemplateParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}",
      pathParams: { fileSpecificationTemplateId: params.fileSpecificationTemplateId },
    });
  }

  /**
   * Query Import Templates
   *
   * `GET /api/v2/outbound/importtemplates`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:importTemplate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-importtemplates
   */
  async getOutboundImporttemplates(params: Outbound_getOutboundImporttemplatesParams = {}, options?: RequestOptions): Promise<Schemas.ImportTemplateEntityListing> {
    return this.http.request<Schemas.ImportTemplateEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/importtemplates",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create Import Template
   *
   * `POST /api/v2/outbound/importtemplates`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:importTemplate:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-importtemplates
   */
  async postOutboundImporttemplates(params: Outbound_postOutboundImporttemplatesParams, options?: RequestOptions): Promise<Schemas.ImportTemplate> {
    return this.http.request<Schemas.ImportTemplate>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/importtemplates",
      body: params.body,
    });
  }

  /**
   * Delete multiple import templates.
   *
   * `DELETE /api/v2/outbound/importtemplates`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:importTemplate:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-importtemplates
   */
  async deleteOutboundImporttemplates(params: Outbound_deleteOutboundImporttemplatesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/importtemplates",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Add multiple import templates
   *
   * `POST /api/v2/outbound/importtemplates/bulk/add`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:importTemplate:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-importtemplates-bulk-add
   */
  async postOutboundImporttemplatesBulkAdd(params: Outbound_postOutboundImporttemplatesBulkAddParams, options?: RequestOptions): Promise<Schemas.ImportTemplateEntityListing> {
    return this.http.request<Schemas.ImportTemplateEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/importtemplates/bulk/add",
      body: params.body,
    });
  }

  /**
   * Get Import Template
   *
   * `GET /api/v2/outbound/importtemplates/{importTemplateId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:importTemplate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-importtemplates--importTemplateId-
   */
  async getOutboundImporttemplate(params: Outbound_getOutboundImporttemplateParams, options?: RequestOptions): Promise<Schemas.ImportTemplate> {
    return this.http.request<Schemas.ImportTemplate>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/importtemplates/{importTemplateId}",
      pathParams: { importTemplateId: params.importTemplateId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update Import Template
   *
   * `PUT /api/v2/outbound/importtemplates/{importTemplateId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:importTemplate:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-importtemplates--importTemplateId-
   */
  async putOutboundImporttemplate(params: Outbound_putOutboundImporttemplateParams, options?: RequestOptions): Promise<Schemas.ImportTemplate> {
    return this.http.request<Schemas.ImportTemplate>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/importtemplates/{importTemplateId}",
      pathParams: { importTemplateId: params.importTemplateId },
      body: params.body,
    });
  }

  /**
   * Delete Import Template
   *
   * `DELETE /api/v2/outbound/importtemplates/{importTemplateId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:importTemplate:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-importtemplates--importTemplateId-
   */
  async deleteOutboundImporttemplate(params: Outbound_deleteOutboundImporttemplateParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/importtemplates/{importTemplateId}",
      pathParams: { importTemplateId: params.importTemplateId },
    });
  }

  /**
   * Get the import status for an import template.
   *
   * `GET /api/v2/outbound/importtemplates/{importTemplateId}/importstatus`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:importTemplate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-importtemplates--importTemplateId--importstatus
   */
  async getOutboundImporttemplateImportstatus(params: Outbound_getOutboundImporttemplateImportstatusParams, options?: RequestOptions): Promise<Schemas.ImportStatus> {
    return this.http.request<Schemas.ImportStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/importtemplates/{importTemplateId}/importstatus",
      pathParams: { importTemplateId: params.importTemplateId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query a list of Messaging Campaigns
   *
   * `GET /api/v2/outbound/messagingcampaigns`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns
   */
  async getOutboundMessagingcampaigns(params: Outbound_getOutboundMessagingcampaignsParams = {}, options?: RequestOptions): Promise<Schemas.MessagingCampaignEntityListing> {
    return this.http.request<Schemas.MessagingCampaignEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/messagingcampaigns",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi", id: "multi", ruleSetIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a Messaging Campaign
   *
   * `POST /api/v2/outbound/messagingcampaigns`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:emailCampaign:add, outbound:messagingCampaign:add, outbound:whatsAppCampaign:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-messagingcampaigns
   */
  async postOutboundMessagingcampaigns(params: Outbound_postOutboundMessagingcampaignsParams, options?: RequestOptions): Promise<Schemas.MessagingCampaign> {
    return this.http.request<Schemas.MessagingCampaign>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/messagingcampaigns",
      body: params.body,
    });
  }

  /**
   * Query a list of basic Messaging Campaign information objects
   *
   * This returns a listing of simplified Messaging Campaigns, each consisting of id, name, and division.
   *
   * `GET /api/v2/outbound/messagingcampaigns/divisionviews`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:emailCampaign:search, outbound:messagingCampaign:search, outbound:whatsAppCampaign:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns-divisionviews
   */
  async getOutboundMessagingcampaignsDivisionviews(params: Outbound_getOutboundMessagingcampaignsDivisionviewsParams = {}, options?: RequestOptions): Promise<Schemas.MessagingCampaignDivisionViewEntityListing> {
    return this.http.request<Schemas.MessagingCampaignDivisionViewEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/messagingcampaigns/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a basic Messaging Campaign information object
   *
   * This returns a simplified version of a Messaging Campaign, consisting of id, name, and division.
   *
   * `GET /api/v2/outbound/messagingcampaigns/divisionviews/{messagingCampaignId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:emailCampaign:search, outbound:messagingCampaign:search, outbound:whatsAppCampaign:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns-divisionviews--messagingCampaignId-
   */
  async getOutboundMessagingcampaignsDivisionview(params: Outbound_getOutboundMessagingcampaignsDivisionviewParams, options?: RequestOptions): Promise<Schemas.MessagingCampaignDivisionView> {
    return this.http.request<Schemas.MessagingCampaignDivisionView>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/messagingcampaigns/divisionviews/{messagingCampaignId}",
      pathParams: { messagingCampaignId: params.messagingCampaignId },
    });
  }

  /**
   * Get progress for a list of messaging campaigns
   *
   * `POST /api/v2/outbound/messagingcampaigns/progress`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-messagingcampaigns-progress
   */
  async postOutboundMessagingcampaignsProgress(params: Outbound_postOutboundMessagingcampaignsProgressParams, options?: RequestOptions): Promise<Schemas.CampaignProgress[]> {
    return this.http.request<Schemas.CampaignProgress[]>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/messagingcampaigns/progress",
      body: params.body,
    });
  }

  /**
   * Get an Outbound Messaging Campaign
   *
   * `GET /api/v2/outbound/messagingcampaigns/{messagingCampaignId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns--messagingCampaignId-
   */
  async getOutboundMessagingcampaign(params: Outbound_getOutboundMessagingcampaignParams, options?: RequestOptions): Promise<Schemas.MessagingCampaign> {
    return this.http.request<Schemas.MessagingCampaign>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/messagingcampaigns/{messagingCampaignId}",
      pathParams: { messagingCampaignId: params.messagingCampaignId },
    });
  }

  /**
   * Update an Outbound Messaging Campaign
   *
   * `PUT /api/v2/outbound/messagingcampaigns/{messagingCampaignId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:emailCampaign:edit, outbound:messagingCampaign:edit, outbound:whatsAppCampaign:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-messagingcampaigns--messagingCampaignId-
   */
  async putOutboundMessagingcampaign(params: Outbound_putOutboundMessagingcampaignParams, options?: RequestOptions): Promise<Schemas.MessagingCampaign> {
    return this.http.request<Schemas.MessagingCampaign>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/messagingcampaigns/{messagingCampaignId}",
      pathParams: { messagingCampaignId: params.messagingCampaignId },
      body: params.body,
    });
  }

  /**
   * Delete an Outbound Messaging Campaign
   *
   * `DELETE /api/v2/outbound/messagingcampaigns/{messagingCampaignId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:emailCampaign:delete, outbound:messagingCampaign:delete, outbound:whatsAppCampaign:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-messagingcampaigns--messagingCampaignId-
   */
  async deleteOutboundMessagingcampaign(params: Outbound_deleteOutboundMessagingcampaignParams, options?: RequestOptions): Promise<Schemas.MessagingCampaign | void> {
    return this.http.request<Schemas.MessagingCampaign | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/messagingcampaigns/{messagingCampaignId}",
      pathParams: { messagingCampaignId: params.messagingCampaignId },
    });
  }

  /**
   * Get messaging campaign diagnostics
   *
   * `GET /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/diagnostics`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns--messagingCampaignId--diagnostics
   */
  async getOutboundMessagingcampaignDiagnostics(params: Outbound_getOutboundMessagingcampaignDiagnosticsParams, options?: RequestOptions): Promise<Schemas.MessagingCampaignDiagnostics> {
    return this.http.request<Schemas.MessagingCampaignDiagnostics>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/diagnostics",
      pathParams: { messagingCampaignId: params.messagingCampaignId },
    });
  }

  /**
   * Get messaging campaign's progress
   *
   * `GET /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/progress`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns--messagingCampaignId--progress
   */
  async getOutboundMessagingcampaignProgress(params: Outbound_getOutboundMessagingcampaignProgressParams, options?: RequestOptions): Promise<Schemas.CampaignProgress> {
    return this.http.request<Schemas.CampaignProgress>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/progress",
      pathParams: { messagingCampaignId: params.messagingCampaignId },
    });
  }

  /**
   * Reset messaging campaign progress and recycle the messaging campaign
   *
   * Documented permissions are applicable based on campaign type.
   *
   * `DELETE /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/progress`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:emailCampaign:edit, outbound:emailCampaign:recycle, outbound:messagingCampaign:edit, outbound:messagingCampaign:recycle, outbound:whatsAppCampaign:edit, outbound:whatsAppCampaign:recycle
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-messagingcampaigns--messagingCampaignId--progress
   */
  async deleteOutboundMessagingcampaignProgress(params: Outbound_deleteOutboundMessagingcampaignProgressParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/progress",
      pathParams: { messagingCampaignId: params.messagingCampaignId },
    });
  }

  /**
   * Start the campaign
   *
   * Documented permissions are applicable based on campaign type.
   *
   * `POST /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/start`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:emailCampaign:start, outbound:messagingCampaign:start, outbound:whatsAppCampaign:start
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-messagingcampaigns--messagingCampaignId--start
   */
  async postOutboundMessagingcampaignStart(params: Outbound_postOutboundMessagingcampaignStartParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/start",
      pathParams: { messagingCampaignId: params.messagingCampaignId },
    });
  }

  /**
   * Stop the campaign
   *
   * Documented permissions are applicable based on campaign type.
   *
   * `POST /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/stop`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:emailCampaign:stop, outbound:messagingCampaign:stop, outbound:whatsAppCampaign:stop
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-messagingcampaigns--messagingCampaignId--stop
   */
  async postOutboundMessagingcampaignStop(params: Outbound_postOutboundMessagingcampaignStopParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/stop",
      pathParams: { messagingCampaignId: params.messagingCampaignId },
    });
  }

  /**
   * Query a list of Rule Sets.
   *
   * `GET /api/v2/outbound/rulesets`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:ruleSet:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-rulesets
   */
  async getOutboundRulesets(params: Outbound_getOutboundRulesetsParams = {}, options?: RequestOptions): Promise<Schemas.RuleSetEntityListing> {
    return this.http.request<Schemas.RuleSetEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/rulesets",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Rule Set.
   *
   * `POST /api/v2/outbound/rulesets`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:ruleSet:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-rulesets
   */
  async postOutboundRulesets(params: Outbound_postOutboundRulesetsParams, options?: RequestOptions): Promise<Schemas.RuleSet> {
    return this.http.request<Schemas.RuleSet>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/rulesets",
      body: params.body,
    });
  }

  /**
   * Get a Rule Set by ID.
   *
   * `GET /api/v2/outbound/rulesets/{ruleSetId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:ruleSet:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-rulesets--ruleSetId-
   */
  async getOutboundRuleset(params: Outbound_getOutboundRulesetParams, options?: RequestOptions): Promise<Schemas.RuleSet> {
    return this.http.request<Schemas.RuleSet>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/rulesets/{ruleSetId}",
      pathParams: { ruleSetId: params.ruleSetId },
    });
  }

  /**
   * Update a Rule Set.
   *
   * `PUT /api/v2/outbound/rulesets/{ruleSetId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:ruleSet:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-rulesets--ruleSetId-
   */
  async putOutboundRuleset(params: Outbound_putOutboundRulesetParams, options?: RequestOptions): Promise<Schemas.RuleSet> {
    return this.http.request<Schemas.RuleSet>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/rulesets/{ruleSetId}",
      pathParams: { ruleSetId: params.ruleSetId },
      body: params.body,
    });
  }

  /**
   * Delete a Rule Set.
   *
   * `DELETE /api/v2/outbound/rulesets/{ruleSetId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:ruleSet:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-rulesets--ruleSetId-
   */
  async deleteOutboundRuleset(params: Outbound_deleteOutboundRulesetParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/rulesets/{ruleSetId}",
      pathParams: { ruleSetId: params.ruleSetId },
    });
  }

  /**
   * Query for a list of dialer campaign schedules.
   *
   * `GET /api/v2/outbound/schedules/campaigns`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:viewSchedule, outbound:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-campaigns
   */
  async getOutboundSchedulesCampaigns(options?: RequestOptions): Promise<Schemas.CampaignSchedule[]> {
    return this.http.request<Schemas.CampaignSchedule[]>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/schedules/campaigns",
    });
  }

  /**
   * Get a dialer campaign schedule.
   *
   * `GET /api/v2/outbound/schedules/campaigns/{campaignId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaign:viewSchedule, outbound:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-campaigns--campaignId-
   */
  async getOutboundSchedulesCampaign(params: Outbound_getOutboundSchedulesCampaignParams, options?: RequestOptions): Promise<Schemas.CampaignSchedule> {
    return this.http.request<Schemas.CampaignSchedule>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/schedules/campaigns/{campaignId}",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Update a new campaign schedule.
   *
   * `PUT /api/v2/outbound/schedules/campaigns/{campaignId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaign:editSchedule, outbound:schedule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-campaigns--campaignId-
   */
  async putOutboundSchedulesCampaign(params: Outbound_putOutboundSchedulesCampaignParams, options?: RequestOptions): Promise<Schemas.CampaignSchedule> {
    return this.http.request<Schemas.CampaignSchedule>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/schedules/campaigns/{campaignId}",
      pathParams: { campaignId: params.campaignId },
      body: params.body,
    });
  }

  /**
   * Delete a dialer campaign schedule.
   *
   * `DELETE /api/v2/outbound/schedules/campaigns/{campaignId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaign:deleteSchedule, outbound:schedule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-campaigns--campaignId-
   */
  async deleteOutboundSchedulesCampaign(params: Outbound_deleteOutboundSchedulesCampaignParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/schedules/campaigns/{campaignId}",
      pathParams: { campaignId: params.campaignId },
    });
  }

  /**
   * Query for a list of email campaign schedules.
   *
   * `GET /api/v2/outbound/schedules/emailcampaigns`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:emailCampaign:viewSchedule, outbound:emailCampaignSchedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-emailcampaigns
   */
  async getOutboundSchedulesEmailcampaigns(options?: RequestOptions): Promise<Schemas.EmailCampaignScheduleEntityListing> {
    return this.http.request<Schemas.EmailCampaignScheduleEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/schedules/emailcampaigns",
    });
  }

  /**
   * Get an email campaign schedule.
   *
   * `GET /api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:emailCampaign:viewSchedule, outbound:emailCampaignSchedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-emailcampaigns--emailCampaignId-
   */
  async getOutboundSchedulesEmailcampaign(params: Outbound_getOutboundSchedulesEmailcampaignParams, options?: RequestOptions): Promise<Schemas.EmailCampaignSchedule> {
    return this.http.request<Schemas.EmailCampaignSchedule>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}",
      pathParams: { emailCampaignId: params.emailCampaignId },
    });
  }

  /**
   * Update an email campaign schedule.
   *
   * `PUT /api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:emailCampaign:editSchedule, outbound:emailCampaignSchedule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-emailcampaigns--emailCampaignId-
   */
  async putOutboundSchedulesEmailcampaign(params: Outbound_putOutboundSchedulesEmailcampaignParams, options?: RequestOptions): Promise<Schemas.EmailCampaignSchedule> {
    return this.http.request<Schemas.EmailCampaignSchedule>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}",
      pathParams: { emailCampaignId: params.emailCampaignId },
      body: params.body,
    });
  }

  /**
   * Delete an email campaign schedule.
   *
   * `DELETE /api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:emailCampaign:deleteSchedule, outbound:emailCampaignSchedule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-emailcampaigns--emailCampaignId-
   */
  async deleteOutboundSchedulesEmailcampaign(params: Outbound_deleteOutboundSchedulesEmailcampaignParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}",
      pathParams: { emailCampaignId: params.emailCampaignId },
    });
  }

  /**
   * Query for a list of messaging campaign schedules.
   *
   * `GET /api/v2/outbound/schedules/messagingcampaigns`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:messagingCampaign:viewSchedule, outbound:messagingCampaignSchedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-messagingcampaigns
   */
  async getOutboundSchedulesMessagingcampaigns(options?: RequestOptions): Promise<Schemas.MessagingCampaignScheduleEntityListing> {
    return this.http.request<Schemas.MessagingCampaignScheduleEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/schedules/messagingcampaigns",
    });
  }

  /**
   * Get a messaging campaign schedule.
   *
   * `GET /api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:messagingCampaign:viewSchedule, outbound:messagingCampaignSchedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-messagingcampaigns--messagingCampaignId-
   */
  async getOutboundSchedulesMessagingcampaign(params: Outbound_getOutboundSchedulesMessagingcampaignParams, options?: RequestOptions): Promise<Schemas.MessagingCampaignSchedule> {
    return this.http.request<Schemas.MessagingCampaignSchedule>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}",
      pathParams: { messagingCampaignId: params.messagingCampaignId },
    });
  }

  /**
   * Update a new messaging campaign schedule.
   *
   * `PUT /api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:messagingCampaign:editSchedule, outbound:messagingCampaignSchedule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-messagingcampaigns--messagingCampaignId-
   */
  async putOutboundSchedulesMessagingcampaign(params: Outbound_putOutboundSchedulesMessagingcampaignParams, options?: RequestOptions): Promise<Schemas.MessagingCampaignSchedule> {
    return this.http.request<Schemas.MessagingCampaignSchedule>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}",
      pathParams: { messagingCampaignId: params.messagingCampaignId },
      body: params.body,
    });
  }

  /**
   * Delete a messaging campaign schedule.
   *
   * `DELETE /api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:messagingCampaign:deleteSchedule, outbound:messagingCampaignSchedule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-messagingcampaigns--messagingCampaignId-
   */
  async deleteOutboundSchedulesMessagingcampaign(params: Outbound_deleteOutboundSchedulesMessagingcampaignParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}",
      pathParams: { messagingCampaignId: params.messagingCampaignId },
    });
  }

  /**
   * Query for a list of dialer sequence schedules.
   *
   * `GET /api/v2/outbound/schedules/sequences`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaignSequenceSchedule:view, outbound:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-sequences
   */
  async getOutboundSchedulesSequences(options?: RequestOptions): Promise<Schemas.SequenceSchedule[]> {
    return this.http.request<Schemas.SequenceSchedule[]>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/schedules/sequences",
    });
  }

  /**
   * Get a dialer sequence schedule.
   *
   * `GET /api/v2/outbound/schedules/sequences/{sequenceId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaignSequenceSchedule:view, outbound:schedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-sequences--sequenceId-
   */
  async getOutboundSchedulesSequence(params: Outbound_getOutboundSchedulesSequenceParams, options?: RequestOptions): Promise<Schemas.SequenceSchedule> {
    return this.http.request<Schemas.SequenceSchedule>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/schedules/sequences/{sequenceId}",
      pathParams: { sequenceId: params.sequenceId },
    });
  }

  /**
   * Update a new sequence schedule.
   *
   * `PUT /api/v2/outbound/schedules/sequences/{sequenceId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaignSequenceSchedule:edit, outbound:schedule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-sequences--sequenceId-
   */
  async putOutboundSchedulesSequence(params: Outbound_putOutboundSchedulesSequenceParams, options?: RequestOptions): Promise<Schemas.SequenceSchedule> {
    return this.http.request<Schemas.SequenceSchedule>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/schedules/sequences/{sequenceId}",
      pathParams: { sequenceId: params.sequenceId },
      body: params.body,
    });
  }

  /**
   * Delete a dialer sequence schedule.
   *
   * `DELETE /api/v2/outbound/schedules/sequences/{sequenceId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaignSequenceSchedule:delete, outbound:schedule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-sequences--sequenceId-
   */
  async deleteOutboundSchedulesSequence(params: Outbound_deleteOutboundSchedulesSequenceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/schedules/sequences/{sequenceId}",
      pathParams: { sequenceId: params.sequenceId },
    });
  }

  /**
   * Query for a list of WhatsApp campaign schedules.
   *
   * `GET /api/v2/outbound/schedules/whatsappcampaigns`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:whatsAppCampaign:viewSchedule, outbound:whatsAppCampaignSchedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-whatsappcampaigns
   */
  async getOutboundSchedulesWhatsappcampaigns(options?: RequestOptions): Promise<Schemas.WhatsAppCampaignScheduleEntityListing> {
    return this.http.request<Schemas.WhatsAppCampaignScheduleEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/schedules/whatsappcampaigns",
    });
  }

  /**
   * Get a WhatsApp campaign schedule.
   *
   * `GET /api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:whatsAppCampaign:viewSchedule, outbound:whatsAppCampaignSchedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-whatsappcampaigns--whatsAppCampaignId-
   */
  async getOutboundSchedulesWhatsappcampaign(params: Outbound_getOutboundSchedulesWhatsappcampaignParams, options?: RequestOptions): Promise<Schemas.WhatsAppCampaignSchedule> {
    return this.http.request<Schemas.WhatsAppCampaignSchedule>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}",
      pathParams: { whatsAppCampaignId: params.whatsAppCampaignId },
    });
  }

  /**
   * Update a WhatsApp campaign schedule.
   *
   * `PUT /api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:whatsAppCampaign:editSchedule, outbound:whatsAppCampaignSchedule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-whatsappcampaigns--whatsAppCampaignId-
   */
  async putOutboundSchedulesWhatsappcampaign(params: Outbound_putOutboundSchedulesWhatsappcampaignParams, options?: RequestOptions): Promise<Schemas.WhatsAppCampaignSchedule> {
    return this.http.request<Schemas.WhatsAppCampaignSchedule>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}",
      pathParams: { whatsAppCampaignId: params.whatsAppCampaignId },
      body: params.body,
    });
  }

  /**
   * Delete a WhatsApp campaign schedule.
   *
   * `DELETE /api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:whatsAppCampaign:deleteSchedule, outbound:whatsAppCampaignSchedule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-whatsappcampaigns--whatsAppCampaignId-
   */
  async deleteOutboundSchedulesWhatsappcampaign(params: Outbound_deleteOutboundSchedulesWhatsappcampaignParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}",
      pathParams: { whatsAppCampaignId: params.whatsAppCampaignId },
    });
  }

  /**
   * Query a list of dialer campaign sequences.
   *
   * `GET /api/v2/outbound/sequences`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaignSequence:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-sequences
   */
  async getOutboundSequences(params: Outbound_getOutboundSequencesParams = {}, options?: RequestOptions): Promise<Schemas.CampaignSequenceEntityListing> {
    return this.http.request<Schemas.CampaignSequenceEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/sequences",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new campaign sequence.
   *
   * `POST /api/v2/outbound/sequences`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaignSequence:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-sequences
   */
  async postOutboundSequences(params: Outbound_postOutboundSequencesParams, options?: RequestOptions): Promise<Schemas.CampaignSequence> {
    return this.http.request<Schemas.CampaignSequence>({
      ...options,
      method: "POST",
      path: "/api/v2/outbound/sequences",
      body: params.body,
    });
  }

  /**
   * Get a dialer campaign sequence.
   *
   * `GET /api/v2/outbound/sequences/{sequenceId}`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:campaignSequence:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-sequences--sequenceId-
   */
  async getOutboundSequence(params: Outbound_getOutboundSequenceParams, options?: RequestOptions): Promise<Schemas.CampaignSequence> {
    return this.http.request<Schemas.CampaignSequence>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/sequences/{sequenceId}",
      pathParams: { sequenceId: params.sequenceId },
    });
  }

  /**
   * Update a new campaign sequence.
   *
   * `PUT /api/v2/outbound/sequences/{sequenceId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaignSequence:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-sequences--sequenceId-
   */
  async putOutboundSequence(params: Outbound_putOutboundSequenceParams, options?: RequestOptions): Promise<Schemas.CampaignSequence> {
    return this.http.request<Schemas.CampaignSequence>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/sequences/{sequenceId}",
      pathParams: { sequenceId: params.sequenceId },
      body: params.body,
    });
  }

  /**
   * Delete a dialer campaign sequence.
   *
   * `DELETE /api/v2/outbound/sequences/{sequenceId}`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:campaignSequence:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-sequences--sequenceId-
   */
  async deleteOutboundSequence(params: Outbound_deleteOutboundSequenceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/outbound/sequences/{sequenceId}",
      pathParams: { sequenceId: params.sequenceId },
    });
  }

  /**
   * Get the outbound settings for this organization
   *
   * `GET /api/v2/outbound/settings`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:settings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-settings
   */
  async getOutboundSettings(options?: RequestOptions): Promise<Schemas.OutboundSettings> {
    return this.http.request<Schemas.OutboundSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/settings",
    });
  }

  /**
   * Update the outbound settings for this organization
   *
   * `PATCH /api/v2/outbound/settings`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-settings
   */
  async patchOutboundSettings(params: Outbound_patchOutboundSettingsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/outbound/settings",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get the Dialer wrap up code mapping.
   *
   * `GET /api/v2/outbound/wrapupcodemappings`
   * OAuth Scopes: outbound, outbound:readonly
   * Permissions (ANY): outbound:wrapUpCodeMapping:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-wrapupcodemappings
   */
  async getOutboundWrapupcodemappings(options?: RequestOptions): Promise<Schemas.WrapUpCodeMapping> {
    return this.http.request<Schemas.WrapUpCodeMapping>({
      ...options,
      method: "GET",
      path: "/api/v2/outbound/wrapupcodemappings",
    });
  }

  /**
   * Update the Dialer wrap up code mapping.
   *
   * `PUT /api/v2/outbound/wrapupcodemappings`
   * OAuth Scopes: outbound
   * Permissions (ANY): outbound:wrapUpCodeMapping:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-wrapupcodemappings
   */
  async putOutboundWrapupcodemappings(params: Outbound_putOutboundWrapupcodemappingsParams, options?: RequestOptions): Promise<Schemas.WrapUpCodeMapping> {
    return this.http.request<Schemas.WrapUpCodeMapping>({
      ...options,
      method: "PUT",
      path: "/api/v2/outbound/wrapupcodemappings",
      body: params.body,
    });
  }

}
