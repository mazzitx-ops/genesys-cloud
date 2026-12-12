/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Usage (usage)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Usage_postOauthClientUsageQueryParams {
  /** Client ID */
  clientId: string;
  /** Query */
  body: Schemas.ApiUsageClientQuery;
}

export interface Usage_getOauthClientUsageQueryResultParams {
  /** ID of the query execution */
  executionId: string;
  /** Client ID */
  clientId: string;
}

export interface Usage_getOauthClientUsageSummaryParams {
  /** Client ID */
  clientId: string;
  query?: {
    /** Previous number of days to query */
    days?: string;
  };
}

export interface Usage_postUsageAggregatesQueryJobsParams {
  /** Query */
  body: Schemas.OrganizationPublicApiUsageQueryRequest;
}

export interface Usage_getUsageAggregatesQueryJobParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Page size of the results. Max is 1000. */
    pageSize?: number;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
  };
}

export interface Usage_postUsageClientClientIdAggregatesQueryJobsParams {
  /** clientId */
  clientId: string;
  /** Query */
  body: Schemas.ClientPublicApiUsageQueryRequest;
}

export interface Usage_getUsageClientClientIdAggregatesQueryJobParams {
  /** clientId */
  clientId: string;
  /** jobId */
  jobId: string;
  query?: {
    /** Page size of the results. Max is 1000. */
    pageSize?: number;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
  };
}

export interface Usage_postUsageQueryParams {
  /** Query */
  body: Schemas.ApiUsageOrganizationQuery;
}

export interface Usage_getUsageQueryExecutionIdResultsParams {
  /** ID of the query execution */
  executionId: string;
}

export interface Usage_postUsageSimplesearchParams {
  /** SimpleSearch */
  body: Schemas.ApiUsageSimpleSearch;
}

export interface Usage_getUsageSimplesearchExecutionIdResultsParams {
  /** ID of the search execution */
  executionId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned */
    after?: string;
    /** The max number of entities to be returned per request. Maximum page size of 1000 */
    pageSize?: number;
  };
}

/**
 * Usage API (11 operations).
 * View organizational level usage data
 * @see https://developer.genesys.cloud/platform/usage-apis
 */
