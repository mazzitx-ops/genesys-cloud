/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Operational Events (operational-events)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface OperationalEvents_postUsageEventsAggregatesQueryParams {
  body?: Schemas.EventAggregatesQueryRequest;
}

export interface OperationalEvents_getUsageEventsDefinitionParams {
  /** EventDefinition id */
  eventDefinitionId: string;
}

export interface OperationalEvents_postUsageEventsQueryParams {
  body?: Schemas.EventQueryRequest;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
  };
}

/**
 * Operational Events API (4 operations).
 * Operational events
 */
export class OperationalEventsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get aggregates for operational events in a timeframe.
   *
   * `POST /api/v2/usage/events/aggregates/query`
   * OAuth Scopes: usage, usage:readonly
   * Permissions (ALL): usage:events:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-events-aggregates-query
   */
  async postUsageEventsAggregatesQuery(params: OperationalEvents_postUsageEventsAggregatesQueryParams = {}, options?: RequestOptions): Promise<Schemas.EventAggregatesResponse> {
    return this.http.request<Schemas.EventAggregatesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/usage/events/aggregates/query",
      body: params.body,
    });
  }

  /**
   * Get all operational event definitions
   *
   * `GET /api/v2/usage/events/definitions`
   * OAuth Scopes: usage, usage:readonly
   * Permissions (ALL): usage:events:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-events-definitions
   */
  async getUsageEventsDefinitions(options?: RequestOptions): Promise<Schemas.EventDefinitionListing> {
    return this.http.request<Schemas.EventDefinitionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/usage/events/definitions",
    });
  }

  /**
   * Get an operational event definition by its id
   *
   * `GET /api/v2/usage/events/definitions/{eventDefinitionId}`
   * OAuth Scopes: usage, usage:readonly
   * Permissions (ALL): usage:events:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-events-definitions--eventDefinitionId-
   */
  async getUsageEventsDefinition(params: OperationalEvents_getUsageEventsDefinitionParams, options?: RequestOptions): Promise<Schemas.EventDefinition> {
    return this.http.request<Schemas.EventDefinition>({
      ...options,
      method: "GET",
      path: "/api/v2/usage/events/definitions/{eventDefinitionId}",
      pathParams: { eventDefinitionId: params.eventDefinitionId },
    });
  }

  /**
   * Query operational events in a timeframe.
   *
   * `POST /api/v2/usage/events/query`
   * OAuth Scopes: usage, usage:readonly
   * Permissions (ALL): usage:events:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-events-query
   */
  async postUsageEventsQuery(params: OperationalEvents_postUsageEventsQueryParams = {}, options?: RequestOptions): Promise<Schemas.EventQueryResponse> {
    return this.http.request<Schemas.EventQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/usage/events/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

}
