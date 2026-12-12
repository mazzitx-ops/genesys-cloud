/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Quality (quality)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Quality_postAnalyticsEvaluationsAggregatesJobsParams {
  /** query */
  body: Schemas.EvaluationAsyncAggregationQuery;
}

export interface Quality_getAnalyticsEvaluationsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Quality_deleteAnalyticsEvaluationsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Quality_getAnalyticsEvaluationsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Quality_postAnalyticsEvaluationsAggregatesQueryParams {
  /** query */
  body: Schemas.EvaluationAggregationQuery;
}

export interface Quality_postAnalyticsSurveysAggregatesJobsParams {
  /** query */
  body: Schemas.SurveyAsyncAggregationQuery;
}

export interface Quality_getAnalyticsSurveysAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Quality_deleteAnalyticsSurveysAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Quality_getAnalyticsSurveysAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Quality_postAnalyticsSurveysAggregatesQueryParams {
  /** query */
  body: Schemas.SurveyAggregationQuery;
}

export interface Quality_getQualityAgentsActivityParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** Start time of agent activity based on assigned date. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    startTime?: string;
    /** End time of agent activity based on assigned date. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    endTime?: string;
    /** user id of agent requested */
    agentUserId?: string[];
    /** user id of the evaluator */
    evaluatorUserId?: string;
    /** name */
    name?: string;
    /** group id */
    group?: string;
    /** team id of agents requested */
    agentTeamId?: string;
    /** shared id between form versions */
    formContextId?: string;
    /**
     * 'Legacy' fetches active and inactive users when evaluatorUserId or no user filters are supplied; otherwise fetches active users.
     * 'Any' fetches users of 'active', 'inactive' and 'deleted' states.
     */
    userState?: "Any" | "Legacy";
  };
}

export interface Quality_getQualityCalibrationsParams {
  query: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** conversation id */
    conversationId?: string;
    /** Beginning of the calibration query. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    startTime?: string;
    /** end of the calibration query. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    endTime?: string;
    /** user id of calibrator */
    calibratorId: string;
  };
}

export interface Quality_postQualityCalibrationsParams {
  /** calibration */
  body: Schemas.CalibrationCreate;
  query?: {
    /** calibratorId */
    expand?: string;
  };
}

export interface Quality_getQualityCalibrationParams {
  /** Calibration ID */
  calibrationId: string;
  query?: {
    /** calibratorId */
    calibratorId?: string;
    /** conversationId */
    conversationId?: string;
  };
}

export interface Quality_putQualityCalibrationParams {
  /** Calibration ID */
  calibrationId: string;
  /** Calibration */
  body: Schemas.Calibration;
}

export interface Quality_deleteQualityCalibrationParams {
  /** Calibration ID */
  calibrationId: string;
  query: {
    /** calibratorId */
    calibratorId: string;
  };
}

export interface Quality_postQualityConversationsAuditsQueryParams {
  /** query */
  body: Schemas.QMAuditQueryRequest;
}

export interface Quality_getQualityConversationsAuditsQueryTransactionIdParams {
  /** Transaction ID */
  transactionId: string;
}

export interface Quality_getQualityConversationsAuditsQueryTransactionIdResultsParams {
  /** Transaction ID */
  transactionId: string;
  query?: {
    /** Indicates where to resume query results (not required for first page) */
    cursor?: string;
    /** Page size */
    pageSize?: number;
    /** Which fields, if any, to expand */
    expand?: "user"[];
  };
}

export interface Quality_postQualityConversationEvaluationsParams {
  /** conversationId */
  conversationId: string;
  /** evaluation */
  body: Schemas.EvaluationCreateBody;
  query?: {
    /** evaluatorId */
    expand?: string;
  };
  headers?: {
    /** Idempotency key for request deduplication */
    "Idempotency-Key"?: string;
  };
}

export interface Quality_getQualityConversationEvaluationParams {
  /** conversationId */
  conversationId: string;
  /** evaluationId */
  evaluationId: string;
  query?: {
    /** agent, assignee, evaluator, evaluationForm */
    expand?: string;
  };
}

export interface Quality_putQualityConversationEvaluationParams {
  /** conversationId */
  conversationId: string;
  /** evaluationId */
  evaluationId: string;
  /** evaluation */
  body: Schemas.Evaluation;
  query?: {
    /** evaluatorId, evaluationForm, assignee, evaluator */
    expand?: string;
  };
}

export interface Quality_deleteQualityConversationEvaluationParams {
  /** conversationId */
  conversationId: string;
  /** evaluationId */
  evaluationId: string;
  query?: {
    /** evaluatorId, evaluationForm */
    expand?: string;
  };
}

export interface Quality_getQualityConversationSurveysParams {
  /** conversationId */
  conversationId: string;
}

export interface Quality_postQualityEvaluationsAggregatesQueryMeParams {
  /** query */
  body: Schemas.EvaluationAggregationQueryMe;
}

export interface Quality_getQualityEvaluationsQueryParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested by expand list */
    expand?: string[];
    /** Previous page token */
    previousPage?: string;
    /** conversationId specified */
    conversationId?: string;
    /** user id of the agent */
    agentUserId?: string;
    /** team id of the agent */
    agentTeamId?: string;
    /** evaluator user id */
    evaluatorUserId?: string;
    /** assignee user id */
    assigneeUserId?: string;
    /** queue id */
    queueId?: string;
    /** start time of the evaluation query */
    startTime?: string;
    /** end time of the evaluation query */
    endTime?: string;
    /** shared id between form versions */
    formContextId?: string;
    evaluationState?: string[];
    /** the evaluation has been released */
    isReleased?: boolean;
    /** agent has the evaluation */
    agentHasRead?: boolean;
    /** get the total scores for evaluations. NOTE: The answers will only be populated if this parameter is set to true in the request. */
    expandAnswerTotalScores?: boolean;
    /** the maximum number of results to return */
    maximum?: number;
    /** NOTE: Does not work when conversationId is supplied. */
    sortOrder?: string;
    /** Allow returning an agent or evaluator user with a 'delete' status. Defaults to false. */
    includeDeletedUsers?: boolean;
  };
}

export interface Quality_postQualityEvaluationsScoringParams {
  /** evaluationAndScoringSet */
  body: Schemas.EvaluationFormAndScoringSet;
}

export interface Quality_postQualityEvaluationsSearchParams {
  /** Evaluation search request */
  body: Schemas.EvaluationSearchRequestDTO;
}

