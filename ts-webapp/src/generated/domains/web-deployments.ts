/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Web Deployments (web-deployments)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface WebDeployments_getWebdeploymentsConfigurationsParams {
  query?: {
    /** Number of entities to return. Defaults to 300. */
    pageSize?: string;
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Filter by published status. */
    showOnlyPublished?: boolean;
  };
}

export interface WebDeployments_postWebdeploymentsConfigurationsParams {
  body: Schemas.WebDeploymentConfigurationVersion;
}

export interface WebDeployments_deleteWebdeploymentsConfigurationParams {
  /** The configuration version ID */
  configurationId: string;
}

export interface WebDeployments_getWebdeploymentsConfigurationVersionsParams {
  /** The configuration version ID */
  configurationId: string;
  query?: {
    /** Number of entities to return. Defaults to 300. */
    pageSize?: string;
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
  };
}

export interface WebDeployments_getWebdeploymentsConfigurationVersionsDraftParams {
  /** The configuration version ID */
  configurationId: string;
}

export interface WebDeployments_putWebdeploymentsConfigurationVersionsDraftParams {
  /** The configuration version ID */
  configurationId: string;
  body: Schemas.WebDeploymentConfigurationVersion;
}

export interface WebDeployments_postWebdeploymentsConfigurationVersionsDraftPublishParams {
  /** The configuration version ID */
  configurationId: string;
}

export interface WebDeployments_getWebdeploymentsConfigurationVersionParams {
  /** The configuration version ID */
  configurationId: string;
  /** The version of the configuration to get */
  versionId: string;
}

export interface WebDeployments_getWebdeploymentsDeploymentsParams {
  query?: {
    /** Number of entities to return. Defaults to 300. */
    pageSize?: string;
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** The specified entity attributes will be filled. Comma separated values expected. */
    expand?: ("Configuration" | "SupportedContent" | "identityresolution")[];
  };
}

export interface WebDeployments_postWebdeploymentsDeploymentsParams {
  body: Schemas.WebDeployment;
}

export interface WebDeployments_getWebdeploymentsDeploymentParams {
  /** The deployment ID */
  deploymentId: string;
  query?: {
    /** The specified entity attributes will be filled. Comma separated values expected. */
    expand?: ("supportedContent" | "flowDetails")[];
  };
}

export interface WebDeployments_putWebdeploymentsDeploymentParams {
  /** The deployment ID */
  deploymentId: string;
  body: Schemas.WebDeployment;
}

export interface WebDeployments_deleteWebdeploymentsDeploymentParams {
  /** The deployment ID */
  deploymentId: string;
}

export interface WebDeployments_getWebdeploymentsDeploymentCobrowseSessionIdParams {
  /** WebMessaging deployment ID */
  deploymentId: string;
  /** Cobrowse session id or join code */
  sessionId: string;
}

export interface WebDeployments_deleteWebdeploymentsDeploymentCobrowseSessionIdParams {
  /** WebMessaging deployment ID */
  deploymentId: string;
  /** Cobrowse session id or join code */
  sessionId: string;
}

export interface WebDeployments_getWebdeploymentsDeploymentConfigurationsParams {
  /** The deployment ID */
  deploymentId: string;
  query?: {
    /** Get active configuration on a deployment */
    type?: string;
    /** Expand instructions for the return value */
    expand?: "supportedContent"[];
  };
}

export interface WebDeployments_getWebdeploymentsDeploymentIdentityresolutionParams {
  /** The deployment ID */
  deploymentId: string;
}

export interface WebDeployments_putWebdeploymentsDeploymentIdentityresolutionParams {
  /** The deployment ID */
  deploymentId: string;
  body: Schemas.DeploymentIdentityResolutionConfig;
}

export interface WebDeployments_postWebdeploymentsTokenOauthcodegrantjwtexchangeParams {
  /** webDeploymentsOAuthExchangeRequest */
  body: Schemas.WebDeploymentsOAuthExchangeRequest;
}

export interface WebDeployments_postWebdeploymentsTokenRefreshParams {
  body?: Schemas.WebDeploymentsRefreshJWTRequest;
}

export interface WebDeployments_deleteWebdeploymentsTokenRevokeParams {
  headers?: {
    /** The Customer's journey sessionId. */
    "X-Journey-Session-Id"?: string;
    /** The Customer's journey session type. */
    "X-Journey-Session-Type"?: string;
  };
}

/**
 * Web Deployments API (21 operations).
 * Web Deployments
 * @see https://developer.genesys.cloud/commdigital/digital/webchat/webdeployments-apis
 */
