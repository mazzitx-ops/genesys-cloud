/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Suggest (suggest)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Suggest_getSearchParams {
  query: {
    /** q64 */
    q64: string;
    /** Which fields, if any, to expand */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent" | "callerUser.routingStatus" | "callerUser.primaryPresence" | "callerUser.conversationSummary" | "callerUser.outOfOffice" | "callerUser.geolocation" | "conversations" | "transcription" | "images" | "addressVerificationDetails")[];
    /** profile */
    profile?: boolean;
  };
}

export interface Suggest_postSearchParams {
  /** Search request options */
  body: Schemas.SearchRequest;
  query?: {
    /** profile */
    profile?: boolean;
  };
}

export interface Suggest_getSearchSuggestParams {
  query: {
    /** q64 */
    q64: string;
    /** Which fields, if any, to expand */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent" | "callerUser.routingStatus" | "callerUser.primaryPresence" | "callerUser.conversationSummary" | "callerUser.outOfOffice" | "callerUser.geolocation" | "conversations" | "transcription" | "images" | "addressVerificationDetails")[];
    /** profile */
    profile?: boolean;
  };
}

export interface Suggest_postSearchSuggestParams {
  /** Search request options */
  body: Schemas.SuggestSearchRequest;
  query?: {
    /** profile */
    profile?: boolean;
  };
}

/**
 * Suggest API (4 operations).
 * Search suggest user, group, locations
 */
export class SuggestApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Search using the q64 value returned from a previous search.
   *
   * `GET /api/v2/search`
   * OAuth Scopes: search:readonly
   * Permissions (ANY): directory:user:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-search
   */
  async getSearch(params: Suggest_getSearchParams, options?: RequestOptions): Promise<Schemas.JsonNodeSearchResponse> {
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
  async postSearch(params: Suggest_postSearchParams, options?: RequestOptions): Promise<Schemas.JsonNodeSearchResponse> {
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
  async getSearchSuggest(params: Suggest_getSearchSuggestParams, options?: RequestOptions): Promise<Schemas.JsonNodeSearchResponse> {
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
  async postSearchSuggest(params: Suggest_postSearchSuggestParams, options?: RequestOptions): Promise<Schemas.JsonNodeSearchResponse> {
    return this.http.request<Schemas.JsonNodeSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/search/suggest",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

}
