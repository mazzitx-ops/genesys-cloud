/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: License (license)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface License_getLicenseDefinitionParams {
  /** ID */
  licenseId: string;
}

export interface License_postLicenseInferParams {
  /** The roleIds to use while inferring licenses */
  body?: string[];
}

export interface License_postLicenseOrganizationParams {
  /** The license assignments to update. */
  body?: Schemas.LicenseBatchAssignmentRequest;
}

export interface License_getLicenseToggleParams {
  /** featureName */
  featureName: string;
}

export interface License_postLicenseToggleParams {
  /** featureName */
  featureName: string;
}

export interface License_getLicenseUsersParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface License_postLicenseUsersParams {
  /** The user IDs to fetch. */
  body?: string[];
}

export interface License_getLicenseUserParams {
  /** ID */
  userId: string;
}

/**
 * License API (9 operations).
 * Per-user platform license assignments
 * @see https://developer.genesys.cloud/organization/license-apis
 */
export class LicenseApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get all PureCloud license definitions available for the organization.
   *
   * `GET /api/v2/license/definitions`
   * OAuth Scopes: license, license:readonly
   * Permissions (ANY): authorization:grant:add, authorization:license:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-definitions
   */
  async getLicenseDefinitions(options?: RequestOptions): Promise<Schemas.LicenseDefinition[]> {
    return this.http.request<Schemas.LicenseDefinition[]>({
      ...options,
      method: "GET",
      path: "/api/v2/license/definitions",
    });
  }

  /**
   * Get PureCloud license definition.
   *
   * `GET /api/v2/license/definitions/{licenseId}`
   * OAuth Scopes: license, license:readonly
   * Permissions (ANY): authorization:grant:add, authorization:license:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-definitions--licenseId-
   */
  async getLicenseDefinition(params: License_getLicenseDefinitionParams, options?: RequestOptions): Promise<Schemas.LicenseDefinition> {
    return this.http.request<Schemas.LicenseDefinition>({
      ...options,
      method: "GET",
      path: "/api/v2/license/definitions/{licenseId}",
      pathParams: { licenseId: params.licenseId },
    });
  }

  /**
   * Get a list of licenses inferred based on a list of roleIds
   *
   * `POST /api/v2/license/infer`
   * OAuth Scopes: license, license:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-license-infer
   */
  async postLicenseInfer(params: License_postLicenseInferParams = {}, options?: RequestOptions): Promise<string[]> {
    return this.http.request<string[]>({
      ...options,
      method: "POST",
      path: "/api/v2/license/infer",
      body: params.body,
    });
  }

  /**
   * Update the organization's license assignments in a batch.
   *
   * `POST /api/v2/license/organization`
   * OAuth Scopes: license
   * Permissions (ANY): authorization:grant:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-license-organization
   */
  async postLicenseOrganization(params: License_postLicenseOrganizationParams = {}, options?: RequestOptions): Promise<Schemas.LicenseUpdateStatus[]> {
    return this.http.request<Schemas.LicenseUpdateStatus[]>({
      ...options,
      method: "POST",
      path: "/api/v2/license/organization",
      body: params.body,
    });
  }

  /**
   * Deprecated - no alternative required. This operation will always return 'true' for requested toggles
   *
   * `GET /api/v2/license/toggles/{featureName}`
   * OAuth Scopes: license, license:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-toggles--featureName-
   */
  async getLicenseToggle(params: License_getLicenseToggleParams, options?: RequestOptions): Promise<Schemas.LicenseOrgToggle> {
    return this.http.request<Schemas.LicenseOrgToggle>({
      ...options,
      method: "GET",
      path: "/api/v2/license/toggles/{featureName}",
      pathParams: { featureName: params.featureName },
    });
  }

  /**
   * Deprecated. No alternative required - this endpoint has no effect
   *
   * `POST /api/v2/license/toggles/{featureName}`
   * OAuth Scopes: license
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-license-toggles--featureName-
   */
  async postLicenseToggle(params: License_postLicenseToggleParams, options?: RequestOptions): Promise<Schemas.LicenseOrgToggle> {
    return this.http.request<Schemas.LicenseOrgToggle>({
      ...options,
      method: "POST",
      path: "/api/v2/license/toggles/{featureName}",
      pathParams: { featureName: params.featureName },
    });
  }

  /**
   * Get a page of users and their licenses
   *
   * Retrieve a page of users in an organization along with the licenses they possess.
   *
   * `GET /api/v2/license/users`
   * OAuth Scopes: license, license:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-users
   */
  async getLicenseUsers(params: License_getLicenseUsersParams = {}, options?: RequestOptions): Promise<Schemas.UserLicensesEntityListing> {
    return this.http.request<Schemas.UserLicensesEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/license/users",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Fetch user licenses in a batch.
   *
   * `POST /api/v2/license/users`
   * OAuth Scopes: license, license:readonly
   * Permissions (ANY): authorization:grant:add, authorization:license:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-license-users
   */
  async postLicenseUsers(params: License_postLicenseUsersParams = {}, options?: RequestOptions): Promise<{ [key: string]: { [key: string]: unknown } }> {
    return this.http.request<{ [key: string]: { [key: string]: unknown } }>({
      ...options,
      method: "POST",
      path: "/api/v2/license/users",
      body: params.body,
    });
  }

  /**
   * Get licenses for specified user.
   *
   * `GET /api/v2/license/users/{userId}`
   * OAuth Scopes: license, license:readonly
   * Permissions (ANY): authorization:grant:add, authorization:license:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-users--userId-
   */
  async getLicenseUser(params: License_getLicenseUserParams, options?: RequestOptions): Promise<Schemas.LicenseUser> {
    return this.http.request<Schemas.LicenseUser>({
      ...options,
      method: "GET",
      path: "/api/v2/license/users/{userId}",
      pathParams: { userId: params.userId },
    });
  }

}
