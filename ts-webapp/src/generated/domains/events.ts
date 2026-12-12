/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Events (events)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Events_postEventsConversationsParams {
  /** batchRequest */
  body: Schemas.BatchConversationEventRequest;
}

export interface Events_postEventsRoutingCustomkpiattributionsParams {
  /** batchRequest */
  body: Schemas.BatchPredictiveRoutingCustomKpiAttributionEventRequest;
}

export interface Events_postEventsUsersPresenceParams {
  /** batchRequest */
  body: Schemas.BatchUserPresenceEventRequest;
}

export interface Events_postEventsUsersRoutingstatusParams {
  /** batchRequest */
  body: Schemas.BatchUserRoutingStatusEventRequest;
}

/**
 * Events API (4 operations).
 * Events
 * @see https://developer.genesys.cloud/api/rest/v2/events/
 */
export class EventsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Publish Conversation Batch Events
   *
   * `POST /api/v2/events/conversations`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:conversation:inject
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-events-conversations
   */
  async postEventsConversations(params: Events_postEventsConversationsParams, options?: RequestOptions): Promise<Schemas.BatchEventResponse> {
    return this.http.request<Schemas.BatchEventResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/events/conversations",
      body: params.body,
    });
  }

  /**
   * Publish Predictive Routing Custom Kpi Attribution Batch Events
   *
   * `POST /api/v2/events/routing/customkpiattributions`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:customKpiAttribution:inject
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-events-routing-customkpiattributions
   */
  async postEventsRoutingCustomkpiattributions(params: Events_postEventsRoutingCustomkpiattributionsParams, options?: RequestOptions): Promise<Schemas.BatchEventResponse> {
    return this.http.request<Schemas.BatchEventResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/events/routing/customkpiattributions",
      body: params.body,
    });
  }

  /**
   * Publish User Presence Status Batch Events
   *
   * `POST /api/v2/events/users/presence`
   * OAuth Scopes: presence
   * Permissions (ANY): presence:userPresence:inject
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-events-users-presence
   */
  async postEventsUsersPresence(params: Events_postEventsUsersPresenceParams, options?: RequestOptions): Promise<Schemas.BatchEventResponse> {
    return this.http.request<Schemas.BatchEventResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/events/users/presence",
      body: params.body,
    });
  }

  /**
   * Publish Agent Routing Status Batch Events
   *
   * `POST /api/v2/events/users/routingstatus`
   * OAuth Scopes: routing
   * Permissions (ANY): routing:routingstatus:inject
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-events-users-routingstatus
   */
  async postEventsUsersRoutingstatus(params: Events_postEventsUsersRoutingstatusParams, options?: RequestOptions): Promise<Schemas.BatchEventResponse> {
    return this.http.request<Schemas.BatchEventResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/events/users/routingstatus",
      body: params.body,
    });
  }

}