export class UsageApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Query for OAuth client API usage
   *
   * Deprecated - use POST /api/v2/usage/client/{clientId}/aggregates/query/jobs instead. After calling this method, you will then need to poll for the query results based on the returned execution Id
   *
   * `POST /api/v2/oauth/clients/{clientId}/usage/query`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): oauth:client:view, usage:client:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-oauth-clients--clientId--usage-query
   */
  async postOauthClientUsageQuery(params: Usage_postOauthClientUsageQueryParams, options?: RequestOptions): Promise<Schemas.UsageExecutionResult> {
    return this.http.request<Schemas.UsageExecutionResult>({
      ...options,
      method: "POST",
      path: "/api/v2/oauth/clients/{clientId}/usage/query",
      pathParams: { clientId: params.clientId },
      body: params.body,
    });
  }

  /**
   * Get the results of a usage query
   *
   * Deprecated - use GET /api/v2/usage/client/{clientId}/aggregates/query/jobs/{jobId} instead.
   *
   * `GET /api/v2/oauth/clients/{clientId}/usage/query/results/{executionId}`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): oauth:client:view, usage:client:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-clients--clientId--usage-query-results--executionId-
   */
  async getOauthClientUsageQueryResult(params: Usage_getOauthClientUsageQueryResultParams, options?: RequestOptions): Promise<Schemas.ApiUsageQueryResult> {
    return this.http.request<Schemas.ApiUsageQueryResult>({
      ...options,
      method: "GET",
      path: "/api/v2/oauth/clients/{clientId}/usage/query/results/{executionId}",
      pathParams: { executionId: params.executionId, clientId: params.clientId },
    });
  }

  /**
   * Get a summary of OAuth client API usage
   *
   * Deprecated - use POST /api/v2/usage/client/{clientId}/aggregates/query/jobs instead. After calling this method, you will then need to poll for the query results based on the returned execution Id
   *
   * `GET /api/v2/oauth/clients/{clientId}/usage/summary`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): oauth:client:view, usage:client:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-clients--clientId--usage-summary
   */
  async getOauthClientUsageSummary(params: Usage_getOauthClientUsageSummaryParams, options?: RequestOptions): Promise<Schemas.UsageExecutionResult> {
    return this.http.request<Schemas.UsageExecutionResult>({
      ...options,
      method: "GET",
      path: "/api/v2/oauth/clients/{clientId}/usage/summary",
      pathParams: { clientId: params.clientId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query your organization's public api usage.
   *
   * After calling this method, you will need to save the queryExecutionId from the response and use it in a call to the results endpoint to get the results
   *
   * `POST /api/v2/usage/aggregates/query/jobs`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): usage:organization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-aggregates-query-jobs
   */
  async postUsageAggregatesQueryJobs(params: Usage_postUsageAggregatesQueryJobsParams, options?: RequestOptions): Promise<Schemas.OrganizationUsageQueryResponse> {
    return this.http.request<Schemas.OrganizationUsageQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/usage/aggregates/query/jobs",
      body: params.body,
    });
  }

  /**
   * Get the status and results of the usage query
   *
   * `GET /api/v2/usage/aggregates/query/jobs/{jobId}`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): usage:organization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-aggregates-query-jobs--jobId-
   */
  async getUsageAggregatesQueryJob(params: Usage_getUsageAggregatesQueryJobParams, options?: RequestOptions): Promise<Schemas.OrganizationPublicApiUsageResultsResponse> {
    return this.http.request<Schemas.OrganizationPublicApiUsageResultsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/usage/aggregates/query/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query your client's public api usage.
   *
   * After calling this method, you will need to save the queryExecutionId from the response and use it in a call to the results endpoint to get the results
   *
   * `POST /api/v2/usage/client/{clientId}/aggregates/query/jobs`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): usage:client:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-client--clientId--aggregates-query-jobs
   */
  async postUsageClientClientIdAggregatesQueryJobs(params: Usage_postUsageClientClientIdAggregatesQueryJobsParams, options?: RequestOptions): Promise<Schemas.ClientUsageQueryResponse> {
    return this.http.request<Schemas.ClientUsageQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/usage/client/{clientId}/aggregates/query/jobs",
      pathParams: { clientId: params.clientId },
      body: params.body,
    });
  }

  /**
   * Get the status and results of the usage query
   *
   * `GET /api/v2/usage/client/{clientId}/aggregates/query/jobs/{jobId}`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): usage:client:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-client--clientId--aggregates-query-jobs--jobId-
   */
  async getUsageClientClientIdAggregatesQueryJob(params: Usage_getUsageClientClientIdAggregatesQueryJobParams, options?: RequestOptions): Promise<Schemas.ClientPublicApiUsageResultsResponse> {
    return this.http.request<Schemas.ClientPublicApiUsageResultsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/usage/client/{clientId}/aggregates/query/jobs/{jobId}",
      pathParams: { clientId: params.clientId, jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query organization API Usage -
   *
   * Deprecated - use POST /api/v2/usage/aggregates/query/jobs instead. After calling this method, you will then need to poll for the query results based on the returned execution Id
   *
   * `POST /api/v2/usage/query`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): oauth:client:view, usage:organization:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-query
   */
  async postUsageQuery(params: Usage_postUsageQueryParams, options?: RequestOptions): Promise<Schemas.UsageExecutionResult> {
    return this.http.request<Schemas.UsageExecutionResult>({
      ...options,
      method: "POST",
      path: "/api/v2/usage/query",
      body: params.body,
    });
  }

  /**
   * Get the results of a usage query
   *
   * Deprecated - use GET /api/v2/usage/aggregates/query/jobs/{jobId} instead.
   *
   * `GET /api/v2/usage/query/{executionId}/results`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): oauth:client:view, usage:organization:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-query--executionId--results
   */
  async getUsageQueryExecutionIdResults(params: Usage_getUsageQueryExecutionIdResultsParams, options?: RequestOptions): Promise<Schemas.ApiUsageQueryResult> {
    return this.http.request<Schemas.ApiUsageQueryResult>({
      ...options,
      method: "GET",
      path: "/api/v2/usage/query/{executionId}/results",
      pathParams: { executionId: params.executionId },
    });
  }

  /**
   * Search organization API Usage
   *
   * Deprecated - use POST /api/v2/usage/aggregates/query/jobs instead. After calling this method, you will then need to poll for the query results based on the returned execution Id. The number of records is limited to 20,000 results
   *
   * `POST /api/v2/usage/simplesearch`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): oauth:client:view, usage:simpleSearch:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-simplesearch
   */
  async postUsageSimplesearch(params: Usage_postUsageSimplesearchParams, options?: RequestOptions): Promise<Schemas.UsageExecutionResult> {
    return this.http.request<Schemas.UsageExecutionResult>({
      ...options,
      method: "POST",
      path: "/api/v2/usage/simplesearch",
      body: params.body,
    });
  }

  /**
   * Get the results of a usage search. Number of records to be returned is limited to 20,000 results.
   *
   * Deprecated - use GET /api/v2/usage/aggregates/query/jobs/{jobId} instead.
   *
   * `GET /api/v2/usage/simplesearch/{executionId}/results`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): oauth:client:view, usage:simpleSearch:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-simplesearch--executionId--results
   */
  async getUsageSimplesearchExecutionIdResults(params: Usage_getUsageSimplesearchExecutionIdResultsParams, options?: RequestOptions): Promise<Schemas.ApiUsageQueryResult> {
    return this.http.request<Schemas.ApiUsageQueryResult>({
      ...options,
      method: "GET",
      path: "/api/v2/usage/simplesearch/{executionId}/results",
      pathParams: { executionId: params.executionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
