/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Journey (journey)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Journey_postAnalyticsJourneysAggregatesJobsParams {
  /** query */
  body: Schemas.JourneyAsyncAggregationQuery;
}

export interface Journey_getAnalyticsJourneysAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Journey_deleteAnalyticsJourneysAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Journey_getAnalyticsJourneysAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Journey_postAnalyticsJourneysAggregatesQueryParams {
  /** query */
  body: Schemas.JourneyAggregationQuery;
}

export interface Journey_getExternalcontactsContactJourneySegmentsParams {
  /** ExternalContact ID */
  contactId: string;
  query?: {
    /** Indicates whether to return segment assignments from all external contacts in the merge-set of the given one. */
    includeMerged?: boolean;
    /** Number of entities to return. Default of 25, maximum of 500. */
    limit?: number;
    /** Expand the response with additional fields. */
    expand?: "segment"[];
    /** IDs of segments to return. Maximum of 5 */
    segmentIds?: string[];
  };
}

export interface Journey_postExternalcontactsContactJourneySegmentsParams {
  /** ExternalContact ID */
  contactId: string;
  body?: Schemas.UpdateSegmentAssignmentRequest;
}

export interface Journey_getExternalcontactsContactJourneySessionsParams {
  /** ExternalContact ID */
  contactId: string;
  query?: {
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Indicates whether to return sessions from all external contacts in the merge-set of the given one. */
    includeMerged?: boolean;
  };
}

export interface Journey_getJourneyActionmapsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Field(s) to sort by. Prefix with '-' for descending (e.g. sortBy=displayName,-createdDate). */
    sortBy?: string;
    /** Field to filter by (e.g. filterField=weight or filterField=action.actionTemplate.id). Requires 'filterField' to also be set. */
    filterField?: string;
    /** Value to filter by. Requires 'filterValue' to also be set. */
    filterValue?: string;
    /** IDs of action maps to return. Use of this parameter is not compatible with pagination, filtering, sorting or querying. A maximum of 100 action maps are allowed per request. */
    actionMapIds?: string[];
    /** Action Map field(s) to query on. Requires 'queryValue' to also be set. */
    queryFields?: string[];
    /** Value to query on using fuzzy matching. Requires 'queryFields' to also be set. */
    queryValue?: string;
  };
}

export interface Journey_postJourneyActionmapsParams {
  body?: Schemas.ActionMap;
}

export interface Journey_postJourneyActionmapsEstimatesJobsParams {
  /** audience estimator request */
  body: Schemas.ActionMapEstimateRequest;
}

export interface Journey_getJourneyActionmapsEstimatesJobParams {
  /** ID of the job. */
  jobId: string;
}

export interface Journey_getJourneyActionmapsEstimatesJobResultsParams {
  /** ID of the job. */
  jobId: string;
}

export interface Journey_getJourneyActionmapParams {
  /** ID of the action map. */
  actionMapId: string;
}

export interface Journey_patchJourneyActionmapParams {
  /** ID of the action map. */
  actionMapId: string;
  body?: Schemas.PatchActionMap;
}

export interface Journey_deleteJourneyActionmapParams {
  /** ID of the action map. */
  actionMapId: string;
}

export interface Journey_getJourneyActiontargetsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Journey_getJourneyActiontargetParams {
  /** ID of the action target. */
  actionTargetId: string;
}

export interface Journey_getJourneyActiontemplatesParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Field(s) to sort by. Prefix with '-' for descending (e.g. sortBy=name,-createdDate). */
    sortBy?: string;
    /** Media type */
    mediaType?: "webMessagingOffer" | "contentOffer" | "integrationAction" | "architectFlow" | "openAction";
    /** Action template state. */
    state?: "Active" | "Inactive" | "Deleted";
    /** ActionTemplate field(s) to query on. Requires 'queryValue' to also be set. */
    queryFields?: string[];
    /** Value to query on using fuzzy matching. Requires 'queryFields' to also be set. */
    queryValue?: string;
  };
}

export interface Journey_postJourneyActiontemplatesParams {
  body?: Schemas.ActionTemplate;
}

export interface Journey_getJourneyActiontemplateParams {
  /** ID of the action template. */
  actionTemplateId: string;
}

export interface Journey_patchJourneyActiontemplateParams {
  /** ID of the action template. */
  actionTemplateId: string;
  body?: Schemas.PatchActionTemplate;
}

export interface Journey_deleteJourneyActiontemplateParams {
  /** ID of the action template. */
  actionTemplateId: string;
  query?: {
    /** Determines whether Action Template should be soft-deleted (have it's state set to deleted) or hard-deleted (permanently removed). Set to false (soft-delete) by default. */
    hardDelete?: boolean;
  };
}

export interface Journey_postJourneyDeploymentActioneventParams {
  /** The ID of the deployment sending the beacon. */
  deploymentId: string;
  body: Schemas.ActionEventRequest;
}

export interface Journey_postJourneyDeploymentAppeventsParams {
  /** The ID of the deployment sending the app event. */
  deploymentId: string;
  body?: Schemas.AppEventRequest;
}

export interface Journey_getJourneyDeploymentCustomerPingParams {
  /** The ID of the deployment sending the ping. */
  deploymentId: string;
  /** ID of the customer associated with the ping. */
  customerCookieId: string;
  query?: {
    /** Document Location: 1) Web Page URL if overridden or URL fragment identifier (window.location.hash). OR  2) Application screen name that the ping request was sent from in the app. e.g. 'home' or 'help. Pings without this parameter will not return actions. */
    dl?: string;
    /** Document Title.  A human readable name for the page or screen */
    dt?: string;
    /** Namespace of the application (e.g. com.genesys.bancodinero). Used for domain filtering in application sessions */
    appNamespace?: string;
    /** UUID of the customer session. Use the same Session Id for all pings, AppEvents and ActionEvents in the session */
    sessionId?: string;
    /** How long (milliseconds) since the last app event or beacon was sent. The response may return a pollInternvalMilliseconds to reduce the frequency of pings. */
    sinceLastBeaconMilliseconds?: number;
  };
}

export interface Journey_postJourneyDeploymentWebeventsParams {
  /** The ID of the deployment sending the web event. */
  deploymentId: string;
  body?: Schemas.WebEventRequest;
}

export interface Journey_getJourneyExternaleventsConfigurationsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Journey_postJourneyExternaleventsConfigurationsParams {
  body?: Schemas.CreateExternalEventsConfigurationRequest;
}

export interface Journey_getJourneyExternaleventsConfigurationParams {
  /** The ID of the external event configuration. */
  configId: string;
}

export interface Journey_patchJourneyExternaleventsConfigurationParams {
  /** The ID of the external event configuration. */
  configId: string;
  body?: Schemas.UpdateExternalEventsConfigurationRequest;
}

export interface Journey_deleteJourneyExternaleventsConfigurationParams {
  /** The ID of the external event configuration. */
  configId: string;
}

export interface Journey_postJourneyExternaleventsConfigurationEventsParams {
  /** The ID of the external event configuration. */
  configurationId: string;
  body?: Schemas.ExternalEventsRequest;
}

export interface Journey_postJourneyExternaleventsSchemasParams {
  /** Schema create request body */
  body: Schemas.JourneyJsonSchemaRequest;
}

export interface Journey_getJourneyExternaleventsSchemasCoretypeParams {
  /** Name of core type */
  coreTypeName: string;
}

export interface Journey_getJourneyExternaleventsSchemaParams {
  /** Schema ID */
  schemaId: string;
}