export class WebDeploymentsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * View configuration drafts
   *
   * `GET /api/v2/webdeployments/configurations`
   * OAuth Scopes: webdeployments, webdeployments:readonly
   * Permissions (ALL): webDeployments:configuration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-configurations
   */
  async getWebdeploymentsConfigurations(params: WebDeployments_getWebdeploymentsConfigurationsParams = {}, options?: RequestOptions): Promise<Schemas.WebDeploymentConfigurationVersionEntityListing> {
    return this.http.request<Schemas.WebDeploymentConfigurationVersionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/webdeployments/configurations",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a configuration draft
   *
   * `POST /api/v2/webdeployments/configurations`
   * OAuth Scopes: webdeployments
   * Permissions (ALL): webDeployments:configuration:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-configurations
   */
  async postWebdeploymentsConfigurations(params: WebDeployments_postWebdeploymentsConfigurationsParams, options?: RequestOptions): Promise<Schemas.WebDeploymentConfigurationVersion> {
    return this.http.request<Schemas.WebDeploymentConfigurationVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/webdeployments/configurations",
      body: params.body,
    });
  }

  /**
   * Delete all versions of a configuration
   *
   * `DELETE /api/v2/webdeployments/configurations/{configurationId}`
   * OAuth Scopes: webdeployments
   * Permissions (ALL): webDeployments:configuration:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webdeployments-configurations--configurationId-
   */
  async deleteWebdeploymentsConfiguration(params: WebDeployments_deleteWebdeploymentsConfigurationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/webdeployments/configurations/{configurationId}",
      pathParams: { configurationId: params.configurationId },
    });
  }

  /**
   * Get the versions of a configuration
   *
   * `GET /api/v2/webdeployments/configurations/{configurationId}/versions`
   * OAuth Scopes: webdeployments, webdeployments:readonly
   * Permissions (ALL): webDeployments:configuration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-configurations--configurationId--versions
   */
  async getWebdeploymentsConfigurationVersions(params: WebDeployments_getWebdeploymentsConfigurationVersionsParams, options?: RequestOptions): Promise<Schemas.WebDeploymentConfigurationVersionEntityListing> {
    return this.http.request<Schemas.WebDeploymentConfigurationVersionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/webdeployments/configurations/{configurationId}/versions",
      pathParams: { configurationId: params.configurationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the configuration draft
   *
   * `GET /api/v2/webdeployments/configurations/{configurationId}/versions/draft`
   * OAuth Scopes: webdeployments, webdeployments:readonly
   * Permissions (ALL): webDeployments:configuration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-configurations--configurationId--versions-draft
   */
  async getWebdeploymentsConfigurationVersionsDraft(params: WebDeployments_getWebdeploymentsConfigurationVersionsDraftParams, options?: RequestOptions): Promise<Schemas.WebDeploymentConfigurationVersion> {
    return this.http.request<Schemas.WebDeploymentConfigurationVersion>({
      ...options,
      method: "GET",
      path: "/api/v2/webdeployments/configurations/{configurationId}/versions/draft",
      pathParams: { configurationId: params.configurationId },
    });
  }

  /**
   * Update the configuration draft
   *
   * `PUT /api/v2/webdeployments/configurations/{configurationId}/versions/draft`
   * OAuth Scopes: webdeployments
   * Permissions (ALL): webDeployments:configuration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-webdeployments-configurations--configurationId--versions-draft
   */
  async putWebdeploymentsConfigurationVersionsDraft(params: WebDeployments_putWebdeploymentsConfigurationVersionsDraftParams, options?: RequestOptions): Promise<Schemas.WebDeploymentConfigurationVersion> {
    return this.http.request<Schemas.WebDeploymentConfigurationVersion>({
      ...options,
      method: "PUT",
      path: "/api/v2/webdeployments/configurations/{configurationId}/versions/draft",
      pathParams: { configurationId: params.configurationId },
      body: params.body,
    });
  }

  /**
   * Publish the configuration draft and create a new version
   *
   * `POST /api/v2/webdeployments/configurations/{configurationId}/versions/draft/publish`
   * OAuth Scopes: webdeployments
   * Permissions (ALL): webDeployments:configuration:add, webDeployments:configuration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-configurations--configurationId--versions-draft-publish
   */
  async postWebdeploymentsConfigurationVersionsDraftPublish(params: WebDeployments_postWebdeploymentsConfigurationVersionsDraftPublishParams, options?: RequestOptions): Promise<Schemas.WebDeploymentConfigurationVersion> {
    return this.http.request<Schemas.WebDeploymentConfigurationVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/webdeployments/configurations/{configurationId}/versions/draft/publish",
      pathParams: { configurationId: params.configurationId },
    });
  }

  /**
   * Get a configuration version
   *
   * `GET /api/v2/webdeployments/configurations/{configurationId}/versions/{versionId}`
   * OAuth Scopes: webdeployments, webdeployments:readonly
   * Permissions (ALL): webDeployments:configuration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-configurations--configurationId--versions--versionId-
   */
  async getWebdeploymentsConfigurationVersion(params: WebDeployments_getWebdeploymentsConfigurationVersionParams, options?: RequestOptions): Promise<Schemas.WebDeploymentConfigurationVersion> {
    return this.http.request<Schemas.WebDeploymentConfigurationVersion>({
      ...options,
      method: "GET",
      path: "/api/v2/webdeployments/configurations/{configurationId}/versions/{versionId}",
      pathParams: { configurationId: params.configurationId, versionId: params.versionId },
    });
  }

  /**
   * Get deployments
   *
   * `GET /api/v2/webdeployments/deployments`
   * OAuth Scopes: webdeployments, webdeployments:readonly
   * Permissions (ALL): webDeployments:deployment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments
   */
  async getWebdeploymentsDeployments(params: WebDeployments_getWebdeploymentsDeploymentsParams = {}, options?: RequestOptions): Promise<Schemas.ExpandableWebDeploymentEntityListing> {
    return this.http.request<Schemas.ExpandableWebDeploymentEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/webdeployments/deployments",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a deployment
   *
   * `POST /api/v2/webdeployments/deployments`
   * OAuth Scopes: webdeployments
   * Permissions (ALL): webDeployments:deployment:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-deployments
   */
  async postWebdeploymentsDeployments(params: WebDeployments_postWebdeploymentsDeploymentsParams, options?: RequestOptions): Promise<Schemas.WebDeployment> {
    return this.http.request<Schemas.WebDeployment>({
      ...options,
      method: "POST",
      path: "/api/v2/webdeployments/deployments",
      body: params.body,
    });
  }

  /**
   * Get a deployment
   *
   * `GET /api/v2/webdeployments/deployments/{deploymentId}`
   * OAuth Scopes: webdeployments, webdeployments:readonly
   * Permissions (ALL): webDeployments:deployment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments--deploymentId-
   */
  async getWebdeploymentsDeployment(params: WebDeployments_getWebdeploymentsDeploymentParams, options?: RequestOptions): Promise<Schemas.WebDeployment> {
    return this.http.request<Schemas.WebDeployment>({
      ...options,
      method: "GET",
      path: "/api/v2/webdeployments/deployments/{deploymentId}",
      pathParams: { deploymentId: params.deploymentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a deployment
   *
   * `PUT /api/v2/webdeployments/deployments/{deploymentId}`
   * OAuth Scopes: webdeployments
   * Permissions (ALL): webDeployments:deployment:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-webdeployments-deployments--deploymentId-
   */
  async putWebdeploymentsDeployment(params: WebDeployments_putWebdeploymentsDeploymentParams, options?: RequestOptions): Promise<Schemas.WebDeployment> {
    return this.http.request<Schemas.WebDeployment>({
      ...options,
      method: "PUT",
      path: "/api/v2/webdeployments/deployments/{deploymentId}",
      pathParams: { deploymentId: params.deploymentId },
      body: params.body,
    });
  }

  /**
   * Delete a deployment
   *
   * `DELETE /api/v2/webdeployments/deployments/{deploymentId}`
   * OAuth Scopes: webdeployments
   * Permissions (ALL): webDeployments:deployment:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webdeployments-deployments--deploymentId-
   */
  async deleteWebdeploymentsDeployment(params: WebDeployments_deleteWebdeploymentsDeploymentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/webdeployments/deployments/{deploymentId}",
      pathParams: { deploymentId: params.deploymentId },
    });
  }

  /**
   * Retrieves a cobrowse session
   *
   * `GET /api/v2/webdeployments/deployments/{deploymentId}/cobrowse/{sessionId}`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments--deploymentId--cobrowse--sessionId-
   */
  async getWebdeploymentsDeploymentCobrowseSessionId(params: WebDeployments_getWebdeploymentsDeploymentCobrowseSessionIdParams, options?: RequestOptions): Promise<Schemas.CobrowseWebMessagingSession> {
    return this.http.request<Schemas.CobrowseWebMessagingSession>({
      ...options,
      method: "GET",
      path: "/api/v2/webdeployments/deployments/{deploymentId}/cobrowse/{sessionId}",
      pathParams: { deploymentId: params.deploymentId, sessionId: params.sessionId },
    });
  }

  /**
   * Deletes a cobrowse session
   *
   * `DELETE /api/v2/webdeployments/deployments/{deploymentId}/cobrowse/{sessionId}`
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webdeployments-deployments--deploymentId--cobrowse--sessionId-
   */
  async deleteWebdeploymentsDeploymentCobrowseSessionId(params: WebDeployments_deleteWebdeploymentsDeploymentCobrowseSessionIdParams, options?: RequestOptions): Promise<Schemas.Empty | void> {
    return this.http.request<Schemas.Empty | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/webdeployments/deployments/{deploymentId}/cobrowse/{sessionId}",
      pathParams: { deploymentId: params.deploymentId, sessionId: params.sessionId },
    });
  }

  /**
   * Get active configuration for a given deployment
   *
   * `GET /api/v2/webdeployments/deployments/{deploymentId}/configurations`
   * OAuth Scopes: webdeployments, webdeployments:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments--deploymentId--configurations
   */
  async getWebdeploymentsDeploymentConfigurations(params: WebDeployments_getWebdeploymentsDeploymentConfigurationsParams, options?: RequestOptions): Promise<Schemas.WebDeploymentActiveConfigurationOnDeployment> {
    return this.http.request<Schemas.WebDeploymentActiveConfigurationOnDeployment>({
      ...options,
      method: "GET",
      path: "/api/v2/webdeployments/deployments/{deploymentId}/configurations",
      pathParams: { deploymentId: params.deploymentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a deployment identity resolution setting.
   *
   * `GET /api/v2/webdeployments/deployments/{deploymentId}/identityresolution`
   * OAuth Scopes: webdeployments, webdeployments:readonly
   * Permissions (ALL): webDeployments:deployment:view, webDeployments:identityResolution:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments--deploymentId--identityresolution
   */
  async getWebdeploymentsDeploymentIdentityresolution(params: WebDeployments_getWebdeploymentsDeploymentIdentityresolutionParams, options?: RequestOptions): Promise<Schemas.DeploymentIdentityResolutionConfig> {
    return this.http.request<Schemas.DeploymentIdentityResolutionConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/webdeployments/deployments/{deploymentId}/identityresolution",
      pathParams: { deploymentId: params.deploymentId },
    });
  }

  /**
   * Update identity resolution settings for a deployment.
   *
   * `PUT /api/v2/webdeployments/deployments/{deploymentId}/identityresolution`
   * OAuth Scopes: webdeployments
   * Permissions (ALL): webDeployments:deployment:edit, webDeployments:identityResolution:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-webdeployments-deployments--deploymentId--identityresolution
   */
  async putWebdeploymentsDeploymentIdentityresolution(params: WebDeployments_putWebdeploymentsDeploymentIdentityresolutionParams, options?: RequestOptions): Promise<Schemas.DeploymentIdentityResolutionConfig> {
    return this.http.request<Schemas.DeploymentIdentityResolutionConfig>({
      ...options,
      method: "PUT",
      path: "/api/v2/webdeployments/deployments/{deploymentId}/identityresolution",
      pathParams: { deploymentId: params.deploymentId },
      body: params.body,
    });
  }

  /**
   * Exchange an oAuth code (obtained using the Authorization Code Flow or Implicit flow) for a JWT that can be used by webdeployments.
   *
   * `POST /api/v2/webdeployments/token/oauthcodegrantjwtexchange`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-token-oauthcodegrantjwtexchange
   */
  async postWebdeploymentsTokenOauthcodegrantjwtexchange(params: WebDeployments_postWebdeploymentsTokenOauthcodegrantjwtexchangeParams, options?: RequestOptions): Promise<Schemas.WebDeploymentsAuthorizationResponse> {
    return this.http.request<Schemas.WebDeploymentsAuthorizationResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/webdeployments/token/oauthcodegrantjwtexchange",
      body: params.body,
    });
  }

  /**
   * Refresh a JWT.
   *
   * `POST /api/v2/webdeployments/token/refresh`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-token-refresh
   */
  async postWebdeploymentsTokenRefresh(params: WebDeployments_postWebdeploymentsTokenRefreshParams = {}, options?: RequestOptions): Promise<Schemas.SignedData> {
    return this.http.request<Schemas.SignedData>({
      ...options,
      method: "POST",
      path: "/api/v2/webdeployments/token/refresh",
      body: params.body,
    });
  }

  /**
   * Invalidate JWT
   *
   * `DELETE /api/v2/webdeployments/token/revoke`
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webdeployments-token-revoke
   */
  async deleteWebdeploymentsTokenRevoke(params: WebDeployments_deleteWebdeploymentsTokenRevokeParams = {}, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/webdeployments/token/revoke",
      headers: { ...(params.headers as Record<string, string | undefined> | undefined), ...options?.headers },
    });
  }

}
