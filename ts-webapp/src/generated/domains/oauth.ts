/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: OAuth (oauth)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Oauth_getOauthAuthorizationsParams {
  headers?: {
    /** The language in which to display the client descriptions. */
    "Accept-Language"?: string;
  };
}

export interface Oauth_getOauthAuthorizationParams {
  /** The ID of client */
  clientId: string;
  headers?: {
    /** The language in which to display the client descriptions. */
    "Accept-Language"?: string;
  };
}

export interface Oauth_postOauthClientsParams {
  /** Client */
  body: Schemas.OAuthClientRequest;
}

export interface Oauth_getOauthClientParams {
  /** Client ID */
  clientId: string;
}

export interface Oauth_putOauthClientParams {
  /** Client ID */
  clientId: string;
  /** Client */
  body: Schemas.OAuthClientRequest;
}

export interface Oauth_deleteOauthClientParams {
  /** Client ID */
  clientId: string;
}

export interface Oauth_postOauthClientSecretParams {
  /** Client ID */
  clientId: string;
}

export interface Oauth_postOauthClientUsageQueryParams {
  /** Client ID */
  clientId: string;
  /** Query */
  body: Schemas.ApiUsageClientQuery;
}

export interface Oauth_getOauthClientUsageQueryResultParams {
  /** ID of the query execution */
  executionId: string;
  /** Client ID */
  clientId: string;
}

export interface Oauth_getOauthClientUsageSummaryParams {
  /** Client ID */
  clientId: string;
  query?: {
    /** Previous number of days to query */
    days?: string;
  };
}

export interface Oauth_getOauthScopesParams {
  headers?: {
    /** The language with which to display the scope descriptions. */
    "Accept-Language"?: string;
  };
}

export interface Oauth_getOauthScopeParams {
  /** Scope ID */
  scopeId: string;
  headers?: {
    /** The language with which to display the scope description. */
    "Accept-Language"?: string;
  };
}

/**
 * OAuth API (13 operations).
 * OAuth clients, providers
 * @see https://developer.mypurecloud.com/api/rest/v2/oauth/
 */