export interface Quality_getQualityEvaluatorsActivityParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** The start time specified. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    startTime?: string;
    /** The end time specified. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    endTime?: string;
    /** Evaluator name */
    name?: string;
    /** permission strings */
    permission?: string[];
    /** group id */
    group?: string;
    /** team id of agents to be considered */
    agentTeamId?: string;
  };
}

export interface Quality_getQualityFormsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** If 'expand=publishHistory', then each unpublished evaluation form includes a listing of its published versions */
    expand?: "publishHistory";
    /** Name */
    name?: string;
    /** Order to sort results, either asc or desc */
    sortOrder?: string;
    /** Return only forms of this type. */
    evaluationFormType?: "Traditional" | "Automated";
  };
}

export interface Quality_postQualityFormsParams {
  /** Evaluation form */
  body: Schemas.EvaluationForm;
}

export interface Quality_getQualityFormsEvaluationsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** If 'expand=publishHistory', then each unpublished evaluation form includes a listing of its published versions */
    expand?: "publishHistory";
    /** Name */
    name?: string;
    /** Order to sort results, either asc or desc */
    sortOrder?: string;
    /** Return only forms of this type. */
    evaluationFormType?: "Traditional" | "Automated";
  };
}

export interface Quality_postQualityFormsEvaluationsParams {
  /** Evaluation form */
  body: Schemas.EvaluationForm;
}

export interface Quality_getQualityFormsEvaluationsBulkParams {
  query: {
    /** A comma-delimited list of valid evaluation form ids. The maximum number of ids allowed in this list is 100 */
    id: string[];
    /** Whether to include the name of the form's most recently published version */
    includeLatestVersionFormName?: boolean;
  };
}

export interface Quality_getQualityFormsEvaluationsBulkContextsParams {
  query: {
    /** A comma-delimited list of valid evaluation form context ids */
    contextId: string[];
  };
}

export interface Quality_getQualityFormsEvaluationParams {
  /** Form ID */
  formId: string;
}

export interface Quality_putQualityFormsEvaluationParams {
  /** Form ID */
  formId: string;
  /** Evaluation form */
  body: Schemas.EvaluationForm;
}

export interface Quality_deleteQualityFormsEvaluationParams {
  /** Form ID */
  formId: string;
}

export interface Quality_putQualityFormsEvaluationAiscoringSettingsParams {
  /** Form ID */
  formId: string;
  /** AI Scoring Settings */
  body: Schemas.AiScoringSettings;
}

export interface Quality_getQualityFormsEvaluationVersionsParams {
  /** Form ID */
  formId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort order */
    sortOrder?: string;
  };
}

export interface Quality_getQualityFormsSurveysParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** If 'expand=publishHistory', then each unpublished evaluation form includes a listing of its published versions */
    expand?: "publishHistory";
    /** Name */
    name?: string;
    /** Order to sort results, either asc or desc */
    sortOrder?: string;
  };
}

export interface Quality_postQualityFormsSurveysParams {
  /** Survey form */
  body: Schemas.SurveyForm;
}

export interface Quality_getQualityFormsSurveysBulkParams {
  query: {
    /** A comma-delimited list of valid survey form ids */
    id: string[];
  };
}

export interface Quality_getQualityFormsSurveysBulkContextsParams {
  query: {
    /** A comma-delimited list of valid survey form context ids. The maximum number of ids allowed in this list is 100. */
    contextId: string[];
    /** If true, the latest published version will be included. If false, only the unpublished version will be included. */
    published?: boolean;
  };
}

export interface Quality_getQualityFormsSurveyParams {
  /** Form ID */
  formId: string;
}

export interface Quality_putQualityFormsSurveyParams {
  /** Form ID */
  formId: string;
  /** Survey form */
  body: Schemas.SurveyForm;
}

export interface Quality_patchQualityFormsSurveyParams {
  /** Form ID */
  formId: string;
  /** Survey form */
  body: Schemas.SurveyForm;
}

export interface Quality_deleteQualityFormsSurveyParams {
  /** Form ID */
  formId: string;
}

export interface Quality_getQualityFormsSurveyVersionsParams {
  /** Form ID */
  formId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Quality_getQualityFormParams {
  /** Form ID */
  formId: string;
}

export interface Quality_putQualityFormParams {
  /** Form ID */
  formId: string;
  /** Evaluation form */
  body: Schemas.EvaluationForm;
}

export interface Quality_deleteQualityFormParams {
  /** Form ID */
  formId: string;
}

export interface Quality_getQualityFormVersionsParams {
  /** Form ID */
  formId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort order */
    sortOrder?: string;
  };
}

export interface Quality_getQualityProgramAgentscoringrulesParams {
  /** Program ID from Speech and Text Analytics */
  programId: string;
}

export interface Quality_postQualityProgramAgentscoringrulesParams {
  /** Program ID from Speech and Text Analytics */
  programId: string;
  /** Agent Scoring Rule */
  body: Schemas.AgentScoringRule;
}

export interface Quality_getQualityProgramAgentscoringruleParams {
  /** Program ID from Speech and Text Analytics */
  programId: string;
  /** Agent Scoring Rule ID */
  ruleId: string;
}

export interface Quality_putQualityProgramAgentscoringruleParams {
  /** Program ID from Speech and Text Analytics */
  programId: string;
  /** Agent Scoring Rule ID */
  ruleId: string;
  /** Agent Scoring Rule */
  body: Schemas.AgentScoringRule;
}

export interface Quality_deleteQualityProgramAgentscoringruleParams {
  /** Program ID from Speech and Text Analytics */
  programId: string;
  /** Agent Scoring Rule ID */
  ruleId: string;
}

export interface Quality_getQualityPublishedformsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Name */
    name?: string;
    /** onlyLatestPerContext */
    onlyLatestPerContext?: boolean;
    /** Return only forms of this type. */
    evaluationFormType?: "Traditional" | "Automated";
  };
}

export interface Quality_postQualityPublishedformsParams {
  /** Publish request containing id of form to publish */
  body: Schemas.PublishForm;
}

export interface Quality_getQualityPublishedformsEvaluationsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Name */
    name?: string;
    /** onlyLatestPerContext */
    onlyLatestPerContext?: boolean;
    /** Return only forms of this type. */
    evaluationFormType?: "Traditional" | "Automated";
  };
}

export interface Quality_postQualityPublishedformsEvaluationsParams {
  /** Publish request containing id of form to publish */
  body: Schemas.PublishForm;
}