export interface Journey_putJourneyExternaleventsSchemaParams {
  /** Schema ID */
  schemaId: string;
  /** Schema update request body */
  body: Schemas.JourneySchemaUpdateRequest;
}

export interface Journey_deleteJourneyExternaleventsSchemaParams {
  /** Schema ID */
  schemaId: string;
}

export interface Journey_getJourneyExternaleventsSchemaVersionsParams {
  /** Schema ID */
  schemaId: string;
}

export interface Journey_getJourneyExternaleventsSchemaVersionParams {
  /** Schema ID */
  schemaId: string;
  /** Schema version */
  versionId: string;
}

export interface Journey_postJourneyFlowsPathsQueryParams {
  body?: Schemas.FlowPathsQuery;
}

export interface Journey_postJourneyOutcomesPredictorsParams {
  body?: Schemas.OutcomePredictorRequest;
}

export interface Journey_getJourneyOutcomesPredictorParams {
  /** ID of predictor */
  predictorId: string;
}

export interface Journey_deleteJourneyOutcomesPredictorParams {
  /** ID of predictor */
  predictorId: string;
}

export interface Journey_getJourneySegmentsParams {
  query?: {
    /** Field(s) to sort by. The response can be sorted by any first level property on the Segment response. Prefix with '-' for descending (e.g. sortBy=displayName,-createdDate). */
    sortBy?: string;
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Determines whether or not to show only active segments. */
    isActive?: boolean;
    /** IDs of segments to return. Use of this parameter is not compatible with pagination, sorting or querying. A maximum of 100 segments are allowed per request. */
    segmentIds?: string[];
    /** Segment field(s) to query on. Requires 'queryValue' to also be set. */
    queryFields?: string[];
    /** Value to query on using fuzzy matching. Requires 'queryFields' to also be set. */
    queryValue?: string;
    /** Display names of segments to return. Case-insensitive matching. Maximum of 5. Must not contain exact duplicates (case-sensitive). Use of this parameter is not compatible with pagination or sorting or querying or segmentIds. */
    displayNames?: string[];
  };
}

export interface Journey_postJourneySegmentsParams {
  body?: Schemas.JourneySegmentRequest;
}

export interface Journey_getJourneySegmentParams {
  /** ID of the segment. */
  segmentId: string;
}

export interface Journey_patchJourneySegmentParams {
  /** ID of the segment. */
  segmentId: string;
  body?: Schemas.PatchSegment;
}

export interface Journey_deleteJourneySegmentParams {
  /** ID of the segment. */
  segmentId: string;
}

export interface Journey_getJourneySessionParams {
  /** ID of the session. */
  sessionId: string;
}

export interface Journey_getJourneySessionEventsParams {
  /** System-generated UUID that represents the session the event is a part of. */
  sessionId: string;
  query?: {
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** A comma separated list of journey event types to include in the results. */
    eventType?: "com.genesys.journey.OutcomeAchievedEvent" | "com.genesys.journey.SegmentAssignmentEvent" | "com.genesys.journey.WebActionEvent" | "com.genesys.journey.WebEvent" | "com.genesys.journey.AppEvent";
  };
}

export interface Journey_getJourneySessionOutcomescoresParams {
  /** ID of the session. */
  sessionId: string;
}

export interface Journey_getJourneyViewsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Journey View Name or Created By */
    nameOrCreatedBy?: string;
    /** Parameter to request additional data to return in Journey payload */
    expand?: "charts";
    /** Parameter to request a list of Journey Views by id, separated by commas. Limit of 100 items. */
    id?: string;
  };
}

export interface Journey_postJourneyViewsParams {
  /** JourneyView */
  body: Schemas.JourneyView;
}

export interface Journey_getJourneyViewsEffortScoresParams {
  query?: {
    /** Trailing window length, in days (window always includes today) */
    days?: 7 | 14 | 30 | 45;
    /** Effort score band to filter by */
    band?: "VeryLow" | "Low" | "High" | "VeryHigh" | "All";
  };
}

export interface Journey_postJourneyViewsEncodingsValidateParams {
  body?: Schemas.Label[];
}

export interface Journey_getJourneyViewsEventdefinitionParams {
  /** Event Definition ID */
  eventDefinitionId: string;
}

export interface Journey_putJourneyViewsEventdefinitionParams {
  /** Event Definition ID */
  eventDefinitionId: string;
  body?: Schemas.UpdateExternalEventRequest;
}

export interface Journey_putJourneyViewsEventdefinitionActivateParams {
  /** Event Definition ID */
  eventDefinitionId: string;
  body?: Schemas.ActivateExternalEventRequest;
}

export interface Journey_getJourneyViewsJobsParams {
  query?: {
    /** The number of the page to return */
    pageNumber?: number;
    /** Max number of entities to return */
    pageSize?: number;
    /** An absolute timeframe for filtering the jobs, expressed as an ISO 8601 interval. */
    interval?: string;
    /** Job statuses to filter for */
    statuses?: string;
  };
}

export interface Journey_getJourneyViewsJobsMeParams {
  query?: {
    /** The number of the page to return */
    pageNumber?: number;
    /** Max number of entities to return */
    pageSize?: number;
    /** An absolute timeframe for filtering the jobs, expressed as an ISO 8601 interval. */
    interval?: string;
    /** Job statuses to filter for */
    statuses?: string;
  };
}

export interface Journey_getJourneyViewsSchedulesParams {
  query?: {
    /** The number of the page to return */
    pageNumber?: number;
    /** Max number of entities to return */
    pageSize?: number;
  };
}

export interface Journey_getJourneyViewParams {
  /** viewId */
  viewId: string;
}

export interface Journey_deleteJourneyViewParams {
  /** viewId */
  viewId: string;
}

export interface Journey_getJourneyViewSchedulesParams {
  /** Journey View Id */
  viewId: string;
}

export interface Journey_postJourneyViewSchedulesParams {
  /** Journey View Id */
  viewId: string;
  /** journeyViewSchedule */
  body: Schemas.JourneyViewSchedule;
}

export interface Journey_putJourneyViewSchedulesParams {
  /** Journey View Id */
  viewId: string;
  /** journeyViewSchedule */
  body: Schemas.JourneyViewSchedule;
}

export interface Journey_deleteJourneyViewSchedulesParams {
  /** Journey View Id */
  viewId: string;
}

export interface Journey_postJourneyViewVersionsParams {
  /** viewId */
  viewId: string;
  /** JourneyView */
  body: Schemas.JourneyView;
}

export interface Journey_postJourneyViewVersionJobsParams {
  /** Journey View Id */
  viewId: string;
  /** Journey View Version */
  journeyVersionId: string;
}

export interface Journey_getJourneyViewVersionJobsLatestParams {
  /** Journey View Id */
  viewId: string;
  /** Journey View Version */
  journeyVersionId: string;
}

export interface Journey_getJourneyViewVersionJobParams {
  /** Journey View Id */
  viewId: string;
  /** Journey View Version */
  journeyVersionId: string;
  /** JobId */
  jobId: string;
}

export interface Journey_patchJourneyViewVersionJobParams {
  /** Journey View Id */
  viewId: string;
  /** Journey View Version */
  journeyVersionId: string;
  /** JobId */
  jobId: string;
  /** journeyViewJob */
  body: Schemas.JourneyViewJob;
}

export interface Journey_getJourneyViewVersionJobResultsChartParams {
  /** Journey View Id */
  viewId: string;
  /** Journey View Version */
  journeyVersionId: string;
  /** JobId */
  jobId: string;
  /** ChartId */
  chartId: string;
}

