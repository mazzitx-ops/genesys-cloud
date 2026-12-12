/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Search (search)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Search_postConversationsCustomattributesSearchParams {
  /** Search request options */
  body: Schemas.ConversationCustomAttributesSearchRequest;
}

export interface Search_postConversationsParticipantsAttributesSearchParams {
  /** Search request options */
  body: Schemas.ConversationParticipantSearchRequest;
}

export interface Search_getDocumentationGknSearchParams {
  query: {
    /** q64 */
    q64: string;
  };
}

export interface Search_postDocumentationGknSearchParams {
  /** Search request options */
  body: Schemas.GKNDocumentationSearchRequest;
}

export interface Search_getDocumentationSearchParams {
  query: {
    /** q64 */
    q64: string;
  };
}

export interface Search_postDocumentationSearchParams {
  /** Search request options */
  body: Schemas.DocumentationSearchRequest;
}

export interface Search_getGroupsSearchParams {
  query: {
    /** q64 */
    q64: string;
    /** expand */
    expand?: string[];
  };
}

export interface Search_postGroupsSearchParams {
  /** Search request options */
  body: Schemas.GroupSearchRequest;
}

export interface Search_getLocationsSearchParams {
  query: {
    /** q64 */
    q64: string;
    /** Provides more details about a specified resource */
    expand?: ("images" | "addressVerificationDetails")[];
  };
}

export interface Search_postLocationsSearchParams {
  /** Search request options */
  body: Schemas.LocationSearchRequest;
}

export interface Search_getSearchParams {
  query: {
    /** q64 */
    q64: string;
    /** Which fields, if any, to expand */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent" | "callerUser.routingStatus" | "callerUser.primaryPresence" | "callerUser.conversationSummary" | "callerUser.outOfOffice" | "callerUser.geolocation" | "conversations" | "transcription" | "images" | "addressVerificationDetails")[];
    /** profile */
    profile?: boolean;
  };
}

export interface Search_postSearchParams {
  /** Search request options */
  body: Schemas.SearchRequest;
  query?: {
    /** profile */
    profile?: boolean;
  };
}

export interface Search_getSearchSuggestParams {
  query: {
    /** q64 */
    q64: string;
    /** Which fields, if any, to expand */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent" | "callerUser.routingStatus" | "callerUser.primaryPresence" | "callerUser.conversationSummary" | "callerUser.outOfOffice" | "callerUser.geolocation" | "conversations" | "transcription" | "images" | "addressVerificationDetails")[];
    /** profile */
    profile?: boolean;
  };
}

export interface Search_postSearchSuggestParams {
  /** Search request options */
  body: Schemas.SuggestSearchRequest;
  query?: {
    /** profile */
    profile?: boolean;
  };
}

export interface Search_postSpeechandtextanalyticsTranscriptsSearchParams {
  /** Search request options */
  body: Schemas.TranscriptSearchRequest;
}

export interface Search_postTeamsSearchParams {
  /** Search request options */
  body: Schemas.TeamSearchRequest;
}

export interface Search_getTelephonyProvidersEdgesSitesSearchParams {
  query: {
    /** q64 */
    q64: string;
    /** expand */
    expand?: string[];
  };
}

export interface Search_postTelephonyProvidersEdgesSitesSearchParams {
  /** Search request options */
  body: Schemas.SiteSearchRequest;
}

export interface Search_getUsersSearchParams {
  query: {
    /** q64 */
    q64: string;
    /** expand */
    expand?: string[];
    /** integrationPresenceSource */
    integrationPresenceSource?: "MicrosoftTeams" | "ZoomPhone" | "EightByEight" | "RingCentral";
  };
}

export interface Search_postUsersSearchParams {
  /** Search request options */
  body: Schemas.UserSearchRequest;
}

export interface Search_postUsersSearchTeamsAssignParams {
  /** Search request options */
  body: Schemas.UserSearchRequest;
}

export interface Search_getVoicemailSearchParams {
  query: {
    /** q64 */
    q64: string;
    /** expand */
    expand?: string[];
  };
}

export interface Search_postVoicemailSearchParams {
  /** Search request options */
  body: Schemas.VoicemailSearchRequest;
}

/**
 * Search API (23 operations).
 * Search aggregate, users, groups
 * @see https://developer.genesys.cloud/organization/search/
 */
