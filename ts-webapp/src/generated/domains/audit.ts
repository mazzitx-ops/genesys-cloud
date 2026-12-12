/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Audit (audit)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Audit_postAuditsQueryParams {
  /** query */
  body: Schemas.AuditQueryRequest;
}

export interface Audit_postAuditsQueryRealtimeParams {
  /** query */
  body: Schemas.AuditRealtimeQueryRequest;
  query?: {
    /** Which fields, if any, to expand */
    expand?: "user"[];
  };
}

export interface Audit_postAuditsQueryRealtimeRelatedParams {
  /** query */
  body: Schemas.AuditRealtimeRelatedRequest;
  query?: {
    /** Which fields, if any, to expand */
    expand?: "user"[];
  };
}

export interface Audit_getAuditsQueryTransactionIdParams {
  /** Transaction ID */
  transactionId: string;
}

export interface Audit_getAuditsQueryTransactionIdResultsParams {
  /** Transaction ID */
  transactionId: string;
  query?: {
    /** Indicates where to resume query results (not required for first page) */
    cursor?: string;
    /** Indicates maximum number of results in response. Default page size is 25 results. The maximum page size is 500. */
    pageSize?: number;
    /** Which fields, if any, to expand */
    expand?: "user"[];
    /** Result sets with large amounts of data will respond with a download url */
    allowRedirect?: boolean;
  };
}

/**
 * Audit API (7 operations).
 * @see https://developer.genesys.cloud/platform/audit/
 */
export class AuditApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Create audit query execution
   *
   * Use /api/v2/audits/query/servicemapping endpoint for a list of valid values
   *
   * `POST /api/v2/audits/query`
   * OAuth Scopes: audits:readonly
   * Permissions (ALL): audits:audit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-audits-query
   */
  async postAuditsQuery(params: Audit_postAuditsQueryParams, options?: RequestOptions): Promise<Schemas.AuditQueryExecutionStatusResponse> {
    return this.http.request<Schemas.AuditQueryExecutionStatusResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/audits/query",
      body: params.body,
    });
  }

  /**
   * This endpoint will only retrieve 14 days worth of audits for certain services. Please use /query to get a full list and older audits.
   *
   * Use /api/v2/audits/query/realtime/servicemapping endpoint for a list of valid values
   *
   * `POST /api/v2/audits/query/realtime`
   * OAuth Scopes: audits:readonly
   * Permissions (ALL): audits:audit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-audits-query-realtime
   */
  async postAuditsQueryRealtime(params: Audit_postAuditsQueryRealtimeParams, options?: RequestOptions): Promise<Schemas.AuditRealtimeQueryResultsResponse> {
    return this.http.request<Schemas.AuditRealtimeQueryResultsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/audits/query/realtime",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Often a single action results in multiple audits. The endpoint retrieves all audits created by the same action as the given audit id.
   *
   * `POST /api/v2/audits/query/realtime/related`
   * OAuth Scopes: audits:readonly
   * Permissions (ALL): audits:audit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-audits-query-realtime-related
   */
  async postAuditsQueryRealtimeRelated(params: Audit_postAuditsQueryRealtimeRelatedParams, options?: RequestOptions): Promise<Schemas.AuditRealtimeRelatedResultsResponse> {
    return this.http.request<Schemas.AuditRealtimeRelatedResultsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/audits/query/realtime/related",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Get service mapping information used in realtime audits.
   *
   * `GET /api/v2/audits/query/realtime/servicemapping`
   * OAuth Scopes: audits:readonly
   * Permissions (ALL): audits:audit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-audits-query-realtime-servicemapping
   */
  async getAuditsQueryRealtimeServicemapping(options?: RequestOptions): Promise<Schemas.AuditQueryServiceMapping> {
    return this.http.request<Schemas.AuditQueryServiceMapping>({
      ...options,
      method: "GET",
      path: "/api/v2/audits/query/realtime/servicemapping",
    });
  }

  /**
   * Get service mapping information used in audits.
   *
   * `GET /api/v2/audits/query/servicemapping`
   * OAuth Scopes: audits:readonly
   * Permissions (ALL): audits:audit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-audits-query-servicemapping
   */
  async getAuditsQueryServicemapping(options?: RequestOptions): Promise<Schemas.AuditQueryServiceMapping> {
    return this.http.request<Schemas.AuditQueryServiceMapping>({
      ...options,
      method: "GET",
      path: "/api/v2/audits/query/servicemapping",
    });
  }

  /**
   * Get status of audit query execution
   *
   * `GET /api/v2/audits/query/{transactionId}`
   * OAuth Scopes: audits:readonly
   * Permissions (ALL): audits:audit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-audits-query--transactionId-
   */
  async getAuditsQueryTransactionId(params: Audit_getAuditsQueryTransactionIdParams, options?: RequestOptions): Promise<Schemas.AuditQueryExecutionStatusResponse> {
    return this.http.request<Schemas.AuditQueryExecutionStatusResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/audits/query/{transactionId}",
      pathParams: { transactionId: params.transactionId },
    });
  }

  /**
   * Get results of audit query
   *
   * `GET /api/v2/audits/query/{transactionId}/results`
   * OAuth Scopes: audits:readonly
   * Permissions (ALL): audits:audit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-audits-query--transactionId--results
   */
  async getAuditsQueryTransactionIdResults(params: Audit_getAuditsQueryTransactionIdResultsParams, options?: RequestOptions): Promise<Schemas.AuditQueryExecutionResultsResponse> {
    return this.http.request<Schemas.AuditQueryExecutionResultsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/audits/query/{transactionId}/results",
      pathParams: { transactionId: params.transactionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

}
