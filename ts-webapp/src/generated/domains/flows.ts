/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Flows (flows)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Flows_postAnalyticsFlowsActivityQueryParams {
  /** query */
  body: Schemas.FlowActivityQuery;
  query?: {
    /** The desired page size */
    pageSize?: number;
    /** The desired page number */
    pageNumber?: number;
  };
}

export interface Flows_postAnalyticsFlowsAggregatesJobsParams {
  /** query */
  body: Schemas.FlowAsyncAggregationQuery;
}

export interface Flows_getAnalyticsFlowsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Flows_deleteAnalyticsFlowsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface Flows_getAnalyticsFlowsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface Flows_postAnalyticsFlowsAggregatesQueryParams {
  /** query */
  body: Schemas.FlowAggregationQuery;
}

export interface Flows_postAnalyticsFlowsObservationsQueryParams {
  /** query */
  body: Schemas.FlowObservationQuery;
}

/**
 * Flows API (7 operations).
 * IVR Flows
 * @see https://developer.genesys.cloud/analyticsdatamanagement/analytics/aggregate/flow-query
 */
export class FlowsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Query for flow activity observations
   *
   * `POST /api/v2/analytics/flows/activity/query`
   * OAuth Scopes: analytics, analytics:readonly
   * Permissions (ANY): analytics:flowObservation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-activity-query
   */
  async postAnalyticsFlowsActivityQuery(params: Flows_postAnalyticsFlowsActivityQueryParams, options?: RequestOptions): Promise<Schemas.FlowActivityResponse> {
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
  async postAnalyticsFlowsAggregatesJobs(params: Flows_postAnalyticsFlowsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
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
  async getAnalyticsFlowsAggregatesJob(params: Flows_getAnalyticsFlowsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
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
  async deleteAnalyticsFlowsAggregatesJob(params: Flows_deleteAnalyticsFlowsAggregatesJobParams, options?: RequestOptions): Promise<void> {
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
  async getAnalyticsFlowsAggregatesJobResults(params: Flows_getAnalyticsFlowsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.FlowAsyncAggregateQueryResponse> {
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
  async postAnalyticsFlowsAggregatesQuery(params: Flows_postAnalyticsFlowsAggregatesQueryParams, options?: RequestOptions): Promise<Schemas.FlowAggregateQueryResponse> {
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
  async postAnalyticsFlowsObservationsQuery(params: Flows_postAnalyticsFlowsObservationsQueryParams, options?: RequestOptions): Promise<Schemas.FlowObservationQueryResponse> {
    return this.http.request<Schemas.FlowObservationQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/analytics/flows/observations/query",
      body: params.body,
    });
  }

}
