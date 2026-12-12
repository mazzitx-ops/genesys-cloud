/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Organization (organization)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Organization_getFieldconfigParams {
  query: {
    /** Field type */
    type: "person" | "group" | "org";
  };
}

export interface Organization_patchOrganizationsAuthenticationSettingsParams {
  /** Org settings */
  body: Schemas.OrgAuthSettings;
}

export interface Organization_putOrganizationsEmbeddedintegrationParams {
  /** Whitelist settings */
  body: Schemas.EmbeddedIntegration;
}

export interface Organization_patchOrganizationsFeatureParams {
  /** Organization feature */
  featureName: "realtimeCIC" | "purecloud" | "hipaa" | "ucEnabled" | "pci" | "purecloudVoice" | "xmppFederation" | "chat" | "informalPhotos" | "directory" | "contactCenter" | "unifiedCommunications" | "custserv";
  /** New state of feature */
  body: Schemas.FeatureState;
}

export interface Organization_putOrganizationsIpaddressauthenticationParams {
  /** IP address Whitelist settings */
  body: Schemas.IpAddressAuthentication;
}

export interface Organization_getOrganizationsLimitsChangerequestsParams {
  query?: {
    /** Timestamp indicating the date to begin after when searching for requests. */
    after?: number;
    /** Timestamp indicating the date to end before when searching for requests. */
    before?: number;
    /** Status of the request to be filtered by */
    status?: "Approved" | "Rejected" | "Rollback" | "Pending" | "Open" | "SecondaryApprovalNamespacesAdded" | "ReviewerApproved" | "ReviewerRejected" | "ReviewerRollback" | "ImplementingChange" | "ChangeImplemented" | "ImplementingRollback" | "RollbackImplemented";
    /** Page Size */
    pageSize?: number;
    /** Which fields, if any, to expand. */
    expand?: "statusHistory"[];
  };
}

export interface Organization_getOrganizationsLimitsChangerequestParams {
  /** Unique id for the limit change request */
  requestId: string;
}

export interface Organization_getOrganizationsLimitsNamespacesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Organization_getOrganizationsLimitsNamespaceParams {
  /** The namespace to fetch limits for */
  namespaceName: string;
}

export interface Organization_getOrganizationsLimitsNamespaceDefaultsParams {
  /** The namespace to fetch defaults limits for */
  namespaceName: string;
}

export interface Organization_putOrganizationsMeParams {
  /** Organization */
  body?: Schemas.Organization;
}

export interface Organization_putOrganizationsWhitelistParams {
  /** Whitelist settings */
  body: Schemas.OrgWhitelistSettings;
}

/**
 * Organization API (19 operations).
 * Organization
 * @see https://developer.genesys.cloud/organization/organization/
 */