export class SearchApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Search resources.
   *
   * `POST /api/v2/conversations/customattributes/search`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:customAttributes:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-customattributes-search
   */
  async postConversationsCustomattributesSearch(params: Search_postConversationsCustomattributesSearchParams, options?: RequestOptions): Promise<Schemas.JsonSearchResponse> {
    return this.http.request<Schemas.JsonSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/customattributes/search",
      body: params.body,
    });
  }

  /**
   * Search conversations
   *
   * `POST /api/v2/conversations/participants/attributes/search`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:participant:attributesview
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-participants-attributes-search
   */
  async postConversationsParticipantsAttributesSearch(params: Search_postConversationsParticipantsAttributesSearchParams, options?: RequestOptions): Promise<Schemas.JsonCursorSearchResponse> {
    return this.http.request<Schemas.JsonCursorSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/participants/attributes/search",
      body: params.body,
    });
  }

  /**
   * Search gkn documentation using the q64 value returned from a previous search
   *
   * `GET /api/v2/documentation/gkn/search`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-documentation-gkn-search
   */
  async getDocumentationGknSearch(params: Search_getDocumentationGknSearchParams, options?: RequestOptions): Promise<Schemas.GKNDocumentationSearchResponse> {
    return this.http.request<Schemas.GKNDocumentationSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/documentation/gkn/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Search gkn documentation
   *
   * `POST /api/v2/documentation/gkn/search`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-documentation-gkn-search
   */
  async postDocumentationGknSearch(params: Search_postDocumentationGknSearchParams, options?: RequestOptions): Promise<Schemas.GKNDocumentationSearchResponse> {
    return this.http.request<Schemas.GKNDocumentationSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/documentation/gkn/search",
      body: params.body,
    });
  }

  /**
   * Search documentation using the q64 value returned from a previous search
   *
   * `GET /api/v2/documentation/search`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-documentation-search
   */
  async getDocumentationSearch(params: Search_getDocumentationSearchParams, options?: RequestOptions): Promise<Schemas.DocumentationSearchResponse> {
    return this.http.request<Schemas.DocumentationSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/documentation/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Search documentation
   *
   * `POST /api/v2/documentation/search`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-documentation-search
   */
  async postDocumentationSearch(params: Search_postDocumentationSearchParams, options?: RequestOptions): Promise<Schemas.DocumentationSearchResponse> {
    return this.http.request<Schemas.DocumentationSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/documentation/search",
      body: params.body,
    });
  }

  /**
   * Search groups using the q64 value returned from a previous search
   *
   * `GET /api/v2/groups/search`
   * OAuth Scopes: groups, groups:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups-search
   */
  async getGroupsSearch(params: Search_getGroupsSearchParams, options?: RequestOptions): Promise<Schemas.GroupsSearchResponse> {
    return this.http.request<Schemas.GroupsSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/groups/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Search groups
   *
   * `POST /api/v2/groups/search`
   * OAuth Scopes: groups
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-groups-search
   */
  async postGroupsSearch(params: Search_postGroupsSearchParams, options?: RequestOptions): Promise<Schemas.GroupsSearchResponse> {
    return this.http.request<Schemas.GroupsSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/groups/search",
      body: params.body,
    });
  }

  /**
   * Search locations using the q64 value returned from a previous search
   *
   * `GET /api/v2/locations/search`
   * OAuth Scopes: locations, locations:readonly, search:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations-search
   */
  async getLocationsSearch(params: Search_getLocationsSearchParams, options?: RequestOptions): Promise<Schemas.LocationsSearchResponse> {
    return this.http.request<Schemas.LocationsSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/locations/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Search locations
   *
   * `POST /api/v2/locations/search`
   * OAuth Scopes: locations, locations:readonly, search:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-locations-search
   */
  async postLocationsSearch(params: Search_postLocationsSearchParams, options?: RequestOptions): Promise<Schemas.LocationsSearchResponse> {
    return this.http.request<Schemas.LocationsSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/locations/search",
      body: params.body,
    });
  }

  /**
   * Search using the q64 value returned from a previous search.
   *
   * `GET /api/v2/search`
   * OAuth Scopes: search:readonly
   * Permissions (ANY): directory:user:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-search
   */
  async getSearch(params: Search_getSearchParams, options?: RequestOptions): Promise<Schemas.JsonNodeSearchResponse> {
    return this.http.request<Schemas.JsonNodeSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Search resources.
   *
   * `POST /api/v2/search`
   * OAuth Scopes: search:readonly
   * Permissions (ANY): directory:user:view, routing:skill:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-search
   */
  async postSearch(params: Search_postSearchParams, options?: RequestOptions): Promise<Schemas.JsonNodeSearchResponse> {
    return this.http.request<Schemas.JsonNodeSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Suggest resources using the q64 value returned from a previous suggest query.
   *
   * `GET /api/v2/search/suggest`
   * OAuth Scopes: search:readonly
   * Permissions (ANY): directory:user:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-search-suggest
   */
  async getSearchSuggest(params: Search_getSearchSuggestParams, options?: RequestOptions): Promise<Schemas.JsonNodeSearchResponse> {
    return this.http.request<Schemas.JsonNodeSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/search/suggest",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Suggest resources.
   *
   * `POST /api/v2/search/suggest`
   * OAuth Scopes: search:readonly
   * Permissions (ANY): directory:user:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-search-suggest
   */
  async postSearchSuggest(params: Search_postSearchSuggestParams, options?: RequestOptions): Promise<Schemas.JsonNodeSearchResponse> {
    return this.http.request<Schemas.JsonNodeSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/search/suggest",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Search resources.
   *
   * `POST /api/v2/speechandtextanalytics/transcripts/search`
   * OAuth Scopes: analytics, analytics:readonly, speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ANY): analytics:conversationDetail:view, analytics:transcriptcontent:search, recording:recording:view, recording:recordingSegment:view, speechAndTextAnalytics:data:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-transcripts-search
   */
  async postSpeechandtextanalyticsTranscriptsSearch(params: Search_postSpeechandtextanalyticsTranscriptsSearchParams, options?: RequestOptions): Promise<Schemas.JsonSearchResponse> {
    return this.http.request<Schemas.JsonSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/transcripts/search",
      body: params.body,
    });
  }

  /**
   * Search resources.
   *
   * `POST /api/v2/teams/search`
   * OAuth Scopes: groups, groups:readonly
   * Permissions (ANY): groups:team:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-teams-search
   */
  async postTeamsSearch(params: Search_postTeamsSearchParams, options?: RequestOptions): Promise<Schemas.TeamsSearchResponse> {
    return this.http.request<Schemas.TeamsSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/teams/search",
      body: params.body,
    });
  }

  /**
   * Search sites using the q64 value returned from a previous search
   *
   * `GET /api/v2/telephony/providers/edges/sites/search`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all, telephony:sites:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites-search
   */
  async getTelephonyProvidersEdgesSitesSearch(params: Search_getTelephonyProvidersEdgesSitesSearchParams, options?: RequestOptions): Promise<Schemas.SitesSearchResponse> {
    return this.http.request<Schemas.SitesSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/telephony/providers/edges/sites/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Search sites
   *
   * `POST /api/v2/telephony/providers/edges/sites/search`
   * OAuth Scopes: telephony, telephony:readonly
   * Permissions (ANY): telephony:plugin:all, telephony:sites:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-sites-search
   */
  async postTelephonyProvidersEdgesSitesSearch(params: Search_postTelephonyProvidersEdgesSitesSearchParams, options?: RequestOptions): Promise<Schemas.SitesSearchResponse> {
    return this.http.request<Schemas.SitesSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/telephony/providers/edges/sites/search",
      body: params.body,
    });
  }

  /**
   * Search users using the q64 value returned from a previous search
   *
   * `GET /api/v2/users/search`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): directory:user:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-search
   */
  async getUsersSearch(params: Search_getUsersSearchParams, options?: RequestOptions): Promise<Schemas.UsersSearchResponse> {
    return this.http.request<Schemas.UsersSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/users/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Search users
   *
   * `POST /api/v2/users/search`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): directory:user:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-search
   */
  async postUsersSearch(params: Search_postUsersSearchParams, options?: RequestOptions): Promise<Schemas.UsersSearchResponse> {
    return this.http.request<Schemas.UsersSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/users/search",
      body: params.body,
    });
  }

  /**
   * Search users assigned to teams
   *
   * `POST /api/v2/users/search/teams/assign`
   * OAuth Scopes: groups, groups:readonly
   * Permissions (ANY): groups:team:assign
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-search-teams-assign
   */
  async postUsersSearchTeamsAssign(params: Search_postUsersSearchTeamsAssignParams, options?: RequestOptions): Promise<Schemas.UsersSearchResponse> {
    return this.http.request<Schemas.UsersSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/users/search/teams/assign",
      body: params.body,
    });
  }

  /**
   * Search voicemails using the q64 value returned from a previous search
   *
   * `GET /api/v2/voicemail/search`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-search
   */
  async getVoicemailSearch(params: Search_getVoicemailSearchParams, options?: RequestOptions): Promise<Schemas.VoicemailsSearchResponse> {
    return this.http.request<Schemas.VoicemailsSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Search voicemails
   *
   * `POST /api/v2/voicemail/search`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-voicemail-search
   */
  async postVoicemailSearch(params: Search_postVoicemailSearchParams, options?: RequestOptions): Promise<Schemas.VoicemailsSearchResponse> {
    return this.http.request<Schemas.VoicemailsSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/voicemail/search",
      body: params.body,
    });
  }

}