export interface Journey_getJourneyViewVersionChartParams {
  /** viewId */
  viewId: string;
  /** Journey View Version */
  journeyViewVersion: string;
  /** chartId */
  chartId: string;
}

export interface Journey_getJourneyViewVersionChartVersionParams {
  /** viewId */
  viewId: string;
  /** Journey View Version */
  journeyViewVersion: string;
  /** chartId */
  chartId: string;
  /** chartVersion */
  chartVersion: string;
}

export interface Journey_getJourneyViewVersionJobResultsParams {
  /** JourneyViewResult id */
  viewId: string;
  /** Journey View Version */
  journeyViewVersion: string;
  /** Id of the executing job */
  jobId: string;
}

export interface Journey_getJourneyViewVersionParams {
  /** viewId */
  viewId: string;
  /** versionId */
  versionId: string;
}

export interface Journey_putJourneyViewVersionParams {
  /** viewId */
  viewId: string;
  /** versionId */
  versionId: string;
  /** JourneyView */
  body: Schemas.JourneyView;
}

/**
 * Journey API (87 operations).
 * Predictive Engagement, Customer Journey
 * @see https://developer.genesys.cloud/commdigital/digital/webmessaging/journey/journey-apis
 */
export class JourneyApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Query for journey aggregates asynchronously
   *
   * `POST /api/v2/analytics/journeys/aggregates/jobs`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:journeyAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-journeys-aggregates-jobs
   */
  async postAnalyticsJourneysAggregatesJobs(params: Journey_postAnalyticsJourneysAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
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
  async getAnalyticsJourneysAggregatesJob(params: Journey_getAnalyticsJourneysAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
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
  async deleteAnalyticsJourneysAggregatesJob(params: Journey_deleteAnalyticsJourneysAggregatesJobParams, options?: RequestOptions): Promise<void> {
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
  async getAnalyticsJourneysAggregatesJobResults(params: Journey_getAnalyticsJourneysAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.JourneyAsyncAggregateQueryResponse> {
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
  async postAnalyticsJourneysAggregatesQuery(params: Journey_postAnalyticsJourneysAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.JourneyAggregateQueryResponse> {
    return this.http.request<Schemas.JourneyAggregateQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/journeys/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Retrieve segment assignments by external contact ID.
   *
   * `GET /api/v2/externalcontacts/contacts/{contactId}/journey/segments`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:segmentAssignment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--journey-segments
   */
  async getExternalcontactsContactJourneySegments(params: Journey_getExternalcontactsContactJourneySegmentsParams, options?: RequestOptions): Promise<Schemas.SegmentAssignmentListing> {
    return this.http.request<Schemas.SegmentAssignmentListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/{contactId}/journey/segments",
      pathParams: { contactId: params.contactId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", segmentIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Assign/Unassign up to 10 segments to/from an external contact or, if a segment is already assigned, update the expiry date of the segment assignment. Any unprocessed segment assignments are returned in the body for the client to retry, in the event of a partial success.
   *
   * `POST /api/v2/externalcontacts/contacts/{contactId}/journey/segments`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:segmentAssignment:add, externalContacts:segmentAssignment:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts--contactId--journey-segments
   */
  async postExternalcontactsContactJourneySegments(params: Journey_postExternalcontactsContactJourneySegmentsParams, options?: RequestOptions): Promise<Schemas.UpdateSegmentAssignmentResponse> {
    return this.http.request<Schemas.UpdateSegmentAssignmentResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/externalcontacts/contacts/{contactId}/journey/segments",
      pathParams: { contactId: params.contactId },
      body: params.body,
    });
  }

  /**
   * Retrieve all sessions for a given external contact.
   *
   * `GET /api/v2/externalcontacts/contacts/{contactId}/journey/sessions`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:session:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--journey-sessions
   */
  async getExternalcontactsContactJourneySessions(params: Journey_getExternalcontactsContactJourneySessionsParams, options?: RequestOptions): Promise<Schemas.SessionListing> {
    return this.http.request<Schemas.SessionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/contacts/{contactId}/journey/sessions",
      pathParams: { contactId: params.contactId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieve all action maps.
   *
   * `GET /api/v2/journey/actionmaps`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:actionmap:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actionmaps
   */
  async getJourneyActionmaps(params: Journey_getJourneyActionmapsParams = {}, options?: RequestOptions): Promise<Schemas.ActionMapListing> {
    return this.http.request<Schemas.ActionMapListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/actionmaps",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { actionMapIds: "multi", queryFields: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create an action map.
   *
   * `POST /api/v2/journey/actionmaps`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:actionmap:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-actionmaps
   */
  async postJourneyActionmaps(params: Journey_postJourneyActionmapsParams = {}, options?: RequestOptions): Promise<Schemas.ActionMap> {
    return this.http.request<Schemas.ActionMap>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/actionmaps",
      body: params.body,
    });
  }

  /**
   * Deprecated. Query for estimates
   *
   * Journey Outcomes is being removed. See https://help.genesys.cloud/announcements/genesys-cloud/deprecation-journey-outcomes/
   *
   * `POST /api/v2/journey/actionmaps/estimates/jobs`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:actionmapEstimateJob:add
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-actionmaps-estimates-jobs
   */
  async postJourneyActionmapsEstimatesJobs(params: Journey_postJourneyActionmapsEstimatesJobsParams, options?: RequestOptions): Promise<Schemas.EstimateJobAsyncResponse> {
    return this.http.request<Schemas.EstimateJobAsyncResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/actionmaps/estimates/jobs",
      body: params.body,
    });
  }

  /**
   * Deprecated. Get status of job.
   *
   * Journey Outcomes is being removed. See https://help.genesys.cloud/announcements/genesys-cloud/deprecation-journey-outcomes/
   *
   * `GET /api/v2/journey/actionmaps/estimates/jobs/{jobId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:actionmapEstimateJob:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actionmaps-estimates-jobs--jobId-
   */
  async getJourneyActionmapsEstimatesJob(params: Journey_getJourneyActionmapsEstimatesJobParams, options?: RequestOptions): Promise<"Cancelled" | "Failed" | "Queued" | "Running" | "Succeeded"> {
    return this.http.request<"Cancelled" | "Failed" | "Queued" | "Running" | "Succeeded">({
      ...options,
      method: "GET",
      path: "/api/v2/journey/actionmaps/estimates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Deprecated. Get estimates from completed job.
   *
   * Journey Outcomes is being removed. See https://help.genesys.cloud/announcements/genesys-cloud/deprecation-journey-outcomes/
   *
   * `GET /api/v2/journey/actionmaps/estimates/jobs/{jobId}/results`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:actionmapEstimate:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actionmaps-estimates-jobs--jobId--results
   */
  async getJourneyActionmapsEstimatesJobResults(params: Journey_getJourneyActionmapsEstimatesJobResultsParams, options?: RequestOptions): Promise<Schemas.ActionMapEstimateResult> {
    return this.http.request<Schemas.ActionMapEstimateResult>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/actionmaps/estimates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Retrieve a single action map.
   *
   * `GET /api/v2/journey/actionmaps/{actionMapId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:actionmap:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actionmaps--actionMapId-
   */
  async getJourneyActionmap(params: Journey_getJourneyActionmapParams, options?: RequestOptions): Promise<Schemas.ActionMap> {
    return this.http.request<Schemas.ActionMap>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/actionmaps/{actionMapId}",
      pathParams: { actionMapId: params.actionMapId },
    });
  }

  /**
   * Update single action map.
   *
   * `PATCH /api/v2/journey/actionmaps/{actionMapId}`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:actionmap:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-actionmaps--actionMapId-
   */
  async patchJourneyActionmap(params: Journey_patchJourneyActionmapParams, options?: RequestOptions): Promise<Schemas.ActionMap> {
    return this.http.request<Schemas.ActionMap>({
      ...options,
      method: "PATCH",
      path: "/api/v2/journey/actionmaps/{actionMapId}",
      pathParams: { actionMapId: params.actionMapId },
      body: params.body,
    });
  }

  /**
   * Delete single action map.
   *
   * `DELETE /api/v2/journey/actionmaps/{actionMapId}`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:actionmap:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-actionmaps--actionMapId-
   */
  async deleteJourneyActionmap(params: Journey_deleteJourneyActionmapParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/journey/actionmaps/{actionMapId}",
      pathParams: { actionMapId: params.actionMapId },
    });
  }

  /**
   * Deprecated. Retrieve all action targets.
   *
   * ACD Chat v2.0 in Genesys Predictive Engagement is deprecated and being removed. See https://community.genesys.com/discussion/deprecation-acd-chat-v20-support-in-genesys-predictive-engagement
   *
   * `GET /api/v2/journey/actiontargets`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:actiontarget:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actiontargets
   */
  async getJourneyActiontargets(params: Journey_getJourneyActiontargetsParams = {}, options?: RequestOptions): Promise<Schemas.ActionTargetListing> {
    return this.http.request<Schemas.ActionTargetListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/actiontargets",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Deprecated. Retrieve a single action target.
   *
   * ACD Chat v2.0 in Genesys Predictive Engagement is deprecated and being removed. See https://community.genesys.com/discussion/deprecation-acd-chat-v20-support-in-genesys-predictive-engagement
   *
   * `GET /api/v2/journey/actiontargets/{actionTargetId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:actiontarget:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actiontargets--actionTargetId-
   */
  async getJourneyActiontarget(params: Journey_getJourneyActiontargetParams, options?: RequestOptions): Promise<Schemas.ActionTarget> {
    return this.http.request<Schemas.ActionTarget>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/actiontargets/{actionTargetId}",
      pathParams: { actionTargetId: params.actionTargetId },
    });
  }

  /**
   * Retrieve all action templates.
   *
   * `GET /api/v2/journey/actiontemplates`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:actiontemplate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actiontemplates
   */
  async getJourneyActiontemplates(params: Journey_getJourneyActiontemplatesParams = {}, options?: RequestOptions): Promise<Schemas.ActionTemplateListing> {
    return this.http.request<Schemas.ActionTemplateListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/actiontemplates",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { queryFields: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a single action template.
   *
   * `POST /api/v2/journey/actiontemplates`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:actiontemplate:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-actiontemplates
   */
  async postJourneyActiontemplates(params: Journey_postJourneyActiontemplatesParams = {}, options?: RequestOptions): Promise<Schemas.ActionTemplate> {
    return this.http.request<Schemas.ActionTemplate>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/actiontemplates",
      body: params.body,
    });
  }

  /**
   * Retrieve a single action template.
   *
   * `GET /api/v2/journey/actiontemplates/{actionTemplateId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:actiontemplate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actiontemplates--actionTemplateId-
   */
  async getJourneyActiontemplate(params: Journey_getJourneyActiontemplateParams, options?: RequestOptions): Promise<Schemas.ActionTemplate> {
    return this.http.request<Schemas.ActionTemplate>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/actiontemplates/{actionTemplateId}",
      pathParams: { actionTemplateId: params.actionTemplateId },
    });
  }

  /**
   * Update a single action template.
   *
   * `PATCH /api/v2/journey/actiontemplates/{actionTemplateId}`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:actiontemplate:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-actiontemplates--actionTemplateId-
   */
  async patchJourneyActiontemplate(params: Journey_patchJourneyActiontemplateParams, options?: RequestOptions): Promise<Schemas.ActionTemplate> {
    return this.http.request<Schemas.ActionTemplate>({
      ...options,
      method: "PATCH",
      path: "/api/v2/journey/actiontemplates/{actionTemplateId}",
      pathParams: { actionTemplateId: params.actionTemplateId },
      body: params.body,
    });
  }

  /**
   * Delete a single action template.
   *
   * `DELETE /api/v2/journey/actiontemplates/{actionTemplateId}`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:actiontemplate:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-actiontemplates--actionTemplateId-
   */
  async deleteJourneyActiontemplate(params: Journey_deleteJourneyActiontemplateParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/journey/actiontemplates/{actionTemplateId}",
      pathParams: { actionTemplateId: params.actionTemplateId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Sends an action event, which is used for changing the state of actions that have been offered to the user.
   *
   * `POST /api/v2/journey/deployments/{deploymentId}/actionevent`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-deployments--deploymentId--actionevent
   */
  async postJourneyDeploymentActionevent(params: Journey_postJourneyDeploymentActioneventParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/deployments/{deploymentId}/actionevent",
      pathParams: { deploymentId: params.deploymentId },
      body: params.body,
    });
  }

  /**
   * Send a journey app event, used for tracking customer activity on an application.
   *
   * `POST /api/v2/journey/deployments/{deploymentId}/appevents`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-deployments--deploymentId--appevents
   */
  async postJourneyDeploymentAppevents(params: Journey_postJourneyDeploymentAppeventsParams, options?: RequestOptions): Promise<Schemas.AppEventResponse> {
    return this.http.request<Schemas.AppEventResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/deployments/{deploymentId}/appevents",
      pathParams: { deploymentId: params.deploymentId },
      body: params.body,
    });
  }

  /**
   * Send a ping.
   *
   * `GET /api/v2/journey/deployments/{deploymentId}/customers/{customerCookieId}/ping`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-deployments--deploymentId--customers--customerCookieId--ping
   */
  async getJourneyDeploymentCustomerPing(params: Journey_getJourneyDeploymentCustomerPingParams, options?: RequestOptions): Promise<Schemas.DeploymentPing> {
    return this.http.request<Schemas.DeploymentPing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/deployments/{deploymentId}/customers/{customerCookieId}/ping",
      pathParams: { deploymentId: params.deploymentId, customerCookieId: params.customerCookieId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Send a journey web event, used for tracking customer activity on a website.
   *
   * `POST /api/v2/journey/deployments/{deploymentId}/webevents`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-deployments--deploymentId--webevents
   */
  async postJourneyDeploymentWebevents(params: Journey_postJourneyDeploymentWebeventsParams, options?: RequestOptions): Promise<Schemas.WebEventResponse> {
    return this.http.request<Schemas.WebEventResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/deployments/{deploymentId}/webevents",
      pathParams: { deploymentId: params.deploymentId },
      body: params.body,
    });
  }

  /**
   * Get all external event configurations.
   *
   * `GET /api/v2/journey/externalevents/configurations`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:externalEventsConfiguration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-configurations
   */
  async getJourneyExternaleventsConfigurations(params: Journey_getJourneyExternaleventsConfigurationsParams = {}, options?: RequestOptions): Promise<Schemas.ExternalEventsConfigurationListing> {
    return this.http.request<Schemas.ExternalEventsConfigurationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/externalevents/configurations",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an external events configuration.
   *
   * `POST /api/v2/journey/externalevents/configurations`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:externalEventsConfiguration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-externalevents-configurations
   */
  async postJourneyExternaleventsConfigurations(params: Journey_postJourneyExternaleventsConfigurationsParams = {}, options?: RequestOptions): Promise<Schemas.ExternalEventsConfiguration> {
    return this.http.request<Schemas.ExternalEventsConfiguration>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/externalevents/configurations",
      body: params.body,
    });
  }

  /**
   * Get an external events configuration
   *
   * `GET /api/v2/journey/externalevents/configurations/{configId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:externalEventsConfiguration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-configurations--configId-
   */
  async getJourneyExternaleventsConfiguration(params: Journey_getJourneyExternaleventsConfigurationParams, options?: RequestOptions): Promise<Schemas.ExternalEventsConfiguration> {
    return this.http.request<Schemas.ExternalEventsConfiguration>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/externalevents/configurations/{configId}",
      pathParams: { configId: params.configId },
    });
  }

  /**
   * Update an external events configuration.
   *
   * `PATCH /api/v2/journey/externalevents/configurations/{configId}`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:externalEventsConfiguration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-externalevents-configurations--configId-
   */
  async patchJourneyExternaleventsConfiguration(params: Journey_patchJourneyExternaleventsConfigurationParams, options?: RequestOptions): Promise<Schemas.ExternalEventsConfiguration> {
    return this.http.request<Schemas.ExternalEventsConfiguration>({
      ...options,
      method: "PATCH",
      path: "/api/v2/journey/externalevents/configurations/{configId}",
      pathParams: { configId: params.configId },
      body: params.body,
    });
  }

  /**
   * Delete an external events configuration.
   *
   * `DELETE /api/v2/journey/externalevents/configurations/{configId}`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:externalEventsConfiguration:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-externalevents-configurations--configId-
   */
  async deleteJourneyExternaleventsConfiguration(params: Journey_deleteJourneyExternaleventsConfigurationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/journey/externalevents/configurations/{configId}",
      pathParams: { configId: params.configId },
    });
  }

  /**
   * Create external events
   *
   * `POST /api/v2/journey/externalevents/configurations/{configurationId}/events`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:externalEventsEvent:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-externalevents-configurations--configurationId--events
   */
  async postJourneyExternaleventsConfigurationEvents(params: Journey_postJourneyExternaleventsConfigurationEventsParams, options?: RequestOptions): Promise<Schemas.ExternalEventsResponse> {
    return this.http.request<Schemas.ExternalEventsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/externalevents/configurations/{configurationId}/events",
      pathParams: { configurationId: params.configurationId },
      body: params.body,
    });
  }

  /**
   * Get a list of schemas.
   *
   * `GET /api/v2/journey/externalevents/schemas`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:externalEventsSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas
   */
  async getJourneyExternaleventsSchemas(options?: RequestOptions): Promise<Schemas.JourneyExternalEventsSchemaListing> {
    return this.http.request<Schemas.JourneyExternalEventsSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/externalevents/schemas",
    });
  }

  /**
   * Create a schema
   *
   * `POST /api/v2/journey/externalevents/schemas`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:externalEventsSchema:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-externalevents-schemas
   */
  async postJourneyExternaleventsSchemas(params: Journey_postJourneyExternaleventsSchemasParams, options?: RequestOptions): Promise<Schemas.JourneyExternalEventsSchema> {
    return this.http.request<Schemas.JourneyExternalEventsSchema>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/externalevents/schemas",
      body: params.body,
    });
  }

  /**
   * Get the list of core types enabled for a specific namespace.
   *
   * `GET /api/v2/journey/externalevents/schemas/coretypes`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:externalEventsSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas-coretypes
   */
  async getJourneyExternaleventsSchemasCoretypes(options?: RequestOptions): Promise<Schemas.CoretypeListing> {
    return this.http.request<Schemas.CoretypeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/externalevents/schemas/coretypes",
    });
  }

  /**
   * Get a core type from which all schemas are built
   *
   * `GET /api/v2/journey/externalevents/schemas/coretypes/{coreTypeName}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:externalEventsSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas-coretypes--coreTypeName-
   */
  async getJourneyExternaleventsSchemasCoretype(params: Journey_getJourneyExternaleventsSchemasCoretypeParams, options?: RequestOptions): Promise<Schemas.Coretype> {
    return this.http.request<Schemas.Coretype>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/externalevents/schemas/coretypes/{coreTypeName}",
      pathParams: { coreTypeName: params.coreTypeName },
    });
  }

  /**
   * Get quantitative limits on schemas
   *
   * `GET /api/v2/journey/externalevents/schemas/limits`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:externalEventsSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas-limits
   */
  async getJourneyExternaleventsSchemasLimits(options?: RequestOptions): Promise<Schemas.SchemaQuantityLimits> {
    return this.http.request<Schemas.SchemaQuantityLimits>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/externalevents/schemas/limits",
    });
  }

  /**
   * Get a schema
   *
   * `GET /api/v2/journey/externalevents/schemas/{schemaId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:externalEventsSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas--schemaId-
   */
  async getJourneyExternaleventsSchema(params: Journey_getJourneyExternaleventsSchemaParams, options?: RequestOptions): Promise<Schemas.JourneyExternalEventsSchema> {
    return this.http.request<Schemas.JourneyExternalEventsSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/externalevents/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Update a schema
   *
   * `PUT /api/v2/journey/externalevents/schemas/{schemaId}`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:externalEventsSchema:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-externalevents-schemas--schemaId-
   */
  async putJourneyExternaleventsSchema(params: Journey_putJourneyExternaleventsSchemaParams, options?: RequestOptions): Promise<Schemas.JourneyExternalEventsSchema> {
    return this.http.request<Schemas.JourneyExternalEventsSchema>({
      ...options,
      method: "PUT",
      path: "/api/v2/journey/externalevents/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
      body: params.body,
    });
  }

  /**
   * Delete a schema
   *
   * `DELETE /api/v2/journey/externalevents/schemas/{schemaId}`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:externalEventsSchema:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-externalevents-schemas--schemaId-
   */
  async deleteJourneyExternaleventsSchema(params: Journey_deleteJourneyExternaleventsSchemaParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/journey/externalevents/schemas/{schemaId}",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Get all versions of a External Events schema
   *
   * `GET /api/v2/journey/externalevents/schemas/{schemaId}/versions`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:externalEventsSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas--schemaId--versions
   */
  async getJourneyExternaleventsSchemaVersions(params: Journey_getJourneyExternaleventsSchemaVersionsParams, options?: RequestOptions): Promise<Schemas.JourneyExternalEventsSchemaListing> {
    return this.http.request<Schemas.JourneyExternalEventsSchemaListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/externalevents/schemas/{schemaId}/versions",
      pathParams: { schemaId: params.schemaId },
    });
  }

  /**
   * Get a specific version of a schema
   *
   * `GET /api/v2/journey/externalevents/schemas/{schemaId}/versions/{versionId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:externalEventsSchema:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas--schemaId--versions--versionId-
   */
  async getJourneyExternaleventsSchemaVersion(params: Journey_getJourneyExternaleventsSchemaVersionParams, options?: RequestOptions): Promise<Schemas.JourneyExternalEventsSchema> {
    return this.http.request<Schemas.JourneyExternalEventsSchema>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/externalevents/schemas/{schemaId}/versions/{versionId}",
      pathParams: { schemaId: params.schemaId, versionId: params.versionId },
    });
  }

  /**
   * Query for flow paths.
   *
   * `POST /api/v2/journey/flows/paths/query`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:flowpaths:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-flows-paths-query
   */
  async postJourneyFlowsPathsQuery(params: Journey_postJourneyFlowsPathsQueryParams = {}, options?: RequestOptions): Promise<Schemas.FlowPaths> {
    return this.http.request<Schemas.FlowPaths>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/flows/paths/query",
      body: params.body,
    });
  }

  /**
   * Deprecated. Retrieve all outcome predictors.
   *
   * Journey Outcomes is being removed. See https://help.genesys.cloud/announcements/genesys-cloud/deprecation-journey-outcomes/
   *
   * `GET /api/v2/journey/outcomes/predictors`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:outcomepredictor:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-outcomes-predictors
   */
  async getJourneyOutcomesPredictors(options?: RequestOptions): Promise<Schemas.OutcomePredictorListing> {
    return this.http.request<Schemas.OutcomePredictorListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/outcomes/predictors",
    });
  }

  /**
   * Deprecated. Create an outcome predictor.
   *
   * Journey Outcomes is being removed. See https://help.genesys.cloud/announcements/genesys-cloud/deprecation-journey-outcomes/
   *
   * `POST /api/v2/journey/outcomes/predictors`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:outcomepredictor:add
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-outcomes-predictors
   */
  async postJourneyOutcomesPredictors(params: Journey_postJourneyOutcomesPredictorsParams = {}, options?: RequestOptions): Promise<Schemas.OutcomePredictor> {
    return this.http.request<Schemas.OutcomePredictor>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/outcomes/predictors",
      body: params.body,
    });
  }

  /**
   * Deprecated. Retrieve a single outcome predictor.
   *
   * Journey Outcomes is being removed. See https://help.genesys.cloud/announcements/genesys-cloud/deprecation-journey-outcomes/
   *
   * `GET /api/v2/journey/outcomes/predictors/{predictorId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:outcomepredictor:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-outcomes-predictors--predictorId-
   */
  async getJourneyOutcomesPredictor(params: Journey_getJourneyOutcomesPredictorParams, options?: RequestOptions): Promise<Schemas.OutcomePredictor> {
    return this.http.request<Schemas.OutcomePredictor>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/outcomes/predictors/{predictorId}",
      pathParams: { predictorId: params.predictorId },
    });
  }

  /**
   * Deprecated. Delete an outcome predictor.
   *
   * Journey Outcomes is being removed. See https://help.genesys.cloud/announcements/genesys-cloud/deprecation-journey-outcomes/
   *
   * `DELETE /api/v2/journey/outcomes/predictors/{predictorId}`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:outcomepredictor:delete
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-outcomes-predictors--predictorId-
   */
  async deleteJourneyOutcomesPredictor(params: Journey_deleteJourneyOutcomesPredictorParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/journey/outcomes/predictors/{predictorId}",
      pathParams: { predictorId: params.predictorId },
    });
  }

  /**
   * Retrieve all segments.
   *
   * `GET /api/v2/journey/segments`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:segment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-segments
   */
  async getJourneySegments(params: Journey_getJourneySegmentsParams = {}, options?: RequestOptions): Promise<Schemas.SegmentListing> {
    return this.http.request<Schemas.SegmentListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/segments",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { segmentIds: "multi", queryFields: "multi", displayNames: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a segment.
   *
   * `POST /api/v2/journey/segments`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:segment:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-segments
   */
  async postJourneySegments(params: Journey_postJourneySegmentsParams = {}, options?: RequestOptions): Promise<Schemas.JourneySegment> {
    return this.http.request<Schemas.JourneySegment>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/segments",
      body: params.body,
    });
  }

  /**
   * Retrieve a single segment.
   *
   * `GET /api/v2/journey/segments/{segmentId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:segment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-segments--segmentId-
   */
  async getJourneySegment(params: Journey_getJourneySegmentParams, options?: RequestOptions): Promise<Schemas.JourneySegment> {
    return this.http.request<Schemas.JourneySegment>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/segments/{segmentId}",
      pathParams: { segmentId: params.segmentId },
    });
  }

  /**
   * Update a segment.
   *
   * `PATCH /api/v2/journey/segments/{segmentId}`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:segment:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-segments--segmentId-
   */
  async patchJourneySegment(params: Journey_patchJourneySegmentParams, options?: RequestOptions): Promise<Schemas.JourneySegment> {
    return this.http.request<Schemas.JourneySegment>({
      ...options,
      method: "PATCH",
      path: "/api/v2/journey/segments/{segmentId}",
      pathParams: { segmentId: params.segmentId },
      body: params.body,
    });
  }

  /**
   * Delete a segment.
   *
   * `DELETE /api/v2/journey/segments/{segmentId}`
   * OAuth Scopes: journey
   * Permissions (ANY): journey:segment:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-segments--segmentId-
   */
  async deleteJourneySegment(params: Journey_deleteJourneySegmentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/journey/segments/{segmentId}",
      pathParams: { segmentId: params.segmentId },
    });
  }

  /**
   * Retrieve a single session.
   *
   * `GET /api/v2/journey/sessions/{sessionId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): externalContacts:session:view, journey:session:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-sessions--sessionId-
   */
  async getJourneySession(params: Journey_getJourneySessionParams, options?: RequestOptions): Promise<Schemas.Session> {
    return this.http.request<Schemas.Session>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/sessions/{sessionId}",
      pathParams: { sessionId: params.sessionId },
    });
  }

  /**
   * Retrieve all events for a given session.
   *
   * `GET /api/v2/journey/sessions/{sessionId}/events`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:event:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-sessions--sessionId--events
   */
  async getJourneySessionEvents(params: Journey_getJourneySessionEventsParams, options?: RequestOptions): Promise<Schemas.EventListing> {
    return this.http.request<Schemas.EventListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/sessions/{sessionId}/events",
      pathParams: { sessionId: params.sessionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Deprecated. Retrieve latest outcome score associated with a session for all outcomes.
   *
   * Journey Outcomes is being removed. See https://help.genesys.cloud/announcements/genesys-cloud/deprecation-journey-outcomes/
   *
   * `GET /api/v2/journey/sessions/{sessionId}/outcomescores`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ANY): journey:outcomescores:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-sessions--sessionId--outcomescores
   */
  async getJourneySessionOutcomescores(params: Journey_getJourneySessionOutcomescoresParams, options?: RequestOptions): Promise<Schemas.OutcomeScoresResult> {
    return this.http.request<Schemas.OutcomeScoresResult>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/sessions/{sessionId}/outcomescores",
      pathParams: { sessionId: params.sessionId },
    });
  }

  /**
   * Get a list of Journey Views
   *
   * `GET /api/v2/journey/views`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:views:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views
   */
  async getJourneyViews(params: Journey_getJourneyViewsParams = {}, options?: RequestOptions): Promise<Schemas.JourneyViewListing> {
    return this.http.request<Schemas.JourneyViewListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new Journey View
   *
   * `POST /api/v2/journey/views`
   * OAuth Scopes: journey
   * Permissions (ALL): journey:views:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views
   */
  async postJourneyViews(params: Journey_postJourneyViewsParams, options?: RequestOptions): Promise<Schemas.JourneyView> {
    return this.http.request<Schemas.JourneyView>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/views",
      body: params.body,
    });
  }

  /**
   * Get details about the data available for journey queries including oldest and newest event dates
   *
   * `GET /api/v2/journey/views/data/details`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:dataDetails:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-data-details
   */
  async getJourneyViewsDataDetails(options?: RequestOptions): Promise<Schemas.DataRange> {
    return this.http.request<Schemas.DataRange>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/data/details",
    });
  }

  /**
   * Get effort score data
   *
   * `GET /api/v2/journey/views/effort/scores`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:viewsEffort:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-effort-scores
   */
  async getJourneyViewsEffortScores(params: Journey_getJourneyViewsEffortScoresParams = {}, options?: RequestOptions): Promise<Schemas.EffortScoreResponse> {
    return this.http.request<Schemas.EffortScoreResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/effort/scores",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Validate whether an encoding exist for a label/value combination.
   *
   * True indicates a valid encoding
   *
   * `POST /api/v2/journey/views/encodings/validate`
   * OAuth Scopes: journey
   * Permissions (ALL): journey:viewsEncodings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views-encodings-validate
   */
  async postJourneyViewsEncodingsValidate(params: Journey_postJourneyViewsEncodingsValidateParams = {}, options?: RequestOptions): Promise<Schemas.EntityListing> {
    return this.http.request<Schemas.EntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/views/encodings/validate",
      body: params.body,
    });
  }

  /**
   * Get a list of Event Definitions
   *
   * `GET /api/v2/journey/views/eventdefinitions`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:eventDefinition:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-eventdefinitions
   */
  async getJourneyViewsEventdefinitions(options?: RequestOptions): Promise<Schemas.JourneyEventDefinitionListing> {
    return this.http.request<Schemas.JourneyEventDefinitionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/eventdefinitions",
    });
  }

  /**
   * Get external events for journey views
   *
   * `GET /api/v2/journey/views/eventdefinitions/external`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:externalEvents:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-eventdefinitions-external
   */
  async getJourneyViewsEventdefinitionsExternal(options?: RequestOptions): Promise<Schemas.GetExternalEventsResponse> {
    return this.http.request<Schemas.GetExternalEventsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/eventdefinitions/external",
    });
  }

  /**
   * Get changes in external event definitions
   *
   * `GET /api/v2/journey/views/eventdefinitions/external/changes`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:externalEvents:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-eventdefinitions-external-changes
   */
  async getJourneyViewsEventdefinitionsExternalChanges(options?: RequestOptions): Promise<Schemas.ExternalEventChangesResponse> {
    return this.http.request<Schemas.ExternalEventChangesResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/eventdefinitions/external/changes",
    });
  }

  /**
   * Get an Event Definition
   *
   * `GET /api/v2/journey/views/eventdefinitions/{eventDefinitionId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:eventDefinition:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-eventdefinitions--eventDefinitionId-
   */
  async getJourneyViewsEventdefinition(params: Journey_getJourneyViewsEventdefinitionParams, options?: RequestOptions): Promise<Schemas.JourneyEventDefinition> {
    return this.http.request<Schemas.JourneyEventDefinition>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/eventdefinitions/{eventDefinitionId}",
      pathParams: { eventDefinitionId: params.eventDefinitionId },
    });
  }

  /**
   * Update external event for journey views
   *
   * `PUT /api/v2/journey/views/eventdefinitions/{eventDefinitionId}`
   * OAuth Scopes: journey
   * Permissions (ALL): journey:externalEvents:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-views-eventdefinitions--eventDefinitionId-
   */
  async putJourneyViewsEventdefinition(params: Journey_putJourneyViewsEventdefinitionParams, options?: RequestOptions): Promise<Schemas.UpdateExternalEventResponse> {
    return this.http.request<Schemas.UpdateExternalEventResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/journey/views/eventdefinitions/{eventDefinitionId}",
      pathParams: { eventDefinitionId: params.eventDefinitionId },
      body: params.body,
    });
  }

  /**
   * Activate external event for journey views
   *
   * `PUT /api/v2/journey/views/eventdefinitions/{eventDefinitionId}/activate`
   * OAuth Scopes: journey
   * Permissions (ALL): journey:externalEvents:activate
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-views-eventdefinitions--eventDefinitionId--activate
   */
  async putJourneyViewsEventdefinitionActivate(params: Journey_putJourneyViewsEventdefinitionActivateParams, options?: RequestOptions): Promise<Schemas.ActivateExternalEventResponse> {
    return this.http.request<Schemas.ActivateExternalEventResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/journey/views/eventdefinitions/{eventDefinitionId}/activate",
      pathParams: { eventDefinitionId: params.eventDefinitionId },
      body: params.body,
    });
  }

  /**
   * Get the jobs for an organization.
   *
   * `GET /api/v2/journey/views/jobs`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:viewsJobs:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-jobs
   */
  async getJourneyViewsJobs(params: Journey_getJourneyViewsJobsParams = {}, options?: RequestOptions): Promise<Schemas.JourneyViewJobListing> {
    return this.http.request<Schemas.JourneyViewJobListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/jobs",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get my jobs
   *
   * `GET /api/v2/journey/views/jobs/me`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:viewsJobs:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-jobs-me
   */
  async getJourneyViewsJobsMe(params: Journey_getJourneyViewsJobsMeParams = {}, options?: RequestOptions): Promise<Schemas.JourneyViewJobListing> {
    return this.http.request<Schemas.JourneyViewJobListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/jobs/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the journey schedules for an organization.
   *
   * `GET /api/v2/journey/views/schedules`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:viewsSchedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-schedules
   */
  async getJourneyViewsSchedules(params: Journey_getJourneyViewsSchedulesParams = {}, options?: RequestOptions): Promise<Schemas.JourneyViewScheduleListing> {
    return this.http.request<Schemas.JourneyViewScheduleListing>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/schedules",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Journey View by ID
   *
   * returns the latest version
   *
   * `GET /api/v2/journey/views/{viewId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:views:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId-
   */
  async getJourneyView(params: Journey_getJourneyViewParams, options?: RequestOptions): Promise<Schemas.JourneyView> {
    return this.http.request<Schemas.JourneyView>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/{viewId}",
      pathParams: { viewId: params.viewId },
    });
  }

  /**
   * Delete a Journey View by ID
   *
   * deletes all versions
   *
   * `DELETE /api/v2/journey/views/{viewId}`
   * OAuth Scopes: journey
   * Permissions (ALL): journey:views:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-views--viewId-
   */
  async deleteJourneyView(params: Journey_deleteJourneyViewParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/journey/views/{viewId}",
      pathParams: { viewId: params.viewId },
    });
  }

  /**
   * Get the Schedule for a JourneyView
   *
   * `GET /api/v2/journey/views/{viewId}/schedules`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:viewsSchedule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--schedules
   */
  async getJourneyViewSchedules(params: Journey_getJourneyViewSchedulesParams, options?: RequestOptions): Promise<Schemas.JourneyViewSchedule> {
    return this.http.request<Schemas.JourneyViewSchedule>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/{viewId}/schedules",
      pathParams: { viewId: params.viewId },
    });
  }

  /**
   * Add a new Schedule to a JourneyView
   *
   * `POST /api/v2/journey/views/{viewId}/schedules`
   * OAuth Scopes: journey
   * Permissions (ALL): journey:viewsSchedule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views--viewId--schedules
   */
  async postJourneyViewSchedules(params: Journey_postJourneyViewSchedulesParams, options?: RequestOptions): Promise<Schemas.JourneyViewSchedule> {
    return this.http.request<Schemas.JourneyViewSchedule>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/views/{viewId}/schedules",
      pathParams: { viewId: params.viewId },
      body: params.body,
    });
  }

  /**
   * Update the Schedule for a JourneyView
   *
   * `PUT /api/v2/journey/views/{viewId}/schedules`
   * OAuth Scopes: journey
   * Permissions (ALL): journey:viewsSchedule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-views--viewId--schedules
   */
  async putJourneyViewSchedules(params: Journey_putJourneyViewSchedulesParams, options?: RequestOptions): Promise<Schemas.JourneyViewSchedule> {
    return this.http.request<Schemas.JourneyViewSchedule>({
      ...options,
      method: "PUT",
      path: "/api/v2/journey/views/{viewId}/schedules",
      pathParams: { viewId: params.viewId },
      body: params.body,
    });
  }

  /**
   * Delete the Schedule of a JourneyView
   *
   * `DELETE /api/v2/journey/views/{viewId}/schedules`
   * OAuth Scopes: journey
   * Permissions (ALL): journey:viewsSchedule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-views--viewId--schedules
   */
  async deleteJourneyViewSchedules(params: Journey_deleteJourneyViewSchedulesParams, options?: RequestOptions): Promise<Schemas.JourneyViewSchedule | void> {
    return this.http.request<Schemas.JourneyViewSchedule | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/journey/views/{viewId}/schedules",
      pathParams: { viewId: params.viewId },
    });
  }

  /**
   * Update a Journey View by ID
   *
   * creates a new version
   *
   * `POST /api/v2/journey/views/{viewId}/versions`
   * OAuth Scopes: journey
   * Permissions (ALL): journey:views:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views--viewId--versions
   */
  async postJourneyViewVersions(params: Journey_postJourneyViewVersionsParams, options?: RequestOptions): Promise<Schemas.JourneyView> {
    return this.http.request<Schemas.JourneyView>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/views/{viewId}/versions",
      pathParams: { viewId: params.viewId },
      body: params.body,
    });
  }

  /**
   * Submit a job request for a journey view version.
   *
   * `POST /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs`
   * OAuth Scopes: journey
   * Permissions (ALL): journey:viewsJobs:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views--viewId--versions--journeyVersionId--jobs
   */
  async postJourneyViewVersionJobs(params: Journey_postJourneyViewVersionJobsParams, options?: RequestOptions): Promise<Schemas.JourneyViewJob> {
    return this.http.request<Schemas.JourneyViewJob>({
      ...options,
      method: "POST",
      path: "/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs",
      pathParams: { viewId: params.viewId, journeyVersionId: params.journeyVersionId },
    });
  }

  /**
   * Get the latest job of a journey view version.
   *
   * `GET /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/latest`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:viewsJobs:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyVersionId--jobs-latest
   */
  async getJourneyViewVersionJobsLatest(params: Journey_getJourneyViewVersionJobsLatestParams, options?: RequestOptions): Promise<Schemas.JourneyViewJob> {
    return this.http.request<Schemas.JourneyViewJob>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/latest",
      pathParams: { viewId: params.viewId, journeyVersionId: params.journeyVersionId },
    });
  }

  /**
   * Get the job for a journey view version.
   *
   * `GET /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:viewsJobs:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyVersionId--jobs--jobId-
   */
  async getJourneyViewVersionJob(params: Journey_getJourneyViewVersionJobParams, options?: RequestOptions): Promise<Schemas.JourneyViewJob> {
    return this.http.request<Schemas.JourneyViewJob>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}",
      pathParams: { viewId: params.viewId, journeyVersionId: params.journeyVersionId, jobId: params.jobId },
    });
  }

  /**
   * Update the job for a journey view version. Only the status can be changed and only to Cancelled
   *
   * `PATCH /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}`
   * OAuth Scopes: journey
   * Permissions (ALL): journey:viewsJobs:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-views--viewId--versions--journeyVersionId--jobs--jobId-
   */
  async patchJourneyViewVersionJob(params: Journey_patchJourneyViewVersionJobParams, options?: RequestOptions): Promise<Schemas.JourneyViewJob> {
    return this.http.request<Schemas.JourneyViewJob>({
      ...options,
      method: "PATCH",
      path: "/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}",
      pathParams: { viewId: params.viewId, journeyVersionId: params.journeyVersionId, jobId: params.jobId },
      body: params.body,
    });
  }

  /**
   * Get the chart result associated with a journey view job.
   *
   * `GET /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}/results/charts/{chartId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:viewsResults:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyVersionId--jobs--jobId--results-charts--chartId-
   */
  async getJourneyViewVersionJobResultsChart(params: Journey_getJourneyViewVersionJobResultsChartParams, options?: RequestOptions): Promise<Schemas.JourneyViewChartResult> {
    return this.http.request<Schemas.JourneyViewChartResult>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}/results/charts/{chartId}",
      pathParams: { viewId: params.viewId, journeyVersionId: params.journeyVersionId, jobId: params.jobId, chartId: params.chartId },
    });
  }

  /**
   * Get a Chart by ID
   *
   * returns the latest version
   *
   * `GET /api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/charts/{chartId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:views:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyViewVersion--charts--chartId-
   */
  async getJourneyViewVersionChart(params: Journey_getJourneyViewVersionChartParams, options?: RequestOptions): Promise<Schemas.JourneyViewChart> {
    return this.http.request<Schemas.JourneyViewChart>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/charts/{chartId}",
      pathParams: { viewId: params.viewId, journeyViewVersion: params.journeyViewVersion, chartId: params.chartId },
    });
  }

  /**
   * Get a Chart by ID and version
   *
   * `GET /api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/charts/{chartId}/versions/{chartVersion}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:views:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyViewVersion--charts--chartId--versions--chartVersion-
   */
  async getJourneyViewVersionChartVersion(params: Journey_getJourneyViewVersionChartVersionParams, options?: RequestOptions): Promise<Schemas.JourneyViewChart> {
    return this.http.request<Schemas.JourneyViewChart>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/charts/{chartId}/versions/{chartVersion}",
      pathParams: { viewId: params.viewId, journeyViewVersion: params.journeyViewVersion, chartId: params.chartId, chartVersion: params.chartVersion },
    });
  }

  /**
   * Get the result of a job for a journey view version.
   *
   * `GET /api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/jobs/{jobId}/results`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:viewsResults:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyViewVersion--jobs--jobId--results
   */
  async getJourneyViewVersionJobResults(params: Journey_getJourneyViewVersionJobResultsParams, options?: RequestOptions): Promise<Schemas.JourneyViewResult> {
    return this.http.request<Schemas.JourneyViewResult>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/jobs/{jobId}/results",
      pathParams: { viewId: params.viewId, journeyViewVersion: params.journeyViewVersion, jobId: params.jobId },
    });
  }

  /**
   * Get a Journey View by ID and version
   *
   * `GET /api/v2/journey/views/{viewId}/versions/{versionId}`
   * OAuth Scopes: journey, journey:readonly
   * Permissions (ALL): journey:views:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--versionId-
   */
  async getJourneyViewVersion(params: Journey_getJourneyViewVersionParams, options?: RequestOptions): Promise<Schemas.JourneyView> {
    return this.http.request<Schemas.JourneyView>({
      ...options,
      method: "GET",
      path: "/api/v2/journey/views/{viewId}/versions/{versionId}",
      pathParams: { viewId: params.viewId, versionId: params.versionId },
    });
  }

  /**
   * Update a Journey View by ID and version
   *
   * does not create a new version
   *
   * `PUT /api/v2/journey/views/{viewId}/versions/{versionId}`
   * OAuth Scopes: journey
   * Permissions (ALL): journey:views:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-views--viewId--versions--versionId-
   */
  async putJourneyViewVersion(params: Journey_putJourneyViewVersionParams, options?: RequestOptions): Promise<Schemas.JourneyView> {
    return this.http.request<Schemas.JourneyView>({
      ...options,
      method: "PUT",
      path: "/api/v2/journey/views/{viewId}/versions/{versionId}",
      pathParams: { viewId: params.viewId, versionId: params.versionId },
      body: params.body,
    });
  }

}