export interface Quality_getQualityPublishedformsEvaluationsDivisionviewsParams {
  query: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Name */
    name?: string;
    /** Return only forms of this type. */
    evaluationFormType?: "Traditional" | "Automated";
    /** divisionId */
    divisionId?: string;
    /** A comma-delimited list of valid, published evaluation form ids */
    id: string[];
  };
}

export interface Quality_getQualityPublishedformsEvaluationsDivisionviewParams {
  /** Evaluation Form ID */
  evaluationFormId: string;
}

export interface Quality_getQualityPublishedformsEvaluationParams {
  /** Form ID */
  formId: string;
}

export interface Quality_getQualityPublishedformsSurveysParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Name */
    name?: string;
    /** onlyLatestEnabledPerContext */
    onlyLatestEnabledPerContext?: boolean;
  };
}

export interface Quality_postQualityPublishedformsSurveysParams {
  /** Survey form */
  body: Schemas.PublishForm;
}

export interface Quality_getQualityPublishedformsSurveysDivisionviewsParams {
  query: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Name */
    name?: string;
    /** divisionId */
    divisionId?: string;
    /** A comma-delimited list of valid, published evaluation form ids */
    id: string[];
  };
}

export interface Quality_getQualityPublishedformsSurveysDivisionviewParams {
  /** Survey Form ID */
  surveyFormId: string;
}

export interface Quality_getQualityPublishedformsSurveyParams {
  /** Form ID */
  formId: string;
}

export interface Quality_getQualityPublishedformParams {
  /** Form ID */
  formId: string;
}

export interface Quality_postQualitySurveysParams {
  /** Survey creation request */
  body: Schemas.CreateSurveyRequest;
}

export interface Quality_getQualitySurveysScorableParams {
  query: {
    /** customerSurveyUrl */
    customerSurveyUrl: string;
  };
}

export interface Quality_putQualitySurveysScorableParams {
  /** survey */
  body: Schemas.ScorableSurvey;
  query: {
    /** customerSurveyUrl */
    customerSurveyUrl: string;
  };
}

export interface Quality_postQualitySurveysScoringParams {
  /** surveyAndScoringSet */
  body: Schemas.SurveyFormAndScoringSet;
}

export interface Quality_getQualitySurveyParams {
  /** surveyId */
  surveyId: string;
}

/**
 * Quality API (76 operations).
 * Evaluations, calibrations
 * @see https://developer.genesys.cloud/useragentman/quality/
 */