export class OauthApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * List clients that have been authorized, requested, or revoked by the resource owner
   *
   * `GET /api/v2/oauth/authorizations`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): oauth:client:authorize
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-authorizations
   */
  async getOauthAuthorizations(params: Oauth_getOauthAuthorizationsParams = {}, options?: RequestOptions): Promise<Schemas.OAuthAuthorizationListing> {
    return this.http.request<Schemas.OAuthAuthorizationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/oauth/authorizations",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * Get a client that is authorized by the resource owner
   *
   * `GET /api/v2/oauth/authorizations/{clientId}`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): oauth:client:authorize
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-authorizations--clientId-
   */
  async getOauthAuthorization(params: Oauth_getOauthAuthorizationParams, options?: RequestOptions): Promise<Schemas.OAuthAuthorization> {
    return this.http.request<Schemas.OAuthAuthorization>({
      ...options,
      method: "GET",
      path: "/api/v2/oauth/authorizations/{clientId}",
      pathParams: { clientId: params.clientId },
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * The list of OAuth clients
   *
   * `GET /api/v2/oauth/clients`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): oauth:client:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-clients
   */
  async getOauthClients(options?: RequestOptions): Promise<Schemas.OAuthClientEntityListing> {
    return this.http.request<Schemas.OAuthClientEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/oauth/clients",
    });
  }

  /**
   * Create OAuth client
   *
   * The OAuth Grant/Client is required in order to create an authentication token and gain access to PureCloud.
   * The preferred authorizedGrantTypes is 'CODE' which requires applications to send a client ID and client secret. This is typically a web server.
   * If the client is unable to secure the client secret then the 'TOKEN' grant type aka IMPLICIT should be used. This is would be for browser or mobile apps.
   * If a client is to be used outside of the context of a user then the 'CLIENT-CREDENTIALS' grant may be used. In this case the client must be granted roles
   * via the 'roleIds' field.
   *
   * `POST /api/v2/oauth/clients`
   * OAuth Scopes: oauth
   * Permissions (ANY): oauth:client:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-oauth-clients
   */
  async postOauthClients(params: Oauth_postOauthClientsParams, options?: RequestOptions): Promise<Schemas.OAuthClient> {
    return this.http.request<Schemas.OAuthClient>({
      ...options,
      method: "POST",
      path: "/api/v2/oauth/clients",
      body: params.body,
    });
  }

  /**
   * Get OAuth Client
   *
   * `GET /api/v2/oauth/clients/{clientId}`
   * OAuth Scopes: oauth, oauth:readonly
   * Permissions (ANY): oauth:client:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-clients--clientId-
   */
  async getOauthClient(params: Oauth_getOauthClientParams, options?: RequestOptions): Promise<Schemas.OAuthClient> {
    return this.http.request<Schemas.OAuthClient>({
      ...options,
      method: "GET",
      path: "/api/v2/oauth/clients/{clientId}",
      pathParams: { clientId: params.clientId },
    });
  }

  /**
   * Update OAuth Client
   *
   * `PUT /api/v2/oauth/clients/{clientId}`
   * OAuth Scopes: oauth
   * Permissions (ANY): oauth:client:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-oauth-clients--clientId-
   */
  async putOauthClient(params: Oauth_putOauthClientParams, options?: RequestOptions): Promise<Schemas.OAuthClient> {
    return this.http.request<Schemas.OAuthClient>({
      ...options,
      method: "PUT",
      path: "/api/v2/oauth/clients/{clientId}",
      pathParams: { clientId: params.clientId },
      body: params.body,
    });
  }

  /**
   * Delete OAuth Client
   *
   * `DELETE /api/v2/oauth/clients/{clientId}`
   * OAuth Scopes: oauth
   * Permissions (ANY): oauth:client:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-oauth-clients--clientId-
   */
  async deleteOauthClient(params: Oauth_deleteOauthClientParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/oauth/clients/{clientId}",
      pathParams: { clientId: params.clientId },
    });
  }

  /**
   * Regenerate Client Secret
   *
   * This operation will set the client secret to a randomly generated cryptographically random value. All clients must be updated with the new secret. This operation should be used with caution.
   *
   * `POST /api/v2/oauth/clients/{clientId}/secret`
   * OAuth Scopes: oauth
   * Permissions (ANY): oauth:client:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-oauth-clients--clientId--secret
   */
  async postOauthClientSecret(params: Oauth_postOauthClientSecretParams, options?: RequestOptions): Promise<Schemas.OAuthClient> {
    return this.http.request<Schemas.OAuthClient>({
      ...options,
      method: "POST",
      path: "/api/v2/oauth/clients/{clientId}/secret",
      pathParams: { clientId: params.clientId },
    });
  }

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
  async postOauthClientUsageQuery(params: Oauth_postOauthClientUsageQueryParams, options?: RequestOptions): Promise<Schemas.UsageExecutionResult> {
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
  async getOauthClientUsageQueryResult(params: Oauth_getOauthClientUsageQueryResultParams, options?: RequestOptions): Promise<Schemas.ApiUsageQueryResult> {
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
  async getOauthClientUsageSummary(params: Oauth_getOauthClientUsageSummaryParams, options?: RequestOptions): Promise<Schemas.UsageExecutionResult> {
    return this.http.request<Schemas.UsageExecutionResult>({
      ...options,
      method: "GET",
      path: "/api/v2/oauth/clients/{clientId}/usage/summary",
      pathParams: { clientId: params.clientId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * The list of OAuth scopes
   *
   * `GET /api/v2/oauth/scopes`
   * OAuth Scopes: oauth, oauth:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-scopes
   */
  async getOauthScopes(params: Oauth_getOauthScopesParams = {}, options?: RequestOptions): Promise<Schemas.OAuthScopeListing> {
    return this.http.request<Schemas.OAuthScopeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/oauth/scopes",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

  /**
   * An OAuth scope
   *
   * `GET /api/v2/oauth/scopes/{scopeId}`
   * OAuth Scopes: oauth, oauth:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-scopes--scopeId-
   */
  async getOauthScope(params: Oauth_getOauthScopeParams, options?: RequestOptions): Promise<Schemas.OAuthScope> {
    return this.http.request<Schemas.OAuthScope>({
      ...options,
      method: "GET",
      path: "/api/v2/oauth/scopes/{scopeId}",
      pathParams: { scopeId: params.scopeId },
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

}
