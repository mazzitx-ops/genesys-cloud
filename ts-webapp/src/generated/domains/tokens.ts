/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Tokens (tokens)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Tokens_getTokensMeParams {
  query?: {
    /** preserveIdleTTL indicates whether the idle token timeout should be reset or preserved. If preserveIdleTTL is true, then TTL value is not reset. If unset or false, the value is reset. */
    preserveIdleTTL?: boolean;
  };
}

export interface Tokens_putTokensTimeoutParams {
  body?: Schemas.IdleTokenTimeout;
}

export interface Tokens_deleteTokenParams {
  /** User ID */
  userId: string;
}

/**
 * Tokens API (6 operations).
 * Authentication Tokens
 * @see https://developer.mypurecloud.com/api/rest/v2/tokens/
 */
export class TokensApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Fetch information about the current token
   *
   * `GET /api/v2/tokens/me`
   * OAuth Scopes: user-basic-info
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-tokens-me
   */
  async getTokensMe(params: Tokens_getTokensMeParams = {}, options?: RequestOptions): Promise<Schemas.TokenInfo> {
    return this.http.request<Schemas.TokenInfo>({
      ...options,
      method: "GET",
      path: "/api/v2/tokens/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Delete auth token used to make the request.
   *
   * `DELETE /api/v2/tokens/me`
   * OAuth Scopes: user-basic-info
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-tokens-me
   */
  async deleteTokensMe(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/tokens/me",
    });
  }

  /**
   * Verify user token
   *
   * `HEAD /api/v2/tokens/me`
   * OAuth Scopes: user-basic-info
   * @see https://developer.genesys.cloud/devapps/api-explorer#head-api-v2-tokens-me
   */
  async headTokensMe(options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "HEAD",
      path: "/api/v2/tokens/me",
    });
  }

  /**
   * Get the current Idle Token Timeout Value
   *
   * `GET /api/v2/tokens/timeout`
   * OAuth Scopes: authorization, authorization:readonly, organization, organization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-tokens-timeout
   */
  async getTokensTimeout(options?: RequestOptions): Promise<Schemas.IdleTokenTimeout> {
    return this.http.request<Schemas.IdleTokenTimeout>({
      ...options,
      method: "GET",
      path: "/api/v2/tokens/timeout",
    });
  }

  /**
   * Update or Enable/Disable the Idle Token Timeout
   *
   * `PUT /api/v2/tokens/timeout`
   * OAuth Scopes: authorization
   * Permissions (ANY): directory:organization:admin
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-tokens-timeout
   */
  async putTokensTimeout(params: Tokens_putTokensTimeoutParams = {}, options?: RequestOptions): Promise<Schemas.IdleTokenTimeout> {
    return this.http.request<Schemas.IdleTokenTimeout>({
      ...options,
      method: "PUT",
      path: "/api/v2/tokens/timeout",
      body: params.body,
    });
  }

  /**
   * Delete all auth tokens for the specified user.
   *
   * `DELETE /api/v2/tokens/{userId}`
   * OAuth Scopes: user-basic-info
   * Permissions (ANY): oauth:token:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-tokens--userId-
   */
  async deleteToken(params: Tokens_deleteTokenParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/tokens/{userId}",
      pathParams: { userId: params.userId },
    });
  }

}