export class QualityApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Query for evaluation aggregates asynchronously
   *
   * `POST /api/v2/analytics/evaluations/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:evaluationAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-evaluations-aggregates-jobs
   */
  async postAnalyticsEvaluationsAggregatesJobs(params: Quality_postAnalyticsEvaluationsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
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
  async getAnalyticsEvaluationsAggregatesJob(params: Quality_getAnalyticsEvaluationsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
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
  async deleteAnalyticsEvaluationsAggregatesJob(params: Quality_deleteAnalyticsEvaluationsAggregatesJobParams, options?: RequestOptions): Promise<void> {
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
  async getAnalyticsEvaluationsAggregatesJobResults(params: Quality_getAnalyticsEvaluationsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.EvaluationAsyncAggregateQueryResponse> {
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
  async postAnalyticsEvaluationsAggregatesQuery(params: Quality_postAnalyticsEvaluationsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.EvaluationAggregateQueryResponse> {
    return this.http.request<Schemas.EvaluationAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/evaluations/aggregates/query",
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
  async postAnalyticsSurveysAggregatesJobs(params: Quality_postAnalyticsSurveysAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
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
  async getAnalyticsSurveysAggregatesJob(params: Quality_getAnalyticsSurveysAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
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
  async deleteAnalyticsSurveysAggregatesJob(params: Quality_deleteAnalyticsSurveysAggregatesJobParams, options?: RequestOptions): Promise<void> {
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
  async getAnalyticsSurveysAggregatesJobResults(params: Quality_getAnalyticsSurveysAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.SurveyAsyncAggregateQueryResponse> {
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
  async postAnalyticsSurveysAggregatesQuery(params: Quality_postAnalyticsSurveysAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.SurveyAggregateQueryResponse> {
    return this.http.request<Schemas.SurveyAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/surveys/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Gets a list of Agent Activities
   *
   * Each item on the list shows one agent's evaluation activity comprised of the number of evaluations and the highest, average, and lowest standard and critical scores, as well as a sub list showing the number and average score of evaluations for each evaluator for that agent.  evaluatorUserId, startTime, and endTime are all filtering criteria. If specified, the only evaluations used to compile the agent activity response will be ones that match the filtering criteria. agentUserId, name, group, and agentTeamId are all agent selection criteria. criteria.  If one or more agent selection criteria are specified, then the returned activity will include users that match the criteria even if those users did not have any agent activity or evaluations that do not match any filtering criteria.  If no agent selection criteria are specified but an evaluatorUserId is, then the returned activity will be only for those agents that had evaluations where the evaluator is the evaluatorUserId.  If no agent selection criteria are specified and no evaluatorUserId is specified, then the returned activity will be for all users
   *
   * `GET /api/v2/quality/agents/activity`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-agents-activity
   */
  async getQualityAgentsActivity(params: Quality_getQualityAgentsActivityParams = {}, options?: RequestOptions): Promise<Schemas.AgentActivityEntityListing> {
    return this.http.request<Schemas.AgentActivityEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/agents/activity",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", agentUserId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get the list of calibrations
   *
   * NOTE: The count for total and pageCount might not be accurate when querying for a large number of calibrations. nextUri, if present, will indicate that there are more calibrations to fetch.
   *
   * `GET /api/v2/quality/calibrations`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:calibration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-calibrations
   */
  async getQualityCalibrations(params: Quality_getQualityCalibrationsParams, options?: RequestOptions): Promise<Schemas.CalibrationEntityListing> {
    return this.http.request<Schemas.CalibrationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/calibrations",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a calibration
   *
   * `POST /api/v2/quality/calibrations`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:calibration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-calibrations
   */
  async postQualityCalibrations(params: Quality_postQualityCalibrationsParams, options?: RequestOptions): Promise<Schemas.Calibration> {
    return this.http.request<Schemas.Calibration>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/calibrations",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get a calibration by id.  Requires either calibrator id or conversation id
   *
   * `GET /api/v2/quality/calibrations/{calibrationId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:calibration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-calibrations--calibrationId-
   */
  async getQualityCalibration(params: Quality_getQualityCalibrationParams, options?: RequestOptions): Promise<Schemas.Calibration> {
    return this.http.request<Schemas.Calibration>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/calibrations/{calibrationId}",
      pathParams: { calibrationId: params.calibrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a calibration to the specified calibration via PUT.  Editable fields include: evaluators, expertEvaluator, and scoringIndex
   *
   * `PUT /api/v2/quality/calibrations/{calibrationId}`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:calibration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-calibrations--calibrationId-
   */
  async putQualityCalibration(params: Quality_putQualityCalibrationParams, options?: RequestOptions): Promise<Schemas.Calibration> {
    return this.http.request<Schemas.Calibration>({
      ...options,
      method: "PUT",
      path: "/api/v2/quality/calibrations/{calibrationId}",
      pathParams: { calibrationId: params.calibrationId },
      body: params.body,
    });
  }

  /**
   * Delete a calibration by id.
   *
   * `DELETE /api/v2/quality/calibrations/{calibrationId}`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:calibration:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-calibrations--calibrationId-
   */
  async deleteQualityCalibration(params: Quality_deleteQualityCalibrationParams, options?: RequestOptions): Promise<Schemas.Calibration> {
    return this.http.request<Schemas.Calibration>({
      ...options,
      method: "DELETE",
      path: "/api/v2/quality/calibrations/{calibrationId}",
      pathParams: { calibrationId: params.calibrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create audit query execution
   *
   * `POST /api/v2/quality/conversations/audits/query`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ALL): audits:interactionDetails:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-conversations-audits-query
   */
  async postQualityConversationsAuditsQuery(params: Quality_postQualityConversationsAuditsQueryParams, options?: RequestOptions): Promise<Schemas.QualityAuditQueryExecutionStatusResponse> {
    return this.http.request<Schemas.QualityAuditQueryExecutionStatusResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/conversations/audits/query",
      body: params.body,
    });
  }

  /**
   * Get status of audit query execution
   *
   * `GET /api/v2/quality/conversations/audits/query/{transactionId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ALL): audits:interactionDetails:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-conversations-audits-query--transactionId-
   */
  async getQualityConversationsAuditsQueryTransactionId(params: Quality_getQualityConversationsAuditsQueryTransactionIdParams, options?: RequestOptions): Promise<Schemas.QualityAuditQueryExecutionStatusResponse> {
    return this.http.request<Schemas.QualityAuditQueryExecutionStatusResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/conversations/audits/query/{transactionId}",
      pathParams: { transactionId: params.transactionId },
    });
  }

  /**
   * Get results of audit query
   *
   * `GET /api/v2/quality/conversations/audits/query/{transactionId}/results`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ALL): audits:interactionDetails:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-conversations-audits-query--transactionId--results
   */
  async getQualityConversationsAuditsQueryTransactionIdResults(params: Quality_getQualityConversationsAuditsQueryTransactionIdResultsParams, options?: RequestOptions): Promise<Schemas.QualityAuditQueryExecutionResultsResponse> {
    return this.http.request<Schemas.QualityAuditQueryExecutionResultsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/conversations/audits/query/{transactionId}/results",
      pathParams: { transactionId: params.transactionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create an evaluation
   *
   * `POST /api/v2/quality/conversations/{conversationId}/evaluations`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:evaluation:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-conversations--conversationId--evaluations
   */
  async postQualityConversationEvaluations(params: Quality_postQualityConversationEvaluationsParams, options?: RequestOptions): Promise<Schemas.Evaluation> {
    return this.http.request<Schemas.Evaluation>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/conversations/{conversationId}/evaluations",
      pathParams: { conversationId: params.conversationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Get an evaluation
   *
   * `GET /api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluation:assign, quality:evaluation:release, quality:evaluation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-conversations--conversationId--evaluations--evaluationId-
   */
  async getQualityConversationEvaluation(params: Quality_getQualityConversationEvaluationParams, options?: RequestOptions): Promise<Schemas.EvaluationResponse> {
    return this.http.request<Schemas.EvaluationResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}",
      pathParams: { conversationId: params.conversationId, evaluationId: params.evaluationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update an evaluation
   *
   * The quality:evaluation:edit permission allows modification of most fields, while the quality:evaluation:editScore permission allows an evaluator to change just the question scores, and the quality:evaluation:editAgentSignoff permission allows an agent to change the agent comments and sign off on the evaluation. authorizedActions is not returned for this PUT request, and is only returned for GET requests to this endpoint.
   *
   * `PUT /api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:evaluation:edit, quality:evaluation:editAgentSignoff, quality:evaluation:editScore
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-conversations--conversationId--evaluations--evaluationId-
   */
  async putQualityConversationEvaluation(params: Quality_putQualityConversationEvaluationParams, options?: RequestOptions): Promise<Schemas.EvaluationResponse> {
    return this.http.request<Schemas.EvaluationResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}",
      pathParams: { conversationId: params.conversationId, evaluationId: params.evaluationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Delete an evaluation
   *
   * `DELETE /api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:evaluation:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-conversations--conversationId--evaluations--evaluationId-
   */
  async deleteQualityConversationEvaluation(params: Quality_deleteQualityConversationEvaluationParams, options?: RequestOptions): Promise<Schemas.EvaluationResponse> {
    return this.http.request<Schemas.EvaluationResponse>({
      ...options,
      method: "DELETE",
      path: "/api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}",
      pathParams: { conversationId: params.conversationId, evaluationId: params.evaluationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the surveys for a conversation
   *
   * `GET /api/v2/quality/conversations/{conversationId}/surveys`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:survey:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-conversations--conversationId--surveys
   */
  async getQualityConversationSurveys(params: Quality_getQualityConversationSurveysParams, options?: RequestOptions): Promise<Schemas.Survey[]> {
    return this.http.request<Schemas.Survey[]>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/conversations/{conversationId}/surveys",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Query for evaluation aggregates for the current user
   *
   * `POST /api/v2/quality/evaluations/aggregates/query/me`
   * OAuth Scopes: quality, quality:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-evaluations-aggregates-query-me
   */
  async postQualityEvaluationsAggregatesQueryMe(params: Quality_postQualityEvaluationsAggregatesQueryMeParams, options?: RequestOptions): Promise<Schemas.EvaluationAggregateQueryResponse> {
    return this.http.request<Schemas.EvaluationAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/evaluations/aggregates/query/me",
      body: params.body,
    });
  }

  /**
   * Queries Evaluations and returns a paged list
   *
   * Query params must include one of conversationId, evaluatorUserId, agentUserId or assigneeUserId. When querying by agentUserId (and not conversationId or evaluatorUserId), the results are sorted by release date. Evaluations set to 'Never Release' are omitted in this case. When querying by evaluatorUserId or conversationId (including when combined with agentUserId), the results are sorted by assigned date. NOTE: The count for total and pageCount might not be accurate when querying for a large number of evaluations. nextUri, if present, will indicate that there are more evaluations to fetch. The evaluation entities contained in the response might only contain a subset of all the properties listed below. It is often because a given property's value has not yet been populated or is not applicable in the current state of the evaluation. It might also be because the missing property in the response was not requested by the user.
   *
   * `GET /api/v2/quality/evaluations/query`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-evaluations-query
   */
  async getQualityEvaluationsQuery(params: Quality_getQualityEvaluationsQueryParams = {}, options?: RequestOptions): Promise<Schemas.EvaluationEntityListing> {
    return this.http.request<Schemas.EvaluationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/evaluations/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", evaluationState: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Score evaluation
   *
   * `POST /api/v2/quality/evaluations/scoring`
   * OAuth Scopes: quality
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-evaluations-scoring
   */
  async postQualityEvaluationsScoring(params: Quality_postQualityEvaluationsScoringParams, options?: RequestOptions): Promise<Schemas.EvaluationScoringSet> {
    return this.http.request<Schemas.EvaluationScoringSet>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/evaluations/scoring",
      body: params.body,
    });
  }

  /**
   * Search evaluations based along specified criteria
   *
   * Search Rules:
   * 1. Time Range
   *    - Time Range: Max 3 months (required)
   * 2. Question Group Level Query: Use at least one field containing 'questionGroup' in name + exactly one questionGroupId
   * 3. Question Level Query: Use at least one field containing 'question' in name + exactly one questionId
   * 4. Mixed Queries: questionId alone is sufficient
   * 5. Search Logic:
   *    - Multiple criteria: AND operation
   *    - Multiple values per criterion: OR operation
   *    EXAMPLE: (agentId₁ OR agentId₂) AND (evaluatorId₁ OR evaluatorId₂)
   * 5. Aggregations:
   *    - Omit or set pageSize = 0
   *    - Choose: multiple aggregations OR single aggregation with multiple sub-aggregations
   *    - To aggregate against question fields, one must query by either a questionId OR a single top level TERM questionId aggregation AND query by a single formID or questionGroupId, or list of questionIds
   *    - To aggregate against question group fields, one must query either a questionId/questionGroupId OR a single top level TERM questionGroupId aggregation AND query by a single formID or list of questionGroupIds
   *
   * `POST /api/v2/quality/evaluations/search`
   * OAuth Scopes: quality:readonly, search:readonly
   * Permissions (ANY): quality:evaluation:searchAny
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-evaluations-search
   */
  async postQualityEvaluationsSearch(params: Quality_postQualityEvaluationsSearchParams, options?: RequestOptions): Promise<Schemas.EvaluationSearchResponse> {
    return this.http.request<Schemas.EvaluationSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/evaluations/search",
      body: params.body,
    });
  }

  /**
   * Get an evaluator activity. To ensure optimal performance and prevent timeouts when processing large datasets, startTime and endTime fields are highly recommended for all requests.
   *
   * `GET /api/v2/quality/evaluators/activity`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-evaluators-activity
   */
  async getQualityEvaluatorsActivity(params: Quality_getQualityEvaluatorsActivityParams = {}, options?: RequestOptions): Promise<Schemas.EvaluatorActivityEntityListing> {
    return this.http.request<Schemas.EvaluatorActivityEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/evaluators/activity",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", permission: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get the list of evaluation forms. If you set "expand=publishHistory", then you will be able to get published versions for each corresponding evaluation form.
   *
   * `GET /api/v2/quality/forms`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluationForm:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms
   */
  async getQualityForms(params: Quality_getQualityFormsParams = {}, options?: RequestOptions): Promise<Schemas.EvaluationFormResponseEntityListing> {
    return this.http.request<Schemas.EvaluationFormResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an evaluation form.
   *
   * `POST /api/v2/quality/forms`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:evaluationForm:add
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-forms
   */
  async postQualityForms(params: Quality_postQualityFormsParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponse> {
    return this.http.request<Schemas.EvaluationFormResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/forms",
      body: params.body,
    });
  }

  /**
   * Get the list of evaluation forms
   *
   * By default, "published" field is always returned as false for all evaluation forms. If you set "expand=publishHistory", then you will be able to get published versions for each corresponding evaluation form.
   * In addition, "questionGroups", the detailed information about evaluation form, is not returned. We will enhance this field in a future release.
   *
   * `GET /api/v2/quality/forms/evaluations`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluationForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations
   */
  async getQualityFormsEvaluations(params: Quality_getQualityFormsEvaluationsParams = {}, options?: RequestOptions): Promise<Schemas.EvaluationFormResponseEntityListing> {
    return this.http.request<Schemas.EvaluationFormResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms/evaluations",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an evaluation form.
   *
   * `POST /api/v2/quality/forms/evaluations`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:evaluationForm:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-forms-evaluations
   */
  async postQualityFormsEvaluations(params: Quality_postQualityFormsEvaluationsParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponse> {
    return this.http.request<Schemas.EvaluationFormResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/forms/evaluations",
      body: params.body,
    });
  }

  /**
   * Retrieve a list of evaluation forms by their ids
   *
   * `GET /api/v2/quality/forms/evaluations/bulk`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluationForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations-bulk
   */
  async getQualityFormsEvaluationsBulk(params: Quality_getQualityFormsEvaluationsBulkParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponseEntityListing> {
    return this.http.request<Schemas.EvaluationFormResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms/evaluations/bulk",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Retrieve a list of the latest published evaluation form versions by context ids
   *
   * `GET /api/v2/quality/forms/evaluations/bulk/contexts`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluationForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations-bulk-contexts
   */
  async getQualityFormsEvaluationsBulkContexts(params: Quality_getQualityFormsEvaluationsBulkContextsParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponse[]> {
    return this.http.request<Schemas.EvaluationFormResponse[]>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms/evaluations/bulk/contexts",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { contextId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get an evaluation form
   *
   * `GET /api/v2/quality/forms/evaluations/{formId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluationForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations--formId-
   */
  async getQualityFormsEvaluation(params: Quality_getQualityFormsEvaluationParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponse> {
    return this.http.request<Schemas.EvaluationFormResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms/evaluations/{formId}",
      pathParams: { formId: params.formId },
    });
  }

  /**
   * Update an evaluation form.
   *
   * `PUT /api/v2/quality/forms/evaluations/{formId}`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:evaluationForm:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-forms-evaluations--formId-
   */
  async putQualityFormsEvaluation(params: Quality_putQualityFormsEvaluationParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponse> {
    return this.http.request<Schemas.EvaluationFormResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/quality/forms/evaluations/{formId}",
      pathParams: { formId: params.formId },
      body: params.body,
    });
  }

  /**
   * Delete an evaluation form.
   *
   * `DELETE /api/v2/quality/forms/evaluations/{formId}`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:evaluationForm:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-forms-evaluations--formId-
   */
  async deleteQualityFormsEvaluation(params: Quality_deleteQualityFormsEvaluationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/quality/forms/evaluations/{formId}",
      pathParams: { formId: params.formId },
    });
  }

  /**
   * Update the AI Scoring settings of an evaluation form.
   *
   * `PUT /api/v2/quality/forms/evaluations/{formId}/aiscoring/settings`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:evaluationForm:aiScoringEdit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-forms-evaluations--formId--aiscoring-settings
   */
  async putQualityFormsEvaluationAiscoringSettings(params: Quality_putQualityFormsEvaluationAiscoringSettingsParams, options?: RequestOptions): Promise<Schemas.AiScoringSettings> {
    return this.http.request<Schemas.AiScoringSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/quality/forms/evaluations/{formId}/aiscoring/settings",
      pathParams: { formId: params.formId },
      body: params.body,
    });
  }

  /**
   * Gets all the revisions for a specific evaluation.
   *
   * `GET /api/v2/quality/forms/evaluations/{formId}/versions`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluationForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations--formId--versions
   */
  async getQualityFormsEvaluationVersions(params: Quality_getQualityFormsEvaluationVersionsParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponseEntityListing> {
    return this.http.request<Schemas.EvaluationFormResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms/evaluations/{formId}/versions",
      pathParams: { formId: params.formId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the list of survey forms. If you set "expand=publishHistory", then you will be able to get published versions for each corresponding survey form.
   *
   * `GET /api/v2/quality/forms/surveys`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ALL): quality:surveyForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys
   */
  async getQualityFormsSurveys(params: Quality_getQualityFormsSurveysParams = {}, options?: RequestOptions): Promise<Schemas.SurveyFormEntityListing> {
    return this.http.request<Schemas.SurveyFormEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms/surveys",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a survey form.
   *
   * `POST /api/v2/quality/forms/surveys`
   * OAuth Scopes: quality
   * Permissions (ALL): quality:surveyForm:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-forms-surveys
   */
  async postQualityFormsSurveys(params: Quality_postQualityFormsSurveysParams, options?: RequestOptions): Promise<Schemas.SurveyForm> {
    return this.http.request<Schemas.SurveyForm>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/forms/surveys",
      body: params.body,
    });
  }

  /**
   * Retrieve a list of survey forms by their ids
   *
   * `GET /api/v2/quality/forms/surveys/bulk`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:surveyForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys-bulk
   */
  async getQualityFormsSurveysBulk(params: Quality_getQualityFormsSurveysBulkParams, options?: RequestOptions): Promise<Schemas.SurveyFormEntityListing> {
    return this.http.request<Schemas.SurveyFormEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms/surveys/bulk",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Retrieve a list of the latest form versions by context ids
   *
   * `GET /api/v2/quality/forms/surveys/bulk/contexts`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:surveyForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys-bulk-contexts
   */
  async getQualityFormsSurveysBulkContexts(params: Quality_getQualityFormsSurveysBulkContextsParams, options?: RequestOptions): Promise<Schemas.SurveyForm[]> {
    return this.http.request<Schemas.SurveyForm[]>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms/surveys/bulk/contexts",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { contextId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a survey form
   *
   * `GET /api/v2/quality/forms/surveys/{formId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ALL): quality:surveyForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys--formId-
   */
  async getQualityFormsSurvey(params: Quality_getQualityFormsSurveyParams, options?: RequestOptions): Promise<Schemas.SurveyForm> {
    return this.http.request<Schemas.SurveyForm>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms/surveys/{formId}",
      pathParams: { formId: params.formId },
    });
  }

  /**
   * Update a survey form.
   *
   * `PUT /api/v2/quality/forms/surveys/{formId}`
   * OAuth Scopes: quality
   * Permissions (ALL): quality:surveyForm:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-forms-surveys--formId-
   */
  async putQualityFormsSurvey(params: Quality_putQualityFormsSurveyParams, options?: RequestOptions): Promise<Schemas.SurveyForm> {
    return this.http.request<Schemas.SurveyForm>({
      ...options,
      method: "PUT",
      path: "/api/v2/quality/forms/surveys/{formId}",
      pathParams: { formId: params.formId },
      body: params.body,
    });
  }

  /**
   * Disable a particular version of a survey form and invalidates any invitations that have already been sent to customers using this version of the form.
   *
   * `PATCH /api/v2/quality/forms/surveys/{formId}`
   * OAuth Scopes: quality
   * Permissions (ALL): quality:surveyForm:disable
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-quality-forms-surveys--formId-
   */
  async patchQualityFormsSurvey(params: Quality_patchQualityFormsSurveyParams, options?: RequestOptions): Promise<Schemas.SurveyForm> {
    return this.http.request<Schemas.SurveyForm>({
      ...options,
      method: "PATCH",
      path: "/api/v2/quality/forms/surveys/{formId}",
      pathParams: { formId: params.formId },
      body: params.body,
    });
  }

  /**
   * Delete a survey form.
   *
   * `DELETE /api/v2/quality/forms/surveys/{formId}`
   * OAuth Scopes: quality
   * Permissions (ALL): quality:surveyForm:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-forms-surveys--formId-
   */
  async deleteQualityFormsSurvey(params: Quality_deleteQualityFormsSurveyParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/quality/forms/surveys/{formId}",
      pathParams: { formId: params.formId },
    });
  }

  /**
   * Gets all the revisions for a specific survey.
   *
   * `GET /api/v2/quality/forms/surveys/{formId}/versions`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ALL): quality:surveyForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys--formId--versions
   */
  async getQualityFormsSurveyVersions(params: Quality_getQualityFormsSurveyVersionsParams, options?: RequestOptions): Promise<Schemas.SurveyFormEntityListing> {
    return this.http.request<Schemas.SurveyFormEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms/surveys/{formId}/versions",
      pathParams: { formId: params.formId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get an evaluation form
   *
   * `GET /api/v2/quality/forms/{formId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluationForm:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms--formId-
   */
  async getQualityForm(params: Quality_getQualityFormParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponse> {
    return this.http.request<Schemas.EvaluationFormResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms/{formId}",
      pathParams: { formId: params.formId },
    });
  }

  /**
   * Update an evaluation form.
   *
   * `PUT /api/v2/quality/forms/{formId}`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:evaluationForm:edit
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-forms--formId-
   */
  async putQualityForm(params: Quality_putQualityFormParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponse> {
    return this.http.request<Schemas.EvaluationFormResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/quality/forms/{formId}",
      pathParams: { formId: params.formId },
      body: params.body,
    });
  }

  /**
   * Delete an evaluation form.
   *
   * `DELETE /api/v2/quality/forms/{formId}`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:evaluationForm:delete
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-forms--formId-
   */
  async deleteQualityForm(params: Quality_deleteQualityFormParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/quality/forms/{formId}",
      pathParams: { formId: params.formId },
    });
  }

  /**
   * Gets all the revisions for a specific evaluation.
   *
   * `GET /api/v2/quality/forms/{formId}/versions`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluationForm:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms--formId--versions
   */
  async getQualityFormVersions(params: Quality_getQualityFormVersionsParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponseEntityListing> {
    return this.http.request<Schemas.EvaluationFormResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/forms/{formId}/versions",
      pathParams: { formId: params.formId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get Agent Scoring Rules for a program
   *
   * `GET /api/v2/quality/programs/{programId}/agentscoringrules`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:scoringRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-programs--programId--agentscoringrules
   */
  async getQualityProgramAgentscoringrules(params: Quality_getQualityProgramAgentscoringrulesParams, options?: RequestOptions): Promise<Schemas.AgentScoringRuleEntityListing> {
    return this.http.request<Schemas.AgentScoringRuleEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/programs/{programId}/agentscoringrules",
      pathParams: { programId: params.programId },
    });
  }

  /**
   * Create an Agent Scoring Rule
   *
   * Creates a new Agent Scoring Rule for AI-powered automated evaluation of agent interactions. The rule defines how interactions should be selected and evaluated using the specified evaluation form.
   *
   * `POST /api/v2/quality/programs/{programId}/agentscoringrules`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:scoringRule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-programs--programId--agentscoringrules
   */
  async postQualityProgramAgentscoringrules(params: Quality_postQualityProgramAgentscoringrulesParams, options?: RequestOptions): Promise<Schemas.AgentScoringRule> {
    return this.http.request<Schemas.AgentScoringRule>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/programs/{programId}/agentscoringrules",
      pathParams: { programId: params.programId },
      body: params.body,
    });
  }

  /**
   * Get an Agent Scoring Rule
   *
   * `GET /api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:scoringRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-programs--programId--agentscoringrules--ruleId-
   */
  async getQualityProgramAgentscoringrule(params: Quality_getQualityProgramAgentscoringruleParams, options?: RequestOptions): Promise<Schemas.AgentScoringRule> {
    return this.http.request<Schemas.AgentScoringRule>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}",
      pathParams: { programId: params.programId, ruleId: params.ruleId },
    });
  }

  /**
   * Update an Agent Scoring Rule
   *
   * `PUT /api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:scoringRule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-programs--programId--agentscoringrules--ruleId-
   */
  async putQualityProgramAgentscoringrule(params: Quality_putQualityProgramAgentscoringruleParams, options?: RequestOptions): Promise<Schemas.AgentScoringRule> {
    return this.http.request<Schemas.AgentScoringRule>({
      ...options,
      method: "PUT",
      path: "/api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}",
      pathParams: { programId: params.programId, ruleId: params.ruleId },
      body: params.body,
    });
  }

  /**
   * Delete an Agent Scoring Rule
   *
   * `DELETE /api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:scoringRule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-programs--programId--agentscoringrules--ruleId-
   */
  async deleteQualityProgramAgentscoringrule(params: Quality_deleteQualityProgramAgentscoringruleParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}",
      pathParams: { programId: params.programId, ruleId: params.ruleId },
    });
  }

  /**
   * Get the published evaluation forms.
   *
   * `GET /api/v2/quality/publishedforms`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluationForm:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms
   */
  async getQualityPublishedforms(params: Quality_getQualityPublishedformsParams = {}, options?: RequestOptions): Promise<Schemas.EvaluationFormResponseEntityListing> {
    return this.http.request<Schemas.EvaluationFormResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/publishedforms",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Publish an evaluation form.
   *
   * `POST /api/v2/quality/publishedforms`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:evaluationForm:add
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-publishedforms
   */
  async postQualityPublishedforms(params: Quality_postQualityPublishedformsParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponse> {
    return this.http.request<Schemas.EvaluationFormResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/publishedforms",
      body: params.body,
    });
  }

  /**
   * Get the published evaluation forms.
   *
   * `GET /api/v2/quality/publishedforms/evaluations`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluationForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-evaluations
   */
  async getQualityPublishedformsEvaluations(params: Quality_getQualityPublishedformsEvaluationsParams = {}, options?: RequestOptions): Promise<Schemas.EvaluationFormResponseEntityListing> {
    return this.http.request<Schemas.EvaluationFormResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/publishedforms/evaluations",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Publish an evaluation form.
   *
   * `POST /api/v2/quality/publishedforms/evaluations`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:evaluationForm:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-publishedforms-evaluations
   */
  async postQualityPublishedformsEvaluations(params: Quality_postQualityPublishedformsEvaluationsParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponse> {
    return this.http.request<Schemas.EvaluationFormResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/publishedforms/evaluations",
      body: params.body,
    });
  }

  /**
   * Get the published evaluation forms across any division.
   *
   * `GET /api/v2/quality/publishedforms/evaluations/divisionviews`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ALL): quality:evaluationForm:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-evaluations-divisionviews
   */
  async getQualityPublishedformsEvaluationsDivisionviews(params: Quality_getQualityPublishedformsEvaluationsDivisionviewsParams, options?: RequestOptions): Promise<Schemas.EvaluationFormDivisionViewListing> {
    return this.http.request<Schemas.EvaluationFormDivisionViewListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/publishedforms/evaluations/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get the most recent published version of an evaluation form across any division.
   *
   * `GET /api/v2/quality/publishedforms/evaluations/divisionviews/{evaluationFormId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ALL): quality:evaluationForm:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-evaluations-divisionviews--evaluationFormId-
   */
  async getQualityPublishedformsEvaluationsDivisionview(params: Quality_getQualityPublishedformsEvaluationsDivisionviewParams, options?: RequestOptions): Promise<Schemas.EvaluationFormDivisionView> {
    return this.http.request<Schemas.EvaluationFormDivisionView>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/publishedforms/evaluations/divisionviews/{evaluationFormId}",
      pathParams: { evaluationFormId: params.evaluationFormId },
    });
  }

  /**
   * Get the most recent published version of an evaluation form.
   *
   * `GET /api/v2/quality/publishedforms/evaluations/{formId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluationForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-evaluations--formId-
   */
  async getQualityPublishedformsEvaluation(params: Quality_getQualityPublishedformsEvaluationParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponse> {
    return this.http.request<Schemas.EvaluationFormResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/publishedforms/evaluations/{formId}",
      pathParams: { formId: params.formId },
    });
  }

  /**
   * Get the published survey forms.
   *
   * `GET /api/v2/quality/publishedforms/surveys`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ALL): quality:surveyForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-surveys
   */
  async getQualityPublishedformsSurveys(params: Quality_getQualityPublishedformsSurveysParams = {}, options?: RequestOptions): Promise<Schemas.SurveyFormEntityListing> {
    return this.http.request<Schemas.SurveyFormEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/publishedforms/surveys",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Publish a survey form.
   *
   * `POST /api/v2/quality/publishedforms/surveys`
   * OAuth Scopes: quality
   * Permissions (ALL): quality:surveyForm:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-publishedforms-surveys
   */
  async postQualityPublishedformsSurveys(params: Quality_postQualityPublishedformsSurveysParams, options?: RequestOptions): Promise<Schemas.SurveyForm> {
    return this.http.request<Schemas.SurveyForm>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/publishedforms/surveys",
      body: params.body,
    });
  }

  /**
   * Get the published and enabled survey forms across any division.
   *
   * `GET /api/v2/quality/publishedforms/surveys/divisionviews`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ALL): quality:surveyForm:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-surveys-divisionviews
   */
  async getQualityPublishedformsSurveysDivisionviews(params: Quality_getQualityPublishedformsSurveysDivisionviewsParams, options?: RequestOptions): Promise<Schemas.SurveyFormDivisionViewListing> {
    return this.http.request<Schemas.SurveyFormDivisionViewListing>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/publishedforms/surveys/divisionviews",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get the most recent published version of an enabled survey form across any division.
   *
   * `GET /api/v2/quality/publishedforms/surveys/divisionviews/{surveyFormId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ALL): quality:surveyForm:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-surveys-divisionviews--surveyFormId-
   */
  async getQualityPublishedformsSurveysDivisionview(params: Quality_getQualityPublishedformsSurveysDivisionviewParams, options?: RequestOptions): Promise<Schemas.SurveyFormDivisionView> {
    return this.http.request<Schemas.SurveyFormDivisionView>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/publishedforms/surveys/divisionviews/{surveyFormId}",
      pathParams: { surveyFormId: params.surveyFormId },
    });
  }

  /**
   * Get the most recent published version of a survey form.
   *
   * `GET /api/v2/quality/publishedforms/surveys/{formId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ALL): quality:surveyForm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-surveys--formId-
   */
  async getQualityPublishedformsSurvey(params: Quality_getQualityPublishedformsSurveyParams, options?: RequestOptions): Promise<Schemas.SurveyForm> {
    return this.http.request<Schemas.SurveyForm>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/publishedforms/surveys/{formId}",
      pathParams: { formId: params.formId },
    });
  }

  /**
   * Get the published evaluation forms.
   *
   * `GET /api/v2/quality/publishedforms/{formId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:evaluationForm:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms--formId-
   */
  async getQualityPublishedform(params: Quality_getQualityPublishedformParams, options?: RequestOptions): Promise<Schemas.EvaluationFormResponse> {
    return this.http.request<Schemas.EvaluationFormResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/publishedforms/{formId}",
      pathParams: { formId: params.formId },
    });
  }

  /**
   * Create a survey for a conversation
   *
   * `POST /api/v2/quality/surveys`
   * OAuth Scopes: quality
   * Permissions (ANY): quality:survey:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-surveys
   */
  async postQualitySurveys(params: Quality_postQualitySurveysParams, options?: RequestOptions): Promise<Schemas.CreateSurveyResponse> {
    return this.http.request<Schemas.CreateSurveyResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/surveys",
      body: params.body,
    });
  }

  /**
   * Get a survey as an end-customer, for the purposes of scoring it.
   *
   * `GET /api/v2/quality/surveys/scorable`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-surveys-scorable
   */
  async getQualitySurveysScorable(params: Quality_getQualitySurveysScorableParams, options?: RequestOptions): Promise<Schemas.ScorableSurvey> {
    return this.http.request<Schemas.ScorableSurvey>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/surveys/scorable",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a survey as an end-customer, for the purposes of scoring it.
   *
   * `PUT /api/v2/quality/surveys/scorable`
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-surveys-scorable
   */
  async putQualitySurveysScorable(params: Quality_putQualitySurveysScorableParams, options?: RequestOptions): Promise<Schemas.ScorableSurvey> {
    return this.http.request<Schemas.ScorableSurvey>({
      ...options,
      method: "PUT",
      path: "/api/v2/quality/surveys/scorable",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Score survey
   *
   * `POST /api/v2/quality/surveys/scoring`
   * OAuth Scopes: quality
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-surveys-scoring
   */
  async postQualitySurveysScoring(params: Quality_postQualitySurveysScoringParams, options?: RequestOptions): Promise<Schemas.SurveyScoringSet> {
    return this.http.request<Schemas.SurveyScoringSet>({
      ...options,
      method: "POST",
      path: "/api/v2/quality/surveys/scoring",
      body: params.body,
    });
  }

  /**
   * Get a survey for a conversation
   *
   * `GET /api/v2/quality/surveys/{surveyId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): quality:survey:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-surveys--surveyId-
   */
  async getQualitySurvey(params: Quality_getQualitySurveyParams, options?: RequestOptions): Promise<Schemas.Survey> {
    return this.http.request<Schemas.Survey>({
      ...options,
      method: "GET",
      path: "/api/v2/quality/surveys/{surveyId}",
      pathParams: { surveyId: params.surveyId },
    });
  }

}