export class OrganizationApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Fetch field config for an entity type
   *
   * `GET /api/v2/fieldconfig`
   * OAuth Scopes: users, users:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fieldconfig
   */
  async getFieldconfig(params: Organization_getFieldconfigParams, options?: RequestOptions): Promise<Schemas.FieldConfig> {
    return this.http.request<Schemas.FieldConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/fieldconfig",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Gets the organization's settings
   *
   * `GET /api/v2/organizations/authentication/settings`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): directory:organization:admin
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-authentication-settings
   */
  async getOrganizationsAuthenticationSettings(options?: RequestOptions): Promise<Schemas.OrgAuthSettings> {
    return this.http.request<Schemas.OrgAuthSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/organizations/authentication/settings",
    });
  }

  /**
   * Update the organization's settings
   *
   * `PATCH /api/v2/organizations/authentication/settings`
   * OAuth Scopes: organization
   * Permissions (ANY): directory:organization:admin
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-organizations-authentication-settings
   */
  async patchOrganizationsAuthenticationSettings(params: Organization_patchOrganizationsAuthenticationSettingsParams, options?: RequestOptions): Promise<Schemas.OrgAuthSettings> {
    return this.http.request<Schemas.OrgAuthSettings>({
      ...options,
      method: "PATCH",
      path: "/api/v2/organizations/authentication/settings",
      body: params.body,
    });
  }

  /**
   * Get the list of domains that will be allowed to embed PureCloud applications
   *
   * This route is deprecated, please use /api/v2/organizations/authentication/settings instead
   *
   * `GET /api/v2/organizations/embeddedintegration`
   * OAuth Scopes: organization, organization:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-embeddedintegration
   */
  async getOrganizationsEmbeddedintegration(options?: RequestOptions): Promise<Schemas.EmbeddedIntegration> {
    return this.http.request<Schemas.EmbeddedIntegration>({
      ...options,
      method: "GET",
      path: "/api/v2/organizations/embeddedintegration",
    });
  }

  /**
   * Update the list of domains that will be allowed to embed PureCloud applications
   *
   * This route is deprecated, please use /api/v2/organizations/authentication/settings instead
   *
   * `PUT /api/v2/organizations/embeddedintegration`
   * OAuth Scopes: organization
   * Permissions (ANY): directory:organization:admin
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-organizations-embeddedintegration
   */
  async putOrganizationsEmbeddedintegration(params: Organization_putOrganizationsEmbeddedintegrationParams, options?: RequestOptions): Promise<Schemas.EmbeddedIntegration> {
    return this.http.request<Schemas.EmbeddedIntegration>({
      ...options,
      method: "PUT",
      path: "/api/v2/organizations/embeddedintegration",
      body: params.body,
    });
  }

  /**
   * Update organization
   *
   * `PATCH /api/v2/organizations/features/{featureName}`
   * OAuth Scopes: organization
   * Permissions (ANY): directory:organization:admin
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-organizations-features--featureName-
   */
  async patchOrganizationsFeature(params: Organization_patchOrganizationsFeatureParams, options?: RequestOptions): Promise<Schemas.OrganizationFeatures> {
    return this.http.request<Schemas.OrganizationFeatures>({
      ...options,
      method: "PATCH",
      path: "/api/v2/organizations/features/{featureName}",
      pathParams: { featureName: params.featureName },
      body: params.body,
    });
  }

  /**
   * Get organization IP address whitelist settings
   *
   * This route is deprecated, please use /api/v2/organizations/authentication/settings instead
   *
   * `GET /api/v2/organizations/ipaddressauthentication`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): directory:organization:admin
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-ipaddressauthentication
   */
  async getOrganizationsIpaddressauthentication(options?: RequestOptions): Promise<Schemas.IpAddressAuthentication> {
    return this.http.request<Schemas.IpAddressAuthentication>({
      ...options,
      method: "GET",
      path: "/api/v2/organizations/ipaddressauthentication",
    });
  }

  /**
   * Update organization IP address whitelist settings
   *
   * This route is deprecated, please use /api/v2/organizations/authentication/settings instead
   *
   * `PUT /api/v2/organizations/ipaddressauthentication`
   * OAuth Scopes: organization
   * Permissions (ANY): directory:organization:admin
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-organizations-ipaddressauthentication
   */
  async putOrganizationsIpaddressauthentication(params: Organization_putOrganizationsIpaddressauthenticationParams, options?: RequestOptions): Promise<Schemas.IpAddressAuthentication> {
    return this.http.request<Schemas.IpAddressAuthentication>({
      ...options,
      method: "PUT",
      path: "/api/v2/organizations/ipaddressauthentication",
      body: params.body,
    });
  }

  /**
   * Get the available limit change requests
   *
   * Timestamp interval defaults to the last 365 days if both query parameters are omitted. If only one parameter is omitted, the interval will default to a 180 day range in the specified direction.
   *
   * `GET /api/v2/organizations/limits/changerequests`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): limits:organization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-changerequests
   */
  async getOrganizationsLimitsChangerequests(params: Organization_getOrganizationsLimitsChangerequestsParams = {}, options?: RequestOptions): Promise<Schemas.LimitChangeRequestsEntityListing> {
    return this.http.request<Schemas.LimitChangeRequestsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/organizations/limits/changerequests",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a limit change request
   *
   * `GET /api/v2/organizations/limits/changerequests/{requestId}`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): limits:organization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-changerequests--requestId-
   */
  async getOrganizationsLimitsChangerequest(params: Organization_getOrganizationsLimitsChangerequestParams, options?: RequestOptions): Promise<Schemas.LimitChangeRequestDetails> {
    return this.http.request<Schemas.LimitChangeRequestDetails>({
      ...options,
      method: "GET",
      path: "/api/v2/organizations/limits/changerequests/{requestId}",
      pathParams: { requestId: params.requestId },
    });
  }

  /**
   * Get limit documentation
   *
   * `GET /api/v2/organizations/limits/docs`
   * OAuth Scopes: organization, organization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-docs
   */
  async getOrganizationsLimitsDocs(options?: RequestOptions): Promise<Schemas.LimitDocumentation> {
    return this.http.request<Schemas.LimitDocumentation>({
      ...options,
      method: "GET",
      path: "/api/v2/organizations/limits/docs",
    });
  }

  /**
   * Get free trial limit documentation
   *
   * `GET /api/v2/organizations/limits/docs/freetrial`
   * OAuth Scopes: organization, organization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-docs-freetrial
   */
  async getOrganizationsLimitsDocsFreetrial(options?: RequestOptions): Promise<Schemas.FreeTrialLimitDocs> {
    return this.http.request<Schemas.FreeTrialLimitDocs>({
      ...options,
      method: "GET",
      path: "/api/v2/organizations/limits/docs/freetrial",
    });
  }

  /**
   * Get the available limit namespaces
   *
   * `GET /api/v2/organizations/limits/namespaces`
   * OAuth Scopes: organization, organization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-namespaces
   */
  async getOrganizationsLimitsNamespaces(params: Organization_getOrganizationsLimitsNamespacesParams = {}, options?: RequestOptions): Promise<Schemas.PagedNamespaceListing> {
    return this.http.request<Schemas.PagedNamespaceListing>({
      ...options,
      method: "GET",
      path: "/api/v2/organizations/limits/namespaces",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the effective limits in a namespace for an organization
   *
   * `GET /api/v2/organizations/limits/namespaces/{namespaceName}`
   * OAuth Scopes: organization, organization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-namespaces--namespaceName-
   */
  async getOrganizationsLimitsNamespace(params: Organization_getOrganizationsLimitsNamespaceParams, options?: RequestOptions): Promise<Schemas.LimitsEntityListing> {
    return this.http.request<Schemas.LimitsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/organizations/limits/namespaces/{namespaceName}",
      pathParams: { namespaceName: params.namespaceName },
    });
  }

  /**
   * Get the default limits in a namespace for an organization
   *
   * `GET /api/v2/organizations/limits/namespaces/{namespaceName}/defaults`
   * OAuth Scopes: organization, organization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-namespaces--namespaceName--defaults
   */
  async getOrganizationsLimitsNamespaceDefaults(params: Organization_getOrganizationsLimitsNamespaceDefaultsParams, options?: RequestOptions): Promise<Schemas.LimitsEntityListing> {
    return this.http.request<Schemas.LimitsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/organizations/limits/namespaces/{namespaceName}/defaults",
      pathParams: { namespaceName: params.namespaceName },
    });
  }

  /**
   * Get organization.
   *
   * `GET /api/v2/organizations/me`
   * OAuth Scopes: organization, organization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-me
   */
  async getOrganizationsMe(options?: RequestOptions): Promise<Schemas.Organization> {
    return this.http.request<Schemas.Organization>({
      ...options,
      method: "GET",
      path: "/api/v2/organizations/me",
    });
  }

  /**
   * Update organization.
   *
   * `PUT /api/v2/organizations/me`
   * OAuth Scopes: organization
   * Permissions (ANY): directory:organization:admin
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-organizations-me
   */
  async putOrganizationsMe(params: Organization_putOrganizationsMeParams = {}, options?: RequestOptions): Promise<Schemas.Organization> {
    return this.http.request<Schemas.Organization>({
      ...options,
      method: "PUT",
      path: "/api/v2/organizations/me",
      body: params.body,
    });
  }

  /**
   * This route is deprecated, please use /api/v2/organizations/authentication/settings instead
   *
   * `GET /api/v2/organizations/whitelist`
   * OAuth Scopes: organization, organization:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-whitelist
   */
  async getOrganizationsWhitelist(options?: RequestOptions): Promise<Schemas.OrgWhitelistSettings> {
    return this.http.request<Schemas.OrgWhitelistSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/organizations/whitelist",
    });
  }

  /**
   * This route is deprecated, please use /api/v2/organizations/authentication/settings instead
   *
   * `PUT /api/v2/organizations/whitelist`
   * OAuth Scopes: organization
   * Permissions (ANY): directory:organization:admin
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-organizations-whitelist
   */
  async putOrganizationsWhitelist(params: Organization_putOrganizationsWhitelistParams, options?: RequestOptions): Promise<Schemas.OrgWhitelistSettings> {
    return this.http.request<Schemas.OrgWhitelistSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/organizations/whitelist",
      body: params.body,
    });
  }

}
