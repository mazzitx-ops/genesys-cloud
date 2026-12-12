/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Analytics (analytics)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Analytics_postAnalyticsActionsAggregatesJobsParams {
  /** query */
  body: Schemas.ActionAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsActionsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsActionsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsActionsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsActionsAggregatesQueryParams {
  /** query */
  body: Schemas.ActionAggregationQuery;
}

export interface Analytics_postAnalyticsAgentcopilotsAggregatesJobsParams {
  /** query */
  body: Schemas.AgentCopilotAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsAgentcopilotsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsAgentcopilotsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsAgentcopilotsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsAgentcopilotsAggregatesQueryParams {
  /** query */
  body: Schemas.AgentCopilotAggregationQuery;
}

export interface Analytics_postAnalyticsAgenticvirtualagentsAggregatesJobsParams {
  /** query */
  body: Schemas.AgenticVirtualAgentAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsAgenticvirtualagentsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsAgenticvirtualagentsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsAgenticvirtualagentsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsAgenticvirtualagentsAggregatesQueryParams {
  /** query */
  body: Schemas.AgenticVirtualAgentAggregationQuery;
}

export interface Analytics_postAnalyticsAgentsStatusCountsParams {
  /** query */
  body: Schemas.AgentStateCountsRequest;
  query?: {
    /** Include to choose which groupings to count by and return. If not included it will return only counts grouped by segmentType */
    groupBy?: ("segmentType" | "presence" | "routingStatus" | "isOutOfOffice" | "adherenceState" | "scheduledActivityCategory" | "actualActivityCategory" | "workitemStatusCategory" | "workitemAssignmentState")[];
  };
}

export interface Analytics_postAnalyticsAgentsStatusQueryParams {
  /** query */
  body: Schemas.AgentStateQueryRequest;
}

export interface Analytics_getAnalyticsAgentStatusParams {
  /** userId */
  userId: string;
}

export interface Analytics_getAnalyticsBotflowDivisionsReportingturnsParams {
  /** ID of the bot flow. */
  botFlowId: string;
  query?: {
    /** The cursor that points to the ID of the last item in the list of entities that has been returned. */
    after?: string;
    /** Max number of entities to return. Maximum of 250 */
    pageSize?: string;
    /** Date range filter based on the date the individual resources were completed. UTC is the default if no TZ is supplied, however alternate timezones can be used e.g: '2022-11-22T09:11:11.111+08:00/2022-11-30T07:17:44.586-07'. . Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    interval?: string;
    /** Optional action ID to get the reporting turns associated to a particular flow action */
    actionId?: string;
    /** Optional session ID to get the reporting turns for a particular session. Specifying a session ID alongside an action ID or a language or any ask action results is not allowed. */
    sessionId?: string;
    /** Optional language code to get the reporting turns for a particular language */
    language?: string;
    /** Optional case-insensitive comma separated list of ask action results to filter the reporting turns. */
    askActionResults?: "AgentRequestedByUser" | "ConfirmationRequired" | "DisambiguationRequired" | "Error" | "ExpressionError" | "NoInputCollection" | "NoInputConfirmation" | "NoInputDisambiguation" | "NoMatchCollection" | "NoMatchConfirmation" | "NoMatchDisambiguation" | "SuccessCollection" | "SkippedCollection" | "SuccessConfirmationNo" | "SuccessConfirmationYes" | "SuccessDisambiguation" | "SuccessDisambiguationNone" | "GuardrailsViolation";
  };
}

export interface Analytics_getAnalyticsBotflowReportingturnsParams {
  /** ID of the bot flow. */
  botFlowId: string;
  query?: {
    /** The cursor that points to the ID of the last item in the list of entities that has been returned. */
    after?: string;
    /** Max number of entities to return. Maximum of 250 */
    pageSize?: string;
    /** Date range filter based on the date the individual resources were completed. UTC is the default if no TZ is supplied, however alternate timezones can be used e.g: '2022-11-22T09:11:11.111+08:00/2022-11-30T07:17:44.586-07'. . Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    interval?: string;
    /** Optional action ID to get the reporting turns associated to a particular flow action */
    actionId?: string;
    /** Optional session ID to get the reporting turns for a particular session. Specifying a session ID alongside an action ID or a language or any ask action results is not allowed. */
    sessionId?: string;
    /** Optional language code to get the reporting turns for a particular language */
    language?: string;
    /** Optional case-insensitive comma separated list of ask action results to filter the reporting turns. */
    askActionResults?: "AgentRequestedByUser" | "ConfirmationRequired" | "DisambiguationRequired" | "Error" | "ExpressionError" | "NoInputCollection" | "NoInputConfirmation" | "NoInputDisambiguation" | "NoMatchCollection" | "NoMatchConfirmation" | "NoMatchDisambiguation" | "SuccessCollection" | "SkippedCollection" | "SuccessConfirmationNo" | "SuccessConfirmationYes" | "SuccessDisambiguation" | "SuccessDisambiguationNone" | "GuardrailsViolation";
  };
}

export interface Analytics_getAnalyticsBotflowSessionsParams {
  /** ID of the bot flow. */
  botFlowId: string;
  query?: {
    /** The cursor that points to the ID of the last item in the list of entities that has been returned. */
    after?: string;
    /** Max number of entities to return. Maximum of 250 */
    pageSize?: string;
    /** Date range filter based on the date the individual resources were completed. UTC is the default if no TZ is supplied, however alternate timezones can be used e.g: '2022-11-22T09:11:11.111+08:00/2022-11-30T07:17:44.586-07'. . Intervals are represented as an ISO-8601 string. For example: YYYY-MM-DDThh:mm:ss/YYYY-MM-DDThh:mm:ss */
    interval?: string;
    /** Optional case-insensitive comma separated list of Bot Result Categories to filter sessions by. */
    botResultCategories?: "Unknown" | "UserExit" | "BotExit" | "Error" | "RecognitionFailure" | "UserDisconnect" | "BotDisconnect" | "SessionExpired" | "Transfer";
    /** Optional case-insensitive language code to filter sessions by the language the sessions ended in. */
    endLanguage?: string;
  };
}

export interface Analytics_postAnalyticsBotsAggregatesJobsParams {
  /** query */
  body: Schemas.BotAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsBotsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsBotsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsBotsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsBotsAggregatesQueryParams {
  /** query */
  body: Schemas.BotAggregationQuery;
}

export interface Analytics_postAnalyticsCasemanagementAggregatesJobsParams {
  /** query */
  body: Schemas.CaseManagementAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsCasemanagementAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsCasemanagementAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsCasemanagementAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsCasemanagementAggregatesQueryParams {
  /** query */
  body: Schemas.CaseManagementAggregationQuery;
}

export interface Analytics_postAnalyticsConversationsActivityQueryParams {
  /** query */
  body: Schemas.ConversationActivityQuery;
  query?: {
    /** The desired page size */
    pageSize?: number;
    /** The desired page number */
    pageNumber?: number;
  };
}

export interface Analytics_postAnalyticsConversationsAggregatesJobsParams {
  /** query */
  body: Schemas.ConversationAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsConversationsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsConversationsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsConversationsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsConversationsAggregatesQueryParams {
  /** query */
  body: Schemas.ConversationAggregationQuery;
}

export interface Analytics_getAnalyticsConversationsDetailsParams {
  query?: {
    /** Comma-separated conversation ids */
    id?: string[];
  };
}

export interface Analytics_postAnalyticsConversationsDetailsJobsParams {
  /** query */
  body: Schemas.AsyncConversationQuery;
}

export interface Analytics_getAnalyticsConversationsDetailsJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsConversationsDetailsJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsConversationsDetailsJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Indicates where to resume query results (not required for first page) */
    cursor?: string;
    /** The desired maximum number of results */
    pageSize?: number;
  };
}

export interface Analytics_postAnalyticsConversationsDetailsQueryParams {
  /** query */
  body: Schemas.ConversationQuery;
}

export interface Analytics_getAnalyticsConversationDetailsParams {
  /** conversationId */
  conversationId: string;
}

export interface Analytics_postAnalyticsConversationDetailsPropertiesParams {
  /** conversationId */
  conversationId: string;
  /** request */
  body: Schemas.PropertyIndexRequest;
}

export interface Analytics_postAnalyticsCopilotsAggregatesJobsParams {
  /** query */
  body: Schemas.CopilotAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsCopilotsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsCopilotsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsCopilotsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsCopilotsAggregatesQueryParams {
  /** query */
  body: Schemas.CopilotAggregationQuery;
}

export interface Analytics_postAnalyticsDataextractionDownloadsBulkParams {
  /** request */
  body: Schemas.DownloadServiceRequest;
}

export interface Analytics_getAnalyticsDataextractionDownloadsMetadataParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Data schema like conversations */
    dataSchema?: string;
    /** Start DateTime filter. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    dateStart?: string;
    /** End DateTime filter. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    dateEnd?: string;
  };
}

export interface Analytics_getAnalyticsDataextractionDownloadParams {
  /** Unique file Id to download */
  downloadId: string;
}

export interface Analytics_putAnalyticsDataretentionSettingsParams {
  /** retentionDays */
  body: Schemas.UpdateAnalyticsDataRetentionRequest;
}

export interface Analytics_postAnalyticsEvaluationsAggregatesJobsParams {
  /** query */
  body: Schemas.EvaluationAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsEvaluationsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsEvaluationsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsEvaluationsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsEvaluationsAggregatesQueryParams {
  /** query */
  body: Schemas.EvaluationAggregationQuery;
}

export interface Analytics_postAnalyticsFlowexecutionsAggregatesJobsParams {
  /** query */
  body: Schemas.FlowExecutionAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsFlowexecutionsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsFlowexecutionsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsFlowexecutionsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsFlowexecutionsAggregatesQueryParams {
  /** query */
  body: Schemas.FlowExecutionAggregationQuery;
}

export interface Analytics_postAnalyticsFlowsActivityQueryParams {
  /** query */
  body: Schemas.FlowActivityQuery;
  query?: {
    /** The desired page size */
    pageSize?: number;
    /** The desired page number */
    pageNumber?: number;
  };
}

export interface Analytics_postAnalyticsFlowsAggregatesJobsParams {
  /** query */
  body: Schemas.FlowAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsFlowsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsFlowsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsFlowsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsFlowsAggregatesQueryParams {
  /** query */
  body: Schemas.FlowAggregationQuery;
}

export interface Analytics_postAnalyticsFlowsObservationsQueryParams {
  /** query */
  body: Schemas.FlowObservationQuery;
}

export interface Analytics_postAnalyticsJourneysAggregatesJobsParams {
  /** query */
  body: Schemas.JourneyAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsJourneysAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsJourneysAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsJourneysAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsJourneysAggregatesQueryParams {
  /** query */
  body: Schemas.JourneyAggregationQuery;
}

export interface Analytics_postAnalyticsKnowledgeAggregatesJobsParams {
  /** query */
  body: Schemas.KnowledgeAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsKnowledgeAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsKnowledgeAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsKnowledgeAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsKnowledgeAggregatesQueryParams {
  /** query */
  body: Schemas.KnowledgeAggregationQuery;
}

export interface Analytics_postAnalyticsKpiattributionsAggregatesJobsParams {
  /** query */
  body: Schemas.KpiAttributionAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsKpiattributionsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsKpiattributionsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsKpiattributionsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsKpiattributionsAggregatesQueryParams {
  /** query */
  body: Schemas.KpiAttributionAggregationQuery;
}

export interface Analytics_postAnalyticsQueuesObservationsQueryParams {
  /** query */
  body: Schemas.QueueObservationQuery;
}

export interface Analytics_postAnalyticsRatelimitsAggregatesQueryParams {
  /** query */
  body: Schemas.RateLimitAggregationQuery;
}

export interface Analytics_getAnalyticsReportingDashboardsUsersParams {
  query?: {
    sortBy?: string;
    pageNumber?: number;
    pageSize?: number;
    /** A list of user IDs to fetch by bulk */
    id?: string[];
    /** Only list users of this state */
    state?: "active" | "inactive";
    /** Only list users with deleted dashboards */
    deletedOnly?: boolean;
  };
}

export interface Analytics_postAnalyticsReportingDashboardsUsersBulkRemoveParams {
  /** List of userIds */
  body: string[];
}

export interface Analytics_getAnalyticsReportingDashboardsUserParams {
  /** User ID */
  userId: string;
}

export interface Analytics_getAnalyticsReportingExportsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Analytics_postAnalyticsReportingExportsParams {
  /** ReportingExportJobRequest */
  body: Schemas.ReportingExportJobRequest;
}

export interface Analytics_patchAnalyticsReportingSettingsParams {
  /** AnalyticsReportingSettingsRequest */
  body: Schemas.AnalyticsReportingSettings;
}

export interface Analytics_postAnalyticsReportingSettingsDashboardsBulkRemoveParams {
  body: Schemas.DashboardConfigurationBulkRequest;
}

export interface Analytics_getAnalyticsReportingSettingsDashboardsQueryParams {
  query: {
    /** name of the dashboard */
    name?: string;
    /** List dashboard of given type */
    dashboardType: "All" | "Public" | "Private" | "Shared" | "Favorites";
    /** List dashboard of given state */
    dashboardState?: "Active" | "Deleted";
    /** Filter dashboard based on the owner of dashboard */
    dashboardAccessFilter: "OwnedByMe" | "OwnedByAnyone" | "NotOwnedByMe";
    sortBy?: string;
    pageNumber?: number;
    pageSize?: number;
  };
}

export interface Analytics_postAnalyticsReportingSettingsDashboardsQueryParams {
  body: Schemas.DashboardConfigurationQueryRequest;
}

export interface Analytics_getAnalyticsReportingSettingsUserDashboardsParams {
  /** User ID */
  userId: string;
  query?: {
    sortBy?: string;
    pageNumber?: number;
    pageSize?: number;
    /** If true, retrieve only public dashboards */
    publicOnly?: boolean;
    /** If true, retrieve only favorite dashboards */
    favoriteOnly?: boolean;
    /** If true, retrieve only deleted dashboards that are still recoverable */
    deletedOnly?: boolean;
    /** retrieve dashboards that match with given name */
    name?: string;
  };
}

export interface Analytics_postAnalyticsResolutionsAggregatesJobsParams {
  /** query */
  body: Schemas.ResolutionAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsResolutionsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsResolutionsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsResolutionsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsResolutionsAggregatesQueryParams {
  /** query */
  body: Schemas.ResolutionAggregationQuery;
}

export interface Analytics_postAnalyticsRoutingActivityQueryParams {
  /** query */
  body: Schemas.RoutingActivityQuery;
  query?: {
    /** The desired page size */
    pageSize?: number;
    /** The desired page number */
    pageNumber?: number;
  };
}

export interface Analytics_postAnalyticsSummariesAggregatesJobsParams {
  /** query */
  body: Schemas.SummaryAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsSummariesAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsSummariesAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsSummariesAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsSummariesAggregatesQueryParams {
  /** query */
  body: Schemas.SummaryAggregationQuery;
}

export interface Analytics_postAnalyticsSurveysAggregatesJobsParams {
  /** query */
  body: Schemas.SurveyAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsSurveysAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsSurveysAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsSurveysAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsSurveysAggregatesQueryParams {
  /** query */
  body: Schemas.SurveyAggregationQuery;
}

export interface Analytics_postAnalyticsTaskmanagementAggregatesJobsParams {
  /** query */
  body: Schemas.TaskManagementAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsTaskmanagementAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsTaskmanagementAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsTaskmanagementAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsTaskmanagementAggregatesQueryParams {
  /** query */
  body: Schemas.TaskManagementAggregationQuery;
}

export interface Analytics_postAnalyticsTaskmanagementMetricsQueryParams {
  /** query */
  body: Schemas.TaskManagementObservationQuery;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. Used for pagination. */
    after?: string;
    /** Limit the number of entities to return. It is not guaranteed that the requested number of entities will be filled in a single request. If an `after` key is returned as part of the response it is possible that more entities that match the filter criteria exist. Maximum of 200. */
    pageSize?: number;
  };
}

export interface Analytics_postAnalyticsTeamsActivityQueryParams {
  /** query */
  body: Schemas.TeamActivityQuery;
  query?: {
    /** The desired page size */
    pageSize?: number;
    /** The desired page number */
    pageNumber?: number;
  };
}

export interface Analytics_postAnalyticsTranscriptsAggregatesJobsParams {
  /** query */
  body: Schemas.TranscriptAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsTranscriptsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsTranscriptsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsTranscriptsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsTranscriptsAggregatesQueryParams {
  /** query */
  body: Schemas.TranscriptAggregationQuery;
}

export interface Analytics_postAnalyticsUsersActivityQueryParams {
  /** query */
  body: Schemas.UserActivityQuery;
  query?: {
    /** The desired page size */
    pageSize?: number;
    /** The desired page number */
    pageNumber?: number;
  };
}

export interface Analytics_postAnalyticsUsersAggregatesJobsParams {
  /** query */
  body: Schemas.UserAsyncAggregationQuery;
}

export interface Analytics_getAnalyticsUsersAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsUsersAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsUsersAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Analytics_postAnalyticsUsersAggregatesQueryParams {
  /** query */
  body: Schemas.UserAggregationQuery;
}

export interface Analytics_postAnalyticsUsersDetailsJobsParams {
  /** query */
  body: Schemas.AsyncUserDetailsQuery;
}

export interface Analytics_getAnalyticsUsersDetailsJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_deleteAnalyticsUsersDetailsJobParams {
  /** jobId */
  jobId: string;
}

export interface Analytics_getAnalyticsUsersDetailsJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Indicates where to resume query results (not required for first page) */
    cursor?: string;
    /** The desired maximum number of results */
    pageSize?: number;
  };
}

export interface Analytics_postAnalyticsUsersDetailsQueryParams {
  /** query */
  body: Schemas.UserDetailsQuery;
}

export interface Analytics_postAnalyticsUsersObservationsQueryParams {
  /** query */
  body: Schemas.UserObservationQuery;
}

/**
 * Analytics API (143 operations).
 * Analytics querying and reporting.
 * @see https://developer.genesys.cloud/analyticsdatamanagement/analytics/analytics-apis
 */
export class AnalyticsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Query for action aggregates asynchronously
   *
   * `POST /api/v2/analytics/actions/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-actions-aggregates-jobs
   */
  async postAnalyticsActionsAggregatesJobs(params: Analytics_postAnalyticsActionsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/actions/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for action aggregates
   *
   * `GET /api/v2/analytics/actions/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-actions-aggregates-jobs--jobId-
   */
  async getAnalyticsActionsAggregatesJob(params: Analytics_getAnalyticsActionsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/actions/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for action aggregates
   *
   * `DELETE /api/v2/analytics/actions/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-actions-aggregates-jobs--jobId-
   */
  async deleteAnalyticsActionsAggregatesJob(params: Analytics_deleteAnalyticsActionsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/actions/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/actions/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-actions-aggregates-jobs--jobId--results
   */
  async getAnalyticsActionsAggregatesJobResults(params: Analytics_getAnalyticsActionsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.ActionAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.ActionAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/actions/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for action aggregates
   *
   * `POST /api/v2/analytics/actions/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): bridge:actions:view, integrations:action:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-actions-aggregates-query
   */
  async postAnalyticsActionsAggregatesQuery(params: Analytics_postAnalyticsActionsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.ActionAggregateQueryResponse> {
    return this.http.request<Schemas.ActionAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/actions/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for agent copilot aggregates asynchronously
   *
   * `POST /api/v2/analytics/agentcopilots/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentCopilotAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agentcopilots-aggregates-jobs
   */
  async postAnalyticsAgentcopilotsAggregatesJobs(params: Analytics_postAnalyticsAgentcopilotsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/agentcopilots/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for agent copilot aggregates
   *
   * `GET /api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentCopilotAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agentcopilots-aggregates-jobs--jobId-
   */
  async getAnalyticsAgentcopilotsAggregatesJob(params: Analytics_getAnalyticsAgentcopilotsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for agent copilot aggregates
   *
   * `DELETE /api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:agentCopilotAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-agentcopilots-aggregates-jobs--jobId-
   */
  async deleteAnalyticsAgentcopilotsAggregatesJob(params: Analytics_deleteAnalyticsAgentcopilotsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentCopilotAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agentcopilots-aggregates-jobs--jobId--results
   */
  async getAnalyticsAgentcopilotsAggregatesJobResults(params: Analytics_getAnalyticsAgentcopilotsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.AgentCopilotAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.AgentCopilotAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for agent copilot aggregates
   *
   * `POST /api/v2/analytics/agentcopilots/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentCopilotAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agentcopilots-aggregates-query
   */
  async postAnalyticsAgentcopilotsAggregatesQuery(params: Analytics_postAnalyticsAgentcopilotsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.AgentCopilotAggregateQueryResponse> {
    return this.http.request<Schemas.AgentCopilotAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/agentcopilots/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for agentic virtual agent aggregates asynchronously
   *
   * `POST /api/v2/analytics/agenticvirtualagents/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agenticvirtualagents-aggregates-jobs
   */
  async postAnalyticsAgenticvirtualagentsAggregatesJobs(params: Analytics_postAnalyticsAgenticvirtualagentsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/agenticvirtualagents/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for agentic virtual agent aggregates
   *
   * `GET /api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agenticvirtualagents-aggregates-jobs--jobId-
   */
  async getAnalyticsAgenticvirtualagentsAggregatesJob(params: Analytics_getAnalyticsAgenticvirtualagentsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for agentic virtual agent aggregates
   *
   * `DELETE /api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-agenticvirtualagents-aggregates-jobs--jobId-
   */
  async deleteAnalyticsAgenticvirtualagentsAggregatesJob(params: Analytics_deleteAnalyticsAgenticvirtualagentsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async agentic virtual agent aggregates query
   *
   * `GET /api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agenticvirtualagents-aggregates-jobs--jobId--results
   */
  async getAnalyticsAgenticvirtualagentsAggregatesJobResults(params: Analytics_getAnalyticsAgenticvirtualagentsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.AgenticVirtualAgentAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for agentic virtual agent aggregates
   *
   * `POST /api/v2/analytics/agenticvirtualagents/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agenticvirtualagents-aggregates-query
   */
  async postAnalyticsAgenticvirtualagentsAggregatesQuery(params: Analytics_postAnalyticsAgenticvirtualagentsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentAggregateQueryResponse> {
    return this.http.request<Schemas.AgenticVirtualAgentAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/agenticvirtualagents/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Count agents by different groupings
   *
   * `POST /api/v2/analytics/agents/status/counts`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentState:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agents-status-counts
   */
  async postAnalyticsAgentsStatusCounts(params: Analytics_postAnalyticsAgentsStatusCountsParams, options?: RequestOptions): Promise<Schemas.AnalyticsAgentStateCountsResponse> {
    return this.http.request<Schemas.AnalyticsAgentStateCountsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/agents/status/counts",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { groupBy: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Retrieve the top 50 agents matching the query filters
   *
   * `POST /api/v2/analytics/agents/status/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentState:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agents-status-query
   */
  async postAnalyticsAgentsStatusQuery(params: Analytics_postAnalyticsAgentsStatusQueryParams, options?: RequestOptions): Promise<Schemas.AnalyticsAgentStateQueryResponse> {
    return this.http.request<Schemas.AnalyticsAgentStateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/agents/status/query",
      body: params.body,
    });
  }

  /**
   * Get an agent and their active sessions by user ID
   *
   * `GET /api/v2/analytics/agents/{userId}/status`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentState:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agents--userId--status
   */
  async getAnalyticsAgentStatus(params: Analytics_getAnalyticsAgentStatusParams, options?: RequestOptions): Promise<Schemas.AnalyticsAgentStateAgentResponse> {
    return this.http.request<Schemas.AnalyticsAgentStateAgentResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/agents/{userId}/status",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Get Reporting Turns (division aware).
   *
   * Returns the reporting turns for the specified flow, filtered by the clients divisions and grouped by session, in reverse chronological order from the date the session was created, with the reporting turns from the most recent session appearing at the start of the list. It is expected that the client will URL encode the request URI once only. For pagination, clients should keep sending requests using the value of 'nextUri' in the response, until it's no longer present, only then have all items have been returned. The 'nextUri' value in the response is already URL encoded (so it doesn't need to be encoded again). Note: resources returned by this endpoint are not persisted indefinitely, as they are deleted after approximately, but not before, 10 days.
   *
   * `GET /api/v2/analytics/botflows/{botFlowId}/divisions/reportingturns`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:botFlowDivisionAwareReportingTurn:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-botflows--botFlowId--divisions-reportingturns
   */
  async getAnalyticsBotflowDivisionsReportingturns(params: Analytics_getAnalyticsBotflowDivisionsReportingturnsParams, options?: RequestOptions): Promise<Schemas.ReportingTurnsResponse> {
    return this.http.request<Schemas.ReportingTurnsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/botflows/{botFlowId}/divisions/reportingturns",
      pathParams: { botFlowId: params.botFlowId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get Reporting Turns.
   *
   * Deprecated: Please use GET /analytics/botflows/{botFlowId}/divisions/reportingturns instead. Returns the reporting turns grouped by session, in reverse chronological order from the date the session was created, with the reporting turns from the most recent session appearing at the start of the list. It is expected that the client will URL encode the request URI once only. For pagination, clients should keep sending requests using the value of 'nextUri' in the response, until it's no longer present, only then have all items have been returned. The 'nextUri' value in the response is already URL encoded (so it doesn't need to be encoded again). Note: resources returned by this endpoint are not persisted indefinitely, as they are deleted after approximately, but not before, 10 days.
   *
   * `GET /api/v2/analytics/botflows/{botFlowId}/reportingturns`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:botFlowReportingTurn:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-botflows--botFlowId--reportingturns
   */
  async getAnalyticsBotflowReportingturns(params: Analytics_getAnalyticsBotflowReportingturnsParams, options?: RequestOptions): Promise<Schemas.ReportingTurnsResponse> {
    return this.http.request<Schemas.ReportingTurnsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/botflows/{botFlowId}/reportingturns",
      pathParams: { botFlowId: params.botFlowId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get Bot Flow Sessions.
   *
   * Returns the bot flow sessions in reverse chronological order from the date they were created. It is expected that the client will URL encode the request URI once only. For pagination, clients should keep sending requests using the value of 'nextUri' in the response, until it's no longer present, only then have all items have been returned. The 'nextUri' value in the response is already URL encoded (so it doesn't need to be encoded again). Note: resources returned by this endpoint are not persisted indefinitely, as they are deleted after approximately, but not before, 10 days.
   *
   * `GET /api/v2/analytics/botflows/{botFlowId}/sessions`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:botFlowSession:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-botflows--botFlowId--sessions
   */
  async getAnalyticsBotflowSessions(params: Analytics_getAnalyticsBotflowSessionsParams, options?: RequestOptions): Promise<Schemas.SessionsResponse> {
    return this.http.request<Schemas.SessionsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/botflows/{botFlowId}/sessions",
      pathParams: { botFlowId: params.botFlowId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for bot aggregates asynchronously
   *
   * `POST /api/v2/analytics/bots/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:botAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-bots-aggregates-jobs
   */
  async postAnalyticsBotsAggregatesJobs(params: Analytics_postAnalyticsBotsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/bots/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for bot aggregates
   *
   * `GET /api/v2/analytics/bots/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:botAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-bots-aggregates-jobs--jobId-
   */
  async getAnalyticsBotsAggregatesJob(params: Analytics_getAnalyticsBotsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/bots/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for bot aggregates
   *
   * `DELETE /api/v2/analytics/bots/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:botAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-bots-aggregates-jobs--jobId-
   */
  async deleteAnalyticsBotsAggregatesJob(params: Analytics_deleteAnalyticsBotsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/bots/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/bots/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:botAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-bots-aggregates-jobs--jobId--results
   */
  async getAnalyticsBotsAggregatesJobResults(params: Analytics_getAnalyticsBotsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.BotAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.BotAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/bots/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for bot aggregates
   *
   * `POST /api/v2/analytics/bots/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:botAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-bots-aggregates-query
   */
  async postAnalyticsBotsAggregatesQuery(params: Analytics_postAnalyticsBotsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.BotAggregateQueryResponse> {
    return this.http.request<Schemas.BotAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/bots/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for case management aggregates asynchronously
   *
   * `POST /api/v2/analytics/casemanagement/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:caseManagementAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-casemanagement-aggregates-jobs
   */
  async postAnalyticsCasemanagementAggregatesJobs(params: Analytics_postAnalyticsCasemanagementAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/casemanagement/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for case management aggregates
   *
   * `GET /api/v2/analytics/casemanagement/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:caseManagementAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-casemanagement-aggregates-jobs--jobId-
   */
  async getAnalyticsCasemanagementAggregatesJob(params: Analytics_getAnalyticsCasemanagementAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/casemanagement/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for case management aggregates
   *
   * `DELETE /api/v2/analytics/casemanagement/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:caseManagementAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-casemanagement-aggregates-jobs--jobId-
   */
  async deleteAnalyticsCasemanagementAggregatesJob(params: Analytics_deleteAnalyticsCasemanagementAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/casemanagement/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async case management query
   *
   * `GET /api/v2/analytics/casemanagement/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:caseManagementAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-casemanagement-aggregates-jobs--jobId--results
   */
  async getAnalyticsCasemanagementAggregatesJobResults(params: Analytics_getAnalyticsCasemanagementAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.CaseManagementAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.CaseManagementAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/casemanagement/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for case management aggregates
   *
   * `POST /api/v2/analytics/casemanagement/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:caseManagementAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-casemanagement-aggregates-query
   */
  async postAnalyticsCasemanagementAggregatesQuery(params: Analytics_postAnalyticsCasemanagementAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.CaseManagementAggregateQueryResponse> {
    return this.http.request<Schemas.CaseManagementAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/casemanagement/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for conversation activity observations
   *
   * `POST /api/v2/analytics/conversations/activity/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:queueObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-activity-query
   */
  async postAnalyticsConversationsActivityQuery(params: Analytics_postAnalyticsConversationsActivityQueryParams, options?: RequestOptions): Promise<Schemas.ConversationActivityResponse> {
    return this.http.request<Schemas.ConversationActivityResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/conversations/activity/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query for conversation aggregates asynchronously
   *
   * `POST /api/v2/analytics/conversations/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:conversationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-aggregates-jobs
   */
  async postAnalyticsConversationsAggregatesJobs(params: Analytics_postAnalyticsConversationsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/conversations/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for conversation aggregates
   *
   * `GET /api/v2/analytics/conversations/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:conversationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-aggregates-jobs--jobId-
   */
  async getAnalyticsConversationsAggregatesJob(params: Analytics_getAnalyticsConversationsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for conversation aggregates
   *
   * `DELETE /api/v2/analytics/conversations/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:conversationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-conversations-aggregates-jobs--jobId-
   */
  async deleteAnalyticsConversationsAggregatesJob(params: Analytics_deleteAnalyticsConversationsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/conversations/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/conversations/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:conversationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-aggregates-jobs--jobId--results
   */
  async getAnalyticsConversationsAggregatesJobResults(params: Analytics_getAnalyticsConversationsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.ConversationAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.ConversationAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for conversation aggregates
   *
   * `POST /api/v2/analytics/conversations/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:conversationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-aggregates-query
   */
  async postAnalyticsConversationsAggregatesQuery(params: Analytics_postAnalyticsConversationsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.ConversationAggregateQueryResponse> {
    return this.http.request<Schemas.ConversationAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/conversations/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Gets multiple conversations by id
   *
   * `GET /api/v2/analytics/conversations/details`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details
   */
  async getAnalyticsConversationsDetails(params: Analytics_getAnalyticsConversationsDetailsParams = {}, options?: RequestOptions): Promise<Schemas.AnalyticsConversationWithoutAttributesMultiGetResponse> {
    return this.http.request<Schemas.AnalyticsConversationWithoutAttributesMultiGetResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/details",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Query for conversation details asynchronously
   *
   * `POST /api/v2/analytics/conversations/details/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view, externalContacts:conversation:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-details-jobs
   */
  async postAnalyticsConversationsDetailsJobs(params: Analytics_postAnalyticsConversationsDetailsJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/conversations/details/jobs",
      body: params.body,
    });
  }

  /**
   * Lookup the datalake availability date and time
   *
   * `GET /api/v2/analytics/conversations/details/jobs/availability`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:conversationDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs-availability
   */
  async getAnalyticsConversationsDetailsJobsAvailability(options?: RequestOptions): Promise<Schemas.DataAvailabilityResponse> {
    return this.http.request<Schemas.DataAvailabilityResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/details/jobs/availability",
    });
  }

  /**
   * Get status for async query for conversation details
   *
   * `GET /api/v2/analytics/conversations/details/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs--jobId-
   */
  async getAnalyticsConversationsDetailsJob(params: Analytics_getAnalyticsConversationsDetailsJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/details/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async details job
   *
   * `DELETE /api/v2/analytics/conversations/details/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-conversations-details-jobs--jobId-
   */
  async deleteAnalyticsConversationsDetailsJob(params: Analytics_deleteAnalyticsConversationsDetailsJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/conversations/details/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async details job
   *
   * `GET /api/v2/analytics/conversations/details/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs--jobId--results
   */
  async getAnalyticsConversationsDetailsJobResults(params: Analytics_getAnalyticsConversationsDetailsJobResultsParams, options?: RequestOptions): Promise<Schemas.AnalyticsConversationAsyncQueryResponse> {
    return this.http.request<Schemas.AnalyticsConversationAsyncQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/details/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for conversation details
   *
   * `POST /api/v2/analytics/conversations/details/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view, externalContacts:conversation:viewAll
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-details-query
   */
  async postAnalyticsConversationsDetailsQuery(params: Analytics_postAnalyticsConversationsDetailsQueryParams, options?: RequestOptions): Promise<Schemas.AnalyticsConversationQueryResponse> {
    return this.http.request<Schemas.AnalyticsConversationQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/conversations/details/query",
      body: params.body,
    });
  }

  /**
   * Get a conversation by id
   *
   * `GET /api/v2/analytics/conversations/{conversationId}/details`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations--conversationId--details
   */
  async getAnalyticsConversationDetails(params: Analytics_getAnalyticsConversationDetailsParams, options?: RequestOptions): Promise<Schemas.AnalyticsConversationWithoutAttributes> {
    return this.http.request<Schemas.AnalyticsConversationWithoutAttributes>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/conversations/{conversationId}/details",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Index conversation properties
   *
   * `POST /api/v2/analytics/conversations/{conversationId}/details/properties`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:conversationProperties:index
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations--conversationId--details-properties
   */
  async postAnalyticsConversationDetailsProperties(params: Analytics_postAnalyticsConversationDetailsPropertiesParams, options?: RequestOptions): Promise<Schemas.PropertyIndexRequest> {
    return this.http.request<Schemas.PropertyIndexRequest>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/conversations/{conversationId}/details/properties",
      pathParams: { conversationId: params.conversationId },
      body: params.body,
    });
  }

  /**
   * Query for copilot aggregates asynchronously
   *
   * `POST /api/v2/analytics/copilots/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:copilotsAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-copilots-aggregates-jobs
   */
  async postAnalyticsCopilotsAggregatesJobs(params: Analytics_postAnalyticsCopilotsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/copilots/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for copilot aggregates
   *
   * `GET /api/v2/analytics/copilots/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:copilotsAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-copilots-aggregates-jobs--jobId-
   */
  async getAnalyticsCopilotsAggregatesJob(params: Analytics_getAnalyticsCopilotsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/copilots/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for copilot aggregates
   *
   * `DELETE /api/v2/analytics/copilots/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:copilotsAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-copilots-aggregates-jobs--jobId-
   */
  async deleteAnalyticsCopilotsAggregatesJob(params: Analytics_deleteAnalyticsCopilotsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/copilots/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/copilots/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:copilotsAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-copilots-aggregates-jobs--jobId--results
   */
  async getAnalyticsCopilotsAggregatesJobResults(params: Analytics_getAnalyticsCopilotsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.CopilotAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.CopilotAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/copilots/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for copilot aggregates
   *
   * `POST /api/v2/analytics/copilots/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:copilotsAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-copilots-aggregates-query
   */
  async postAnalyticsCopilotsAggregatesQuery(params: Analytics_postAnalyticsCopilotsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.CopilotAggregateQueryResponse> {
    return this.http.request<Schemas.CopilotAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/copilots/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Get download URLs for analytics data warehouse files
   *
   * `POST /api/v2/analytics/dataextraction/downloads/bulk`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:datawarehouse:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-dataextraction-downloads-bulk
   */
  async postAnalyticsDataextractionDownloadsBulk(params: Analytics_postAnalyticsDataextractionDownloadsBulkParams, options?: RequestOptions): Promise<Schemas.DataExtractionFileUrlListing> {
    return this.http.request<Schemas.DataExtractionFileUrlListing>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/dataextraction/downloads/bulk",
      body: params.body,
    });
  }

  /**
   * Get metadata on files available for extraction
   *
   * `GET /api/v2/analytics/dataextraction/downloads/metadata`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:datawarehouse:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-dataextraction-downloads-metadata
   */
  async getAnalyticsDataextractionDownloadsMetadata(params: Analytics_getAnalyticsDataextractionDownloadsMetadataParams = {}, options?: RequestOptions): Promise<Schemas.DataExtractionFileSchemaListing> {
    return this.http.request<Schemas.DataExtractionFileSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/dataextraction/downloads/metadata",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get analytics data warehouse file download
   *
   * `GET /api/v2/analytics/dataextraction/downloads/{downloadId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:datawarehouse:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-dataextraction-downloads--downloadId-
   */
  async getAnalyticsDataextractionDownload(params: Analytics_getAnalyticsDataextractionDownloadParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/dataextraction/downloads/{downloadId}",
      pathParams: { downloadId: params.downloadId },
    });
  }

  /**
   * Get analytics data retention setting
   *
   * `GET /api/v2/analytics/dataretention/settings`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:dataRetention:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-dataretention-settings
   */
  async getAnalyticsDataretentionSettings(options?: RequestOptions): Promise<Schemas.AnalyticsDataRetentionResponse> {
    return this.http.request<Schemas.AnalyticsDataRetentionResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/dataretention/settings",
    });
  }

  /**
   * Update analytics data retention setting
   *
   * `PUT /api/v2/analytics/dataretention/settings`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:dataRetention:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-analytics-dataretention-settings
   */
  async putAnalyticsDataretentionSettings(params: Analytics_putAnalyticsDataretentionSettingsParams, options?: RequestOptions): Promise<Schemas.AnalyticsDataRetentionResponse> {
    return this.http.request<Schemas.AnalyticsDataRetentionResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/analytics/dataretention/settings",
      body: params.body,
    });
  }

  /**
   * Query for evaluation aggregates asynchronously
   *
   * `POST /api/v2/analytics/evaluations/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:evaluationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-evaluations-aggregates-jobs
   */
  async postAnalyticsEvaluationsAggregatesJobs(params: Analytics_postAnalyticsEvaluationsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/evaluations/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for evaluation aggregates
   *
   * `GET /api/v2/analytics/evaluations/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:evaluationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-evaluations-aggregates-jobs--jobId-
   */
  async getAnalyticsEvaluationsAggregatesJob(params: Analytics_getAnalyticsEvaluationsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/evaluations/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for evaluation aggregates
   *
   * `DELETE /api/v2/analytics/evaluations/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:evaluationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-evaluations-aggregates-jobs--jobId-
   */
  async deleteAnalyticsEvaluationsAggregatesJob(params: Analytics_deleteAnalyticsEvaluationsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/evaluations/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/evaluations/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:evaluationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-evaluations-aggregates-jobs--jobId--results
   */
  async getAnalyticsEvaluationsAggregatesJobResults(params: Analytics_getAnalyticsEvaluationsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.EvaluationAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.EvaluationAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/evaluations/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for evaluation aggregates
   *
   * `POST /api/v2/analytics/evaluations/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:evaluationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-evaluations-aggregates-query
   */
  async postAnalyticsEvaluationsAggregatesQuery(params: Analytics_postAnalyticsEvaluationsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.EvaluationAggregateQueryResponse> {
    return this.http.request<Schemas.EvaluationAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/evaluations/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for flow execution aggregates asynchronously
   *
   * `POST /api/v2/analytics/flowexecutions/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:flowExecutionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flowexecutions-aggregates-jobs
   */
  async postAnalyticsFlowexecutionsAggregatesJobs(params: Analytics_postAnalyticsFlowexecutionsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/flowexecutions/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for flow execution aggregates
   *
   * `GET /api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:flowExecutionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-flowexecutions-aggregates-jobs--jobId-
   */
  async getAnalyticsFlowexecutionsAggregatesJob(params: Analytics_getAnalyticsFlowexecutionsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for flow execution aggregates
   *
   * `DELETE /api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:flowExecutionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-flowexecutions-aggregates-jobs--jobId-
   */
  async deleteAnalyticsFlowexecutionsAggregatesJob(params: Analytics_deleteAnalyticsFlowexecutionsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:flowExecutionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-flowexecutions-aggregates-jobs--jobId--results
   */
  async getAnalyticsFlowexecutionsAggregatesJobResults(params: Analytics_getAnalyticsFlowexecutionsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.FlowExecutionAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.FlowExecutionAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for flow execution aggregates
   *
   * `POST /api/v2/analytics/flowexecutions/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:flowExecutionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flowexecutions-aggregates-query
   */
  async postAnalyticsFlowexecutionsAggregatesQuery(params: Analytics_postAnalyticsFlowexecutionsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.FlowExecutionAggregateQueryResponse> {
    return this.http.request<Schemas.FlowExecutionAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/flowexecutions/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for flow activity observations
   *
   * `POST /api/v2/analytics/flows/activity/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:flowObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-activity-query
   */
  async postAnalyticsFlowsActivityQuery(params: Analytics_postAnalyticsFlowsActivityQueryParams, options?: RequestOptions): Promise<Schemas.FlowActivityResponse> {
    return this.http.request<Schemas.FlowActivityResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/flows/activity/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query for flow aggregates asynchronously
   *
   * `POST /api/v2/analytics/flows/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:flowAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-aggregates-jobs
   */
  async postAnalyticsFlowsAggregatesJobs(params: Analytics_postAnalyticsFlowsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/flows/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for Flow aggregates
   *
   * `GET /api/v2/analytics/flows/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:flowAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-flows-aggregates-jobs--jobId-
   */
  async getAnalyticsFlowsAggregatesJob(params: Analytics_getAnalyticsFlowsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/flows/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for flow aggregates
   *
   * `DELETE /api/v2/analytics/flows/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:flowAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-flows-aggregates-jobs--jobId-
   */
  async deleteAnalyticsFlowsAggregatesJob(params: Analytics_deleteAnalyticsFlowsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/flows/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/flows/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:flowAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-flows-aggregates-jobs--jobId--results
   */
  async getAnalyticsFlowsAggregatesJobResults(params: Analytics_getAnalyticsFlowsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.FlowAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.FlowAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/flows/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for flow aggregates
   *
   * `POST /api/v2/analytics/flows/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:flowAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-aggregates-query
   */
  async postAnalyticsFlowsAggregatesQuery(params: Analytics_postAnalyticsFlowsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.FlowAggregateQueryResponse> {
    return this.http.request<Schemas.FlowAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/flows/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for flow observations
   *
   * `POST /api/v2/analytics/flows/observations/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:flowObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-observations-query
   */
  async postAnalyticsFlowsObservationsQuery(params: Analytics_postAnalyticsFlowsObservationsQueryParams, options?: RequestOptions): Promise<Schemas.FlowObservationQueryResponse> {
    return this.http.request<Schemas.FlowObservationQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/flows/observations/query",
      body: params.body,
    });
  }

  /**
   * Query for journey aggregates asynchronously
   *
   * `POST /api/v2/analytics/journeys/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:journeyAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-journeys-aggregates-jobs
   */
  async postAnalyticsJourneysAggregatesJobs(params: Analytics_postAnalyticsJourneysAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/journeys/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for journey aggregates
   *
   * `GET /api/v2/analytics/journeys/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:journeyAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-journeys-aggregates-jobs--jobId-
   */
  async getAnalyticsJourneysAggregatesJob(params: Analytics_getAnalyticsJourneysAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/journeys/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for journey aggregates
   *
   * `DELETE /api/v2/analytics/journeys/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:journeyAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-journeys-aggregates-jobs--jobId-
   */
  async deleteAnalyticsJourneysAggregatesJob(params: Analytics_deleteAnalyticsJourneysAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/journeys/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/journeys/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:journeyAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-journeys-aggregates-jobs--jobId--results
   */
  async getAnalyticsJourneysAggregatesJobResults(params: Analytics_getAnalyticsJourneysAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.JourneyAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.JourneyAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/journeys/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for journey aggregates
   *
   * `POST /api/v2/analytics/journeys/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:journeyAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-journeys-aggregates-query
   */
  async postAnalyticsJourneysAggregatesQuery(params: Analytics_postAnalyticsJourneysAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.JourneyAggregateQueryResponse> {
    return this.http.request<Schemas.JourneyAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/journeys/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for knowledge aggregates asynchronously
   *
   * `POST /api/v2/analytics/knowledge/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:knowledgeAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-knowledge-aggregates-jobs
   */
  async postAnalyticsKnowledgeAggregatesJobs(params: Analytics_postAnalyticsKnowledgeAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/knowledge/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for knowledge aggregates
   *
   * `GET /api/v2/analytics/knowledge/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:knowledgeAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-knowledge-aggregates-jobs--jobId-
   */
  async getAnalyticsKnowledgeAggregatesJob(params: Analytics_getAnalyticsKnowledgeAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/knowledge/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for knowledge aggregates
   *
   * `DELETE /api/v2/analytics/knowledge/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:knowledgeAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-knowledge-aggregates-jobs--jobId-
   */
  async deleteAnalyticsKnowledgeAggregatesJob(params: Analytics_deleteAnalyticsKnowledgeAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/knowledge/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/knowledge/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:knowledgeAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-knowledge-aggregates-jobs--jobId--results
   */
  async getAnalyticsKnowledgeAggregatesJobResults(params: Analytics_getAnalyticsKnowledgeAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.KnowledgeAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.KnowledgeAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/knowledge/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for knowledge aggregates
   *
   * `POST /api/v2/analytics/knowledge/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:knowledgeAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-knowledge-aggregates-query
   */
  async postAnalyticsKnowledgeAggregatesQuery(params: Analytics_postAnalyticsKnowledgeAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.KnowledgeAggregateQueryResponse> {
    return this.http.request<Schemas.KnowledgeAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/knowledge/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for KPI attribution aggregates asynchronously
   *
   * `POST /api/v2/analytics/kpiattributions/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:customKpiAttributionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-kpiattributions-aggregates-jobs
   */
  async postAnalyticsKpiattributionsAggregatesJobs(params: Analytics_postAnalyticsKpiattributionsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/kpiattributions/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for KPI attribution aggregates
   *
   * `GET /api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:customKpiAttributionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-kpiattributions-aggregates-jobs--jobId-
   */
  async getAnalyticsKpiattributionsAggregatesJob(params: Analytics_getAnalyticsKpiattributionsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for KPI attribution aggregates
   *
   * `DELETE /api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:customKpiAttributionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-kpiattributions-aggregates-jobs--jobId-
   */
  async deleteAnalyticsKpiattributionsAggregatesJob(params: Analytics_deleteAnalyticsKpiattributionsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async KPI attribution aggregates query
   *
   * `GET /api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:customKpiAttributionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-kpiattributions-aggregates-jobs--jobId--results
   */
  async getAnalyticsKpiattributionsAggregatesJobResults(params: Analytics_getAnalyticsKpiattributionsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.KpiAttributionAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.KpiAttributionAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for KPI attribution aggregates
   *
   * `POST /api/v2/analytics/kpiattributions/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:customKpiAttributionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-kpiattributions-aggregates-query
   */
  async postAnalyticsKpiattributionsAggregatesQuery(params: Analytics_postAnalyticsKpiattributionsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.KpiAttributionAggregateQueryResponse> {
    return this.http.request<Schemas.KpiAttributionAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/kpiattributions/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for queue observations
   *
   * `POST /api/v2/analytics/queues/observations/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:queueObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-queues-observations-query
   */
  async postAnalyticsQueuesObservationsQuery(params: Analytics_postAnalyticsQueuesObservationsQueryParams, options?: RequestOptions): Promise<Schemas.QueueObservationQueryResponse> {
    return this.http.request<Schemas.QueueObservationQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/queues/observations/query",
      body: params.body,
    });
  }

  /**
   * Query for limits rate limit aggregates. Data populated when limits reach 90% of the maximum. Not a source of truth for limits hit but a best effort estimate.
   *
   * The 'max' property can be used to determine estimated rate limit value hit. See https://developer.genesys.cloud/organization/organization/limits#available-limits for limits that are trackable (Operational Events Enabled).
   *
   * `POST /api/v2/analytics/ratelimits/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:rateLimitAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-ratelimits-aggregates-query
   */
  async postAnalyticsRatelimitsAggregatesQuery(params: Analytics_postAnalyticsRatelimitsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.RateLimitAggregateQueryResponse> {
    return this.http.request<Schemas.RateLimitAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/ratelimits/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Get dashboards summary for users in a org
   *
   * `GET /api/v2/analytics/reporting/dashboards/users`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ALL): analytics:dashboardConfigurations:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-dashboards-users
   */
  async getAnalyticsReportingDashboardsUsers(params: Analytics_getAnalyticsReportingDashboardsUsersParams = {}, options?: RequestOptions): Promise<Schemas.DashboardUserListing> {
    return this.http.request<Schemas.DashboardUserListing>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/reporting/dashboards/users",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Bulk soft delete dashboards owned by other user(s)
   *
   * `POST /api/v2/analytics/reporting/dashboards/users/bulk/remove`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:dashboardConfigurations:deleteActive, analytics:dashboardConfigurations:deleteInactive
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-reporting-dashboards-users-bulk-remove
   */
  async postAnalyticsReportingDashboardsUsersBulkRemove(params: Analytics_postAnalyticsReportingDashboardsUsersBulkRemoveParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/reporting/dashboards/users/bulk/remove",
      body: params.body,
    });
  }

  /**
   * Get dashboards summary for a user
   *
   * `GET /api/v2/analytics/reporting/dashboards/users/{userId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ALL): analytics:dashboardConfigurations:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-dashboards-users--userId-
   */
  async getAnalyticsReportingDashboardsUser(params: Analytics_getAnalyticsReportingDashboardsUserParams, options?: RequestOptions): Promise<Schemas.DashboardUser> {
    return this.http.request<Schemas.DashboardUser>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/reporting/dashboards/users/{userId}",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Get all view export requests for a user
   *
   * `GET /api/v2/analytics/reporting/exports`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ALL): analytics:dataExport:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-exports
   */
  async getAnalyticsReportingExports(params: Analytics_getAnalyticsReportingExportsParams = {}, options?: RequestOptions): Promise<Schemas.ReportingExportJobListing> {
    return this.http.request<Schemas.ReportingExportJobListing>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/reporting/exports",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Generate a view export request
   *
   * This API creates a reporting export but the desired way to export analytics data is to use the analytics query APIs instead
   *
   * `POST /api/v2/analytics/reporting/exports`
   * OAuth Scopes: analytics
   * Permissions (ALL): analytics:dataExport:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-reporting-exports
   */
  async postAnalyticsReportingExports(params: Analytics_postAnalyticsReportingExportsParams, options?: RequestOptions): Promise<Schemas.ReportingExportJobResponse> {
    return this.http.request<Schemas.ReportingExportJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/reporting/exports",
      body: params.body,
    });
  }

  /**
   * Get all export metadata
   *
   * `GET /api/v2/analytics/reporting/exports/metadata`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ALL): analytics:dataExport:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-exports-metadata
   */
  async getAnalyticsReportingExportsMetadata(options?: RequestOptions): Promise<Schemas.ReportingExportMetadataJobListing> {
    return this.http.request<Schemas.ReportingExportMetadataJobListing>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/reporting/exports/metadata",
    });
  }

  /**
   * Get AnalyticsReportingSettings for an organization
   *
   * `GET /api/v2/analytics/reporting/settings`
   * OAuth Scopes: analytics, analytics:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-settings
   */
  async getAnalyticsReportingSettings(options?: RequestOptions): Promise<Schemas.AnalyticsReportingSettings> {
    return this.http.request<Schemas.AnalyticsReportingSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/reporting/settings",
    });
  }

  /**
   * Patch AnalyticsReportingSettings values for an organization
   *
   * `PATCH /api/v2/analytics/reporting/settings`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:reportingSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-analytics-reporting-settings
   */
  async patchAnalyticsReportingSettings(params: Analytics_patchAnalyticsReportingSettingsParams, options?: RequestOptions): Promise<Schemas.AnalyticsReportingSettings> {
    return this.http.request<Schemas.AnalyticsReportingSettings>({
      ...options,
      method: "PATCH",
      path: "/api/v2/analytics/reporting/settings",
      body: params.body,
    });
  }

  /**
   * Bulk soft delete dashboard configurations
   *
   * `POST /api/v2/analytics/reporting/settings/dashboards/bulk/remove`
   * OAuth Scopes: analytics
   * Permissions (ALL): analytics:dashboardConfigurations:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-reporting-settings-dashboards-bulk-remove
   */
  async postAnalyticsReportingSettingsDashboardsBulkRemove(params: Analytics_postAnalyticsReportingSettingsDashboardsBulkRemoveParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/reporting/settings/dashboards/bulk/remove",
      body: params.body,
    });
  }

  /**
   * Get list of dashboard configurations
   *
   * `GET /api/v2/analytics/reporting/settings/dashboards/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ALL): analytics:dashboardConfigurations:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-settings-dashboards-query
   */
  async getAnalyticsReportingSettingsDashboardsQuery(params: Analytics_getAnalyticsReportingSettingsDashboardsQueryParams, options?: RequestOptions): Promise<Schemas.DashboardConfigurationListing> {
    return this.http.request<Schemas.DashboardConfigurationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/reporting/settings/dashboards/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query dashboard configurations
   *
   * `POST /api/v2/analytics/reporting/settings/dashboards/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ALL): analytics:dashboardConfigurations:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-reporting-settings-dashboards-query
   */
  async postAnalyticsReportingSettingsDashboardsQuery(params: Analytics_postAnalyticsReportingSettingsDashboardsQueryParams, options?: RequestOptions): Promise<Schemas.DashboardConfigurationListing> {
    return this.http.request<Schemas.DashboardConfigurationListing>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/reporting/settings/dashboards/query",
      body: params.body,
    });
  }

  /**
   * Get list of dashboards for an user
   *
   * `GET /api/v2/analytics/reporting/settings/users/{userId}/dashboards`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ALL): analytics:dashboardConfigurations:viewPrivate
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-settings-users--userId--dashboards
   */
  async getAnalyticsReportingSettingsUserDashboards(params: Analytics_getAnalyticsReportingSettingsUserDashboardsParams, options?: RequestOptions): Promise<Schemas.DashboardConfigurationListing> {
    return this.http.request<Schemas.DashboardConfigurationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/reporting/settings/users/{userId}/dashboards",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for resolution aggregates asynchronously
   *
   * `POST /api/v2/analytics/resolutions/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:resolutionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-resolutions-aggregates-jobs
   */
  async postAnalyticsResolutionsAggregatesJobs(params: Analytics_postAnalyticsResolutionsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/resolutions/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for resolution aggregates
   *
   * `GET /api/v2/analytics/resolutions/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:resolutionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-resolutions-aggregates-jobs--jobId-
   */
  async getAnalyticsResolutionsAggregatesJob(params: Analytics_getAnalyticsResolutionsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/resolutions/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for resolution aggregates
   *
   * `DELETE /api/v2/analytics/resolutions/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:resolutionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-resolutions-aggregates-jobs--jobId-
   */
  async deleteAnalyticsResolutionsAggregatesJob(params: Analytics_deleteAnalyticsResolutionsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/resolutions/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/resolutions/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:resolutionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-resolutions-aggregates-jobs--jobId--results
   */
  async getAnalyticsResolutionsAggregatesJobResults(params: Analytics_getAnalyticsResolutionsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.ResolutionAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.ResolutionAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/resolutions/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for resolution aggregates
   *
   * `POST /api/v2/analytics/resolutions/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:resolutionAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-resolutions-aggregates-query
   */
  async postAnalyticsResolutionsAggregatesQuery(params: Analytics_postAnalyticsResolutionsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.ResolutionAggregateQueryResponse> {
    return this.http.request<Schemas.ResolutionAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/resolutions/aggregates/query",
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
  async postAnalyticsRoutingActivityQuery(params: Analytics_postAnalyticsRoutingActivityQueryParams, options?: RequestOptions): Promise<Schemas.RoutingActivityResponse> {
    return this.http.request<Schemas.RoutingActivityResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/routing/activity/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query for summary aggregates asynchronously
   *
   * `POST /api/v2/analytics/summaries/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:summaryAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-summaries-aggregates-jobs
   */
  async postAnalyticsSummariesAggregatesJobs(params: Analytics_postAnalyticsSummariesAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/summaries/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for summary aggregates
   *
   * `GET /api/v2/analytics/summaries/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:summaryAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-summaries-aggregates-jobs--jobId-
   */
  async getAnalyticsSummariesAggregatesJob(params: Analytics_getAnalyticsSummariesAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/summaries/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for summary aggregates
   *
   * `DELETE /api/v2/analytics/summaries/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:summaryAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-summaries-aggregates-jobs--jobId-
   */
  async deleteAnalyticsSummariesAggregatesJob(params: Analytics_deleteAnalyticsSummariesAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/summaries/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/summaries/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:summaryAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-summaries-aggregates-jobs--jobId--results
   */
  async getAnalyticsSummariesAggregatesJobResults(params: Analytics_getAnalyticsSummariesAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.SummaryAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.SummaryAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/summaries/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for summary aggregates
   *
   * `POST /api/v2/analytics/summaries/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:summaryAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-summaries-aggregates-query
   */
  async postAnalyticsSummariesAggregatesQuery(params: Analytics_postAnalyticsSummariesAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.SummaryAggregateQueryResponse> {
    return this.http.request<Schemas.SummaryAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/summaries/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for survey aggregates asynchronously
   *
   * `POST /api/v2/analytics/surveys/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:surveyAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-surveys-aggregates-jobs
   */
  async postAnalyticsSurveysAggregatesJobs(params: Analytics_postAnalyticsSurveysAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/surveys/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for survey aggregates
   *
   * `GET /api/v2/analytics/surveys/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:surveyAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-surveys-aggregates-jobs--jobId-
   */
  async getAnalyticsSurveysAggregatesJob(params: Analytics_getAnalyticsSurveysAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/surveys/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for survey aggregates
   *
   * `DELETE /api/v2/analytics/surveys/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:surveyAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-surveys-aggregates-jobs--jobId-
   */
  async deleteAnalyticsSurveysAggregatesJob(params: Analytics_deleteAnalyticsSurveysAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/surveys/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/surveys/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:surveyAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-surveys-aggregates-jobs--jobId--results
   */
  async getAnalyticsSurveysAggregatesJobResults(params: Analytics_getAnalyticsSurveysAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.SurveyAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.SurveyAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/surveys/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for survey aggregates
   *
   * `POST /api/v2/analytics/surveys/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:surveyAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-surveys-aggregates-query
   */
  async postAnalyticsSurveysAggregatesQuery(params: Analytics_postAnalyticsSurveysAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.SurveyAggregateQueryResponse> {
    return this.http.request<Schemas.SurveyAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/surveys/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for task management aggregates asynchronously
   *
   * `POST /api/v2/analytics/taskmanagement/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:taskManagementAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-taskmanagement-aggregates-jobs
   */
  async postAnalyticsTaskmanagementAggregatesJobs(params: Analytics_postAnalyticsTaskmanagementAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/taskmanagement/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for task management aggregates
   *
   * `GET /api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:taskManagementAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-taskmanagement-aggregates-jobs--jobId-
   */
  async getAnalyticsTaskmanagementAggregatesJob(params: Analytics_getAnalyticsTaskmanagementAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for task management aggregates
   *
   * `DELETE /api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:taskManagementAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-taskmanagement-aggregates-jobs--jobId-
   */
  async deleteAnalyticsTaskmanagementAggregatesJob(params: Analytics_deleteAnalyticsTaskmanagementAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async task management query
   *
   * `GET /api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:taskManagementAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-taskmanagement-aggregates-jobs--jobId--results
   */
  async getAnalyticsTaskmanagementAggregatesJobResults(params: Analytics_getAnalyticsTaskmanagementAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.TaskManagementAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.TaskManagementAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for task management aggregates
   *
   * `POST /api/v2/analytics/taskmanagement/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:taskManagementAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-taskmanagement-aggregates-query
   */
  async postAnalyticsTaskmanagementAggregatesQuery(params: Analytics_postAnalyticsTaskmanagementAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.TaskManagementAggregateQueryResponse> {
    return this.http.request<Schemas.TaskManagementAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/taskmanagement/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for task management observations
   *
   * `POST /api/v2/analytics/taskmanagement/metrics/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ALL): analytics:taskManagementObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-taskmanagement-metrics-query
   */
  async postAnalyticsTaskmanagementMetricsQuery(params: Analytics_postAnalyticsTaskmanagementMetricsQueryParams, options?: RequestOptions): Promise<Schemas.TaskManagementObservationQueryResponse> {
    return this.http.request<Schemas.TaskManagementObservationQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/taskmanagement/metrics/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query for team activity observations
   *
   * `POST /api/v2/analytics/teams/activity/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:teamObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-teams-activity-query
   */
  async postAnalyticsTeamsActivityQuery(params: Analytics_postAnalyticsTeamsActivityQueryParams, options?: RequestOptions): Promise<Schemas.TeamActivityResponse> {
    return this.http.request<Schemas.TeamActivityResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/teams/activity/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query for transcript aggregates asynchronously
   *
   * `POST /api/v2/analytics/transcripts/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-transcripts-aggregates-jobs
   */
  async postAnalyticsTranscriptsAggregatesJobs(params: Analytics_postAnalyticsTranscriptsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/transcripts/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for transcript aggregates
   *
   * `GET /api/v2/analytics/transcripts/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-transcripts-aggregates-jobs--jobId-
   */
  async getAnalyticsTranscriptsAggregatesJob(params: Analytics_getAnalyticsTranscriptsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/transcripts/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for transcript aggregates
   *
   * `DELETE /api/v2/analytics/transcripts/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-transcripts-aggregates-jobs--jobId-
   */
  async deleteAnalyticsTranscriptsAggregatesJob(params: Analytics_deleteAnalyticsTranscriptsAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/transcripts/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/transcripts/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-transcripts-aggregates-jobs--jobId--results
   */
  async getAnalyticsTranscriptsAggregatesJobResults(params: Analytics_getAnalyticsTranscriptsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.TranscriptAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.TranscriptAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/transcripts/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for transcript aggregates
   *
   * `POST /api/v2/analytics/transcripts/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-transcripts-aggregates-query
   */
  async postAnalyticsTranscriptsAggregatesQuery(params: Analytics_postAnalyticsTranscriptsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.TranscriptAggregateQueryResponse> {
    return this.http.request<Schemas.TranscriptAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/transcripts/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for user activity observations
   *
   * `POST /api/v2/analytics/users/activity/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-activity-query
   */
  async postAnalyticsUsersActivityQuery(params: Analytics_postAnalyticsUsersActivityQueryParams, options?: RequestOptions): Promise<Schemas.UserActivityResponse> {
    return this.http.request<Schemas.UserActivityResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/users/activity/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query for user aggregates asynchronously
   *
   * `POST /api/v2/analytics/users/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-aggregates-jobs
   */
  async postAnalyticsUsersAggregatesJobs(params: Analytics_postAnalyticsUsersAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/users/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for user aggregates
   *
   * `GET /api/v2/analytics/users/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-aggregates-jobs--jobId-
   */
  async getAnalyticsUsersAggregatesJob(params: Analytics_getAnalyticsUsersAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/users/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request for user aggregates
   *
   * `DELETE /api/v2/analytics/users/aggregates/jobs/{jobId}`
   * OAuth Scopes: analytics
   * Permissions (ANY): analytics:userAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-users-aggregates-jobs--jobId-
   */
  async deleteAnalyticsUsersAggregatesJob(params: Analytics_deleteAnalyticsUsersAggregatesJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/users/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async aggregates query
   *
   * `GET /api/v2/analytics/users/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-aggregates-jobs--jobId--results
   */
  async getAnalyticsUsersAggregatesJobResults(params: Analytics_getAnalyticsUsersAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.UserAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.UserAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/users/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for user aggregates
   *
   * `POST /api/v2/analytics/users/aggregates/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-aggregates-query
   */
  async postAnalyticsUsersAggregatesQuery(params: Analytics_postAnalyticsUsersAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.UserAggregateQueryResponse> {
    return this.http.request<Schemas.UserAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/users/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Query for user details asynchronously
   *
   * `POST /api/v2/analytics/users/details/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-details-jobs
   */
  async postAnalyticsUsersDetailsJobs(params: Analytics_postAnalyticsUsersDetailsJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/users/details/jobs",
      body: params.body,
    });
  }

  /**
   * Lookup the datalake availability date and time
   *
   * `GET /api/v2/analytics/users/details/jobs/availability`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs-availability
   */
  async getAnalyticsUsersDetailsJobsAvailability(options?: RequestOptions): Promise<Schemas.DataAvailabilityResponse> {
    return this.http.request<Schemas.DataAvailabilityResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/users/details/jobs/availability",
    });
  }

  /**
   * Get status for async query for user details
   *
   * `GET /api/v2/analytics/users/details/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs--jobId-
   */
  async getAnalyticsUsersDetailsJob(params: Analytics_getAnalyticsUsersDetailsJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/users/details/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete/cancel an async request
   *
   * `DELETE /api/v2/analytics/users/details/jobs/{jobId}`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-users-details-jobs--jobId-
   */
  async deleteAnalyticsUsersDetailsJob(params: Analytics_deleteAnalyticsUsersDetailsJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/analytics/users/details/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async query
   *
   * `GET /api/v2/analytics/users/details/jobs/{jobId}/results`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs--jobId--results
   */
  async getAnalyticsUsersDetailsJobResults(params: Analytics_getAnalyticsUsersDetailsJobResultsParams, options?: RequestOptions): Promise<Schemas.AnalyticsUserDetailsAsyncQueryResponse> {
    return this.http.request<Schemas.AnalyticsUserDetailsAsyncQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/analytics/users/details/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for user details
   *
   * `POST /api/v2/analytics/users/details/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-details-query
   */
  async postAnalyticsUsersDetailsQuery(params: Analytics_postAnalyticsUsersDetailsQueryParams, options?: RequestOptions): Promise<Schemas.AnalyticsUserDetailsQueryResponse> {
    return this.http.request<Schemas.AnalyticsUserDetailsQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/users/details/query",
      body: params.body,
    });
  }

  /**
   * Query for user observations
   *
   * `POST /api/v2/analytics/users/observations/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:userObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-observations-query
   */
  async postAnalyticsUsersObservationsQuery(params: Analytics_postAnalyticsUsersObservationsQueryParams, options?: RequestOptions): Promise<Schemas.UserObservationQueryResponse> {
    return this.http.request<Schemas.UserObservationQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/users/observations/query",
      body: params.body,
    });
  }

}
