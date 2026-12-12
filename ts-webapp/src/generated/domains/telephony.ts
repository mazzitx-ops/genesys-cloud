/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Telephony (telephony)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Telephony_putTelephonyAgentsGreetingsMeParams {
  /** Agent Greeting */
  body: Schemas.SelfAgentGreeting;
}

export interface Telephony_getTelephonyAgentGreetingsParams {
  /** User ID */
  agentId: string;
}

export interface Telephony_putTelephonyAgentGreetingsParams {
  /** User ID */
  agentId: string;
  /** Agent Greeting */
  body: Schemas.AgentGreeting;
}

export interface Telephony_getTelephonyCalleridgroupsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** List of divisionIds on which to filter. */
    divisionId?: string[];
  };
}

export interface Telephony_postTelephonyCalleridgroupsParams {
  /** Caller ID Group */
  body: Schemas.CallerIdGroup;
}

export interface Telephony_getTelephonyCalleridgroupsEffectiveMeParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Telephony_postTelephonyCalleridgroupsSearchParams {
  /** Search request options */
  body: Schemas.CallerIdGroupSearchRequest;
  query?: {
    /** List of divisionIds on which to filter. */
    divisionId?: string[];
  };
}

export interface Telephony_getTelephonyCalleridgroupParams {
  /** caller id group id */
  callerIdGroupId: string;
}

export interface Telephony_putTelephonyCalleridgroupParams {
  /** caller id group id */
  callerIdGroupId: string;
  /** Caller ID Group */
  body: Schemas.CallerIdGroup;
}

export interface Telephony_deleteTelephonyCalleridgroupParams {
  /** caller id group id */
  callerIdGroupId: string;
}

export interface Telephony_getTelephonyCallsMetricsParams {
  query?: {
    /** Flag to indicate metric type to fetch. */
    metricType?: "cloud" | "premises";
  };
}

export interface Telephony_getTelephonyNumbersRoutingParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** numberId */
    numberId?: string;
    /** activeRoutingOrganizationId */
    activeRoutingOrganizationId?: string;
    /** ownerOrganizationId */
    ownerOrganizationId?: string;
    /** status */
    status?: "Normal" | "Redirected" | "Pending";
  };
}

export interface Telephony_postTelephonyNumbersRoutingParams {
  /** drRoutingList */
  body: Schemas.NumberRoutingRequest[];
}

export interface Telephony_postTelephonyNumbersRoutingAllParams {
  /** Value for all routing request body */
  body: Schemas.DisasterRecoveryAllRoutingRequest;
}

export interface Telephony_postTelephonyNumbersRoutingResetParams {
  /** Value for bulk routing request body */
  body: Schemas.NumberRoutingResetOrganizationRequest;
}

export interface Telephony_postTelephonyOrganizationLinkParams {
  /** CreateLinkOrg body */
  body: Schemas.CreateOrganizationLink;
}

export interface Telephony_patchTelephonyOrganizationLinkApproveRequestingOrganizationIdParams {
  /** requestingOrganizationId */
  requestingOrganizationId: string;
  /** Approval request body */
  body: Schemas.OrganizationLinkApprovalRequest;
}

export interface Telephony_deleteTelephonyOrganizationLinkTargetOrganizationIdParams {
  /** targetOrganizationId */
  targetOrganizationId: string;
}

export interface Telephony_getTelephonyPrefixesParams {
  query: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Filter by phone number prefix */
    prefix?: string;
    /** Filter by prefix type */
    type: "Allow" | "Block";
  };
}

export interface Telephony_postTelephonyPrefixesBulkParams {
  /** Bulk save request with list of prefixes */
  body: Schemas.BulkPrefixesRequest;
}

export interface Telephony_getTelephonyPrefixesSimulateCallParams {
  query: {
    /** Phone number to simulate */
    number: string;
  };
}

export interface Telephony_putTelephonySettingsParams {
  /** Telephony */
  body: Schemas.TelephonySettings;
}

export interface Telephony_getTelephonySipmessagesConversationParams {
  /** Conversation id */
  conversationId: string;
}

export interface Telephony_getTelephonySipmessagesConversationHeadersParams {
  /** Conversation id */
  conversationId: string;
  query?: {
    /** comma-separated list of header identifiers to query. e.g. ruri,to,from */
    keys?: string[];
  };
}

export interface Telephony_getTelephonySiptracesParams {
  query: {
    /** unique identification of the placed call */
    callId?: string;
    /** User to who the call was placed */
    toUser?: string;
    /** user who placed the call */
    fromUser?: string;
    /** Unique identification of the conversation */
    conversationId?: string;
    /** Start date of the search. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    dateStart: string;
    /** End date of the search. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    dateEnd: string;
  };
}

export interface Telephony_postTelephonySiptracesDownloadParams {
  body: Schemas.SIPSearchPublicRequest;
}

export interface Telephony_getTelephonySiptracesDownloadDownloadIdParams {
  /** unique id for the downloaded file in S3 */
  downloadId: string;
}

/**
 * Telephony API (32 operations).
 * Telephony providers and configuration
 * @see https://developer.genesys.cloud/telephony/telephony-apis
 */
export class TelephonyApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get the agent's own greetings.
   *
   * `GET /api/v2/telephony/agents/greetings/me`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:selfAgentGreeting:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-agents-greetings-me
   */
  async getTelephonyAgentsGreetingsMe(options?: RequestOptions): Promise<Schemas.SelfAgentGreeting> {
    return this.http.request<Schemas.SelfAgentGreeting>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/agents/greetings/me",
    });
  }

  /**
   * Updates the agent's own greetings.
   *
   * `PUT /api/v2/telephony/agents/greetings/me`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:selfAgentGreeting:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-agents-greetings-me
   */
  async putTelephonyAgentsGreetingsMe(params: Telephony_putTelephonyAgentsGreetingsMeParams, options?: RequestOptions): Promise<Schemas.SelfAgentGreeting> {
    return this.http.request<Schemas.SelfAgentGreeting>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/agents/greetings/me",
      body: params.body,
    });
  }

  /**
   * Get an agent's greetings.
   *
   * `GET /api/v2/telephony/agents/{agentId}/greetings`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:otherAgentGreeting:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-agents--agentId--greetings
   */
  async getTelephonyAgentGreetings(params: Telephony_getTelephonyAgentGreetingsParams, options?: RequestOptions): Promise<Schemas.AgentGreeting> {
    return this.http.request<Schemas.AgentGreeting>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/agents/{agentId}/greetings",
      pathParams: { agentId: params.agentId },
    });
  }

  /**
   * Updates an agent's greetings.
   *
   * `PUT /api/v2/telephony/agents/{agentId}/greetings`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:otherAgentGreeting:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-agents--agentId--greetings
   */
  async putTelephonyAgentGreetings(params: Telephony_putTelephonyAgentGreetingsParams, options?: RequestOptions): Promise<Schemas.AgentGreeting> {
    return this.http.request<Schemas.AgentGreeting>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/agents/{agentId}/greetings",
      pathParams: { agentId: params.agentId },
      body: params.body,
    });
  }

  /**
   * Lists caller id groups.
   *
   * `GET /api/v2/telephony/calleridgroups`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:callerIdGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-calleridgroups
   */
  async getTelephonyCalleridgroups(params: Telephony_getTelephonyCalleridgroupsParams = {}, options?: RequestOptions): Promise<Schemas.CallerIdGroupEntityListing> {
    return this.http.request<Schemas.CallerIdGroupEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/calleridgroups",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Creates a caller id group.
   *
   * `POST /api/v2/telephony/calleridgroups`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:callerIdGroup:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-calleridgroups
   */
  async postTelephonyCalleridgroups(params: Telephony_postTelephonyCalleridgroupsParams, options?: RequestOptions): Promise<Schemas.CallerIdGroup> {
    return this.http.request<Schemas.CallerIdGroup>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/calleridgroups",
      body: params.body,
    });
  }

  /**
   * Gets current user's effective list of caller ids.
   *
   * Caller IDs are aggregated from all assigned caller ID groups, DIDs, and extensions, as well as all directory groups the user is a member of that have the 'includeGroupNumberInUserCallerIdLists' property set to true
   *
   * `GET /api/v2/telephony/calleridgroups/effective/me`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:selfCallerIdGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-calleridgroups-effective-me
   */
  async getTelephonyCalleridgroupsEffectiveMe(params: Telephony_getTelephonyCalleridgroupsEffectiveMeParams = {}, options?: RequestOptions): Promise<Schemas.OwnedCallerIdPagedEntityListing> {
    return this.http.request<Schemas.OwnedCallerIdPagedEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/calleridgroups/effective/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Searches caller id groups.
   *
   * `POST /api/v2/telephony/calleridgroups/search`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:callerIdGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-calleridgroups-search
   */
  async postTelephonyCalleridgroupsSearch(params: Telephony_postTelephonyCalleridgroupsSearchParams, options?: RequestOptions): Promise<Schemas.CallerIdGroupsSearchResponse> {
    return this.http.request<Schemas.CallerIdGroupsSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/calleridgroups/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionId: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Gets a caller id group.
   *
   * `GET /api/v2/telephony/calleridgroups/{callerIdGroupId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:callerIdGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-calleridgroups--callerIdGroupId-
   */
  async getTelephonyCalleridgroup(params: Telephony_getTelephonyCalleridgroupParams, options?: RequestOptions): Promise<Schemas.CallerIdGroup> {
    return this.http.request<Schemas.CallerIdGroup>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/calleridgroups/{callerIdGroupId}",
      pathParams: { callerIdGroupId: params.callerIdGroupId },
    });
  }

  /**
   * Updates a caller id group.
   *
   * `PUT /api/v2/telephony/calleridgroups/{callerIdGroupId}`
   * OAuth Scopes: telephony
   * Permissions (ALL): telephony:callerIdGroup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-calleridgroups--callerIdGroupId-
   */
  async putTelephonyCalleridgroup(params: Telephony_putTelephonyCalleridgroupParams, options?: RequestOptions): Promise<Schemas.CallerIdGroup> {
    return this.http.request<Schemas.CallerIdGroup>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/calleridgroups/{callerIdGroupId}",
      pathParams: { callerIdGroupId: params.callerIdGroupId },
      body: params.body,
    });
  }

  /**
   * Deletes a caller id group.
   *
   * `DELETE /api/v2/telephony/calleridgroups/{callerIdGroupId}`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:callerIdGroup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-calleridgroups--callerIdGroupId-
   */
  async deleteTelephonyCalleridgroup(params: Telephony_deleteTelephonyCalleridgroupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/calleridgroups/{callerIdGroupId}",
      pathParams: { callerIdGroupId: params.callerIdGroupId },
    });
  }

  /**
   * Get the concurrent call metrics for a given organization.
   *
   * `GET /api/v2/telephony/calls/metrics`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:callMetrics:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-calls-metrics
   */
  async getTelephonyCallsMetrics(params: Telephony_getTelephonyCallsMetricsParams = {}, options?: RequestOptions): Promise<Schemas.OrganizationCallMetrics> {
    return this.http.request<Schemas.OrganizationCallMetrics>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/calls/metrics",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieve the list of AWS regions media can stream through.
   *
   * `GET /api/v2/telephony/mediaregions`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-mediaregions
   */
  async getTelephonyMediaregions(options?: RequestOptions): Promise<Schemas.MediaRegions> {
    return this.http.request<Schemas.MediaRegions>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/mediaregions",
    });
  }

  /**
   * Get Number Routings by organizationId
   *
   * `GET /api/v2/telephony/numbers/routing`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ALL): telephony:numberRouting:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-numbers-routing
   */
  async getTelephonyNumbersRouting(params: Telephony_getTelephonyNumbersRoutingParams = {}, options?: RequestOptions): Promise<Schemas.NumberRoutingListing> {
    return this.http.request<Schemas.NumberRoutingListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/numbers/routing",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update the routing of numbers for one or multiple organizations
   *
   * `POST /api/v2/telephony/numbers/routing`
   * OAuth Scopes: telephony
   * Permissions (ALL): telephony:numberRouting:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-numbers-routing
   */
  async postTelephonyNumbersRouting(params: Telephony_postTelephonyNumbersRoutingParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/numbers/routing",
      body: params.body,
    });
  }

  /**
   * Re-route all numbers on an organization
   *
   * `POST /api/v2/telephony/numbers/routing/all`
   * OAuth Scopes: telephony
   * Permissions (ALL): telephony:numberRouting:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-numbers-routing-all
   */
  async postTelephonyNumbersRoutingAll(params: Telephony_postTelephonyNumbersRoutingAllParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/numbers/routing/all",
      body: params.body,
    });
  }

  /**
   * Reset routing for organization
   *
   * `POST /api/v2/telephony/numbers/routing/reset`
   * OAuth Scopes: telephony
   * Permissions (ALL): telephony:numberRouting:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-numbers-routing-reset
   */
  async postTelephonyNumbersRoutingReset(params: Telephony_postTelephonyNumbersRoutingResetParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/numbers/routing/reset",
      body: params.body,
    });
  }

  /**
   * Get organization links
   *
   * `GET /api/v2/telephony/organization/link`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ALL): telephony:organizationLink:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-organization-link
   */
  async getTelephonyOrganizationLink(options?: RequestOptions): Promise<Schemas.OrganizationLinkResponse[]> {
    return this.http.request<Schemas.OrganizationLinkResponse[]>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/organization/link",
    });
  }

  /**
   * Create a link with an organization
   *
   * `POST /api/v2/telephony/organization/link`
   * OAuth Scopes: telephony
   * Permissions (ALL): telephony:organizationLink:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-organization-link
   */
  async postTelephonyOrganizationLink(params: Telephony_postTelephonyOrganizationLinkParams, options?: RequestOptions): Promise<Schemas.OrganizationLink> {
    return this.http.request<Schemas.OrganizationLink>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/organization/link",
      body: params.body,
    });
  }

  /**
   * Approving a requested link
   *
   * `PATCH /api/v2/telephony/organization/link/approve/{requestingOrganizationId}`
   * OAuth Scopes: telephony
   * Permissions (ALL): telephony:organizationLink:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-telephony-organization-link-approve--requestingOrganizationId-
   */
  async patchTelephonyOrganizationLinkApproveRequestingOrganizationId(params: Telephony_patchTelephonyOrganizationLinkApproveRequestingOrganizationIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/telephony/organization/link/approve/{requestingOrganizationId}",
      pathParams: { requestingOrganizationId: params.requestingOrganizationId },
      body: params.body,
    });
  }

  /**
   * Get all the replica regions by primary region
   *
   * `GET /api/v2/telephony/organization/link/regions`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ALL): telephony:organizationLink:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-organization-link-regions
   */
  async getTelephonyOrganizationLinkRegions(options?: RequestOptions): Promise<Schemas.RegionResponse[]> {
    return this.http.request<Schemas.RegionResponse[]>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/organization/link/regions",
    });
  }

  /**
   * Delete a link
   *
   * `DELETE /api/v2/telephony/organization/link/{targetOrganizationId}`
   * OAuth Scopes: telephony
   * Permissions (ALL): telephony:organizationLink:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-organization-link--targetOrganizationId-
   */
  async deleteTelephonyOrganizationLinkTargetOrganizationId(params: Telephony_deleteTelephonyOrganizationLinkTargetOrganizationIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/telephony/organization/link/{targetOrganizationId}",
      pathParams: { targetOrganizationId: params.targetOrganizationId },
    });
  }

  /**
   * Get prefixes
   *
   * `GET /api/v2/telephony/prefixes`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ALL): telephony:prefix:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-prefixes
   */
  async getTelephonyPrefixes(params: Telephony_getTelephonyPrefixesParams, options?: RequestOptions): Promise<Schemas.PrefixListing> {
    return this.http.request<Schemas.PrefixListing>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/prefixes",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Bulk save prefixes
   *
   * `POST /api/v2/telephony/prefixes/bulk`
   * OAuth Scopes: telephony
   * Permissions (ALL): telephony:prefix:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-prefixes-bulk
   */
  async postTelephonyPrefixesBulk(params: Telephony_postTelephonyPrefixesBulkParams, options?: RequestOptions): Promise<Schemas.BulkPrefixesResponse> {
    return this.http.request<Schemas.BulkPrefixesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/prefixes/bulk",
      body: params.body,
    });
  }

  /**
   * Simulate call to test fraud prefix functionality
   *
   * `GET /api/v2/telephony/prefixes/simulate/call`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ALL): telephony:prefix:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-prefixes-simulate-call
   */
  async getTelephonyPrefixesSimulateCall(params: Telephony_getTelephonyPrefixesSimulateCallParams, options?: RequestOptions): Promise<Schemas.CallSimulationResult> {
    return this.http.request<Schemas.CallSimulationResult>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/prefixes/simulate/call",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the global telephony configuration.
   *
   * `GET /api/v2/telephony/settings`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:settings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-settings
   */
  async getTelephonySettings(options?: RequestOptions): Promise<Schemas.TelephonySettings> {
    return this.http.request<Schemas.TelephonySettings>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/settings",
    });
  }

  /**
   * Update the global telephony configuration.
   *
   * `PUT /api/v2/telephony/settings`
   * OAuth Scopes: telephony
   * Permissions (ANY): telephony:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-settings
   */
  async putTelephonySettings(params: Telephony_putTelephonySettingsParams, options?: RequestOptions): Promise<Schemas.TelephonySettings> {
    return this.http.request<Schemas.TelephonySettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/telephony/settings",
      body: params.body,
    });
  }

  /**
   * Get a SIP message.
   *
   * Get the raw form of the SIP message
   *
   * `GET /api/v2/telephony/sipmessages/conversations/{conversationId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ALL): telephony:pcap:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-sipmessages-conversations--conversationId-
   */
  async getTelephonySipmessagesConversation(params: Telephony_getTelephonySipmessagesConversationParams, options?: RequestOptions): Promise<Schemas.Callmessage> {
    return this.http.request<Schemas.Callmessage>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/sipmessages/conversations/{conversationId}",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Get SIP headers.
   *
   * Get parsed SIP headers. Returns specific headers if key query parameters are added.
   *
   * `GET /api/v2/telephony/sipmessages/conversations/{conversationId}/headers`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ALL): telephony:pcap:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-sipmessages-conversations--conversationId--headers
   */
  async getTelephonySipmessagesConversationHeaders(params: Telephony_getTelephonySipmessagesConversationHeadersParams, options?: RequestOptions): Promise<Schemas.Callheader> {
    return this.http.request<Schemas.Callheader>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/sipmessages/conversations/{conversationId}/headers",
      pathParams: { conversationId: params.conversationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { keys: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Fetch SIP metadata
   *
   * Fetch SIP metadata that matches a given parameter. If exactMatch is passed as a parameter only sip records that have exactly that value will be returned. For example, some records contain conversationId but not all relevant records for that call may contain the conversationId so only a partial view of the call will be reflected
   *
   * `GET /api/v2/telephony/siptraces`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ALL): telephony:pcap:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-siptraces
   */
  async getTelephonySiptraces(params: Telephony_getTelephonySiptracesParams, options?: RequestOptions): Promise<Schemas.SipSearchResult> {
    return this.http.request<Schemas.SipSearchResult>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/siptraces",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Request a download of a pcap file to S3
   *
   * `POST /api/v2/telephony/siptraces/download`
   * OAuth Scopes: telephony
   * Permissions (ALL): telephony:pcap:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-siptraces-download
   */
  async postTelephonySiptracesDownload(params: Telephony_postTelephonySiptracesDownloadParams, options?: RequestOptions): Promise<Schemas.SipDownloadResponse> {
    return this.http.request<Schemas.SipDownloadResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/siptraces/download",
      body: params.body,
    });
  }

  /**
   * Get signed S3 URL for a pcap download
   *
   * `GET /api/v2/telephony/siptraces/download/{downloadId}`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ALL): telephony:pcap:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-siptraces-download--downloadId-
   */
  async getTelephonySiptracesDownloadDownloadId(params: Telephony_getTelephonySiptracesDownloadDownloadIdParams, options?: RequestOptions): Promise<Schemas.SignedUrlResponse> {
    return this.http.request<Schemas.SignedUrlResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/siptraces/download/{downloadId}",
      pathParams: { downloadId: params.downloadId },
    });
  }

}
