/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Identity Provider (identity-provider)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface IdentityProvider_postIdentityprovidersParams {
  /** Provider */
  body: Schemas.CustomProvider;
}

export interface IdentityProvider_putIdentityprovidersAdfsParams {
  /** Provider */
  body: Schemas.ADFS;
}

export interface IdentityProvider_putIdentityprovidersCicParams {
  /** Provider */
  body: Schemas.CustomerInteractionCenter;
}

export interface IdentityProvider_putIdentityprovidersGenericParams {
  /** Provider */
  body: Schemas.GenericSAML;
}

export interface IdentityProvider_putIdentityprovidersGsuiteParams {
  /** Provider */
  body: Schemas.GSuite;
}

export interface IdentityProvider_putIdentityprovidersIdentitynowParams {
  /** Provider */
  body: Schemas.IdentityNow;
}

export interface IdentityProvider_putIdentityprovidersOktaParams {
  /** Provider */
  body: Schemas.Okta;
}

export interface IdentityProvider_putIdentityprovidersOneloginParams {
  /** Provider */
  body: Schemas.OneLogin;
}

export interface IdentityProvider_putIdentityprovidersPingParams {
  /** Provider */
  body: Schemas.PingIdentity;
}

export interface IdentityProvider_putIdentityprovidersPurecloudParams {
  /** Provider */
  body: Schemas.PureCloud;
}

export interface IdentityProvider_putIdentityprovidersPureengageParams {
  /** Provider */
  body: Schemas.PureEngage;
}

export interface IdentityProvider_putIdentityprovidersSalesforceParams {
  /** Provider */
  body: Schemas.Salesforce;
}

export interface IdentityProvider_getIdentityproviderParams {
  /** Provider ID */
  providerId: string;
}

export interface IdentityProvider_putIdentityproviderParams {
  /** Provider ID */
  providerId: string;
  /** Provider */
  body: Schemas.CustomProvider;
}

export interface IdentityProvider_deleteIdentityproviderParams {
  /** Provider ID */
  providerId: string;
}

/**
 * Identity Provider API (38 operations).
 * Identity providers
 * @see https://developer.genesys.cloud/authorization/oauth-apis/identityprovider/
 */
export class IdentityProviderApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * The list of identity providers
   *
   * `GET /api/v2/identityproviders`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders
   */
  async getIdentityproviders(options?: RequestOptions): Promise<Schemas.IdentityProviderEntityListing> {
    return this.http.request<Schemas.IdentityProviderEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders",
    });
  }

  /**
   * Create Identity Provider
   *
   * `POST /api/v2/identityproviders`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-identityproviders
   */
  async postIdentityproviders(params: IdentityProvider_postIdentityprovidersParams, options?: RequestOptions): Promise<Schemas.CustomProvider> {
    return this.http.request<Schemas.CustomProvider>({
      ...options,
      method: "POST",
      path: "/api/v2/identityproviders",
      body: params.body,
    });
  }

  /**
   * Get ADFS Identity Provider
   *
   * `GET /api/v2/identityproviders/adfs`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-adfs
   */
  async getIdentityprovidersAdfs(options?: RequestOptions): Promise<Schemas.ADFS> {
    return this.http.request<Schemas.ADFS>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders/adfs",
    });
  }

  /**
   * Update/Create ADFS Identity Provider
   *
   * `PUT /api/v2/identityproviders/adfs`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:add, sso:provider:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-adfs
   */
  async putIdentityprovidersAdfs(params: IdentityProvider_putIdentityprovidersAdfsParams, options?: RequestOptions): Promise<Schemas.IdentityProvider> {
    return this.http.request<Schemas.IdentityProvider>({
      ...options,
      method: "PUT",
      path: "/api/v2/identityproviders/adfs",
      body: params.body,
    });
  }

  /**
   * Delete ADFS Identity Provider
   *
   * `DELETE /api/v2/identityproviders/adfs`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-adfs
   */
  async deleteIdentityprovidersAdfs(options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/identityproviders/adfs",
    });
  }

  /**
   * Get Customer Interaction Center (CIC) Identity Provider
   *
   * `GET /api/v2/identityproviders/cic`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-cic
   */
  async getIdentityprovidersCic(options?: RequestOptions): Promise<Schemas.CustomerInteractionCenter> {
    return this.http.request<Schemas.CustomerInteractionCenter>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders/cic",
    });
  }

  /**
   * Update/Create Customer Interaction Center (CIC) Identity Provider
   *
   * `PUT /api/v2/identityproviders/cic`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:add, sso:provider:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-cic
   */
  async putIdentityprovidersCic(params: IdentityProvider_putIdentityprovidersCicParams, options?: RequestOptions): Promise<Schemas.IdentityProvider> {
    return this.http.request<Schemas.IdentityProvider>({
      ...options,
      method: "PUT",
      path: "/api/v2/identityproviders/cic",
      body: params.body,
    });
  }

  /**
   * Delete Customer Interaction Center (CIC) Identity Provider
   *
   * `DELETE /api/v2/identityproviders/cic`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-cic
   */
  async deleteIdentityprovidersCic(options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/identityproviders/cic",
    });
  }

  /**
   * Get Generic SAML Identity Provider
   *
   * `GET /api/v2/identityproviders/generic`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-generic
   */
  async getIdentityprovidersGeneric(options?: RequestOptions): Promise<Schemas.GenericSAML> {
    return this.http.request<Schemas.GenericSAML>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders/generic",
    });
  }

  /**
   * Update/Create Generic SAML Identity Provider
   *
   * `PUT /api/v2/identityproviders/generic`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:add, sso:provider:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-generic
   */
  async putIdentityprovidersGeneric(params: IdentityProvider_putIdentityprovidersGenericParams, options?: RequestOptions): Promise<Schemas.IdentityProvider> {
    return this.http.request<Schemas.IdentityProvider>({
      ...options,
      method: "PUT",
      path: "/api/v2/identityproviders/generic",
      body: params.body,
    });
  }

  /**
   * Delete Generic SAML Identity Provider
   *
   * `DELETE /api/v2/identityproviders/generic`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-generic
   */
  async deleteIdentityprovidersGeneric(options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/identityproviders/generic",
    });
  }

  /**
   * Get G Suite Identity Provider
   *
   * `GET /api/v2/identityproviders/gsuite`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-gsuite
   */
  async getIdentityprovidersGsuite(options?: RequestOptions): Promise<Schemas.GSuite> {
    return this.http.request<Schemas.GSuite>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders/gsuite",
    });
  }

  /**
   * Update/Create G Suite Identity Provider
   *
   * `PUT /api/v2/identityproviders/gsuite`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:add, sso:provider:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-gsuite
   */
  async putIdentityprovidersGsuite(params: IdentityProvider_putIdentityprovidersGsuiteParams, options?: RequestOptions): Promise<Schemas.IdentityProvider> {
    return this.http.request<Schemas.IdentityProvider>({
      ...options,
      method: "PUT",
      path: "/api/v2/identityproviders/gsuite",
      body: params.body,
    });
  }

  /**
   * Delete G Suite Identity Provider
   *
   * `DELETE /api/v2/identityproviders/gsuite`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-gsuite
   */
  async deleteIdentityprovidersGsuite(options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/identityproviders/gsuite",
    });
  }

  /**
   * Get IdentityNow Provider
   *
   * `GET /api/v2/identityproviders/identitynow`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-identitynow
   */
  async getIdentityprovidersIdentitynow(options?: RequestOptions): Promise<Schemas.IdentityNow> {
    return this.http.request<Schemas.IdentityNow>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders/identitynow",
    });
  }

  /**
   * Update/Create IdentityNow Provider
   *
   * `PUT /api/v2/identityproviders/identitynow`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:add, sso:provider:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-identitynow
   */
  async putIdentityprovidersIdentitynow(params: IdentityProvider_putIdentityprovidersIdentitynowParams, options?: RequestOptions): Promise<Schemas.IdentityNow> {
    return this.http.request<Schemas.IdentityNow>({
      ...options,
      method: "PUT",
      path: "/api/v2/identityproviders/identitynow",
      body: params.body,
    });
  }

  /**
   * Delete IdentityNow Provider
   *
   * `DELETE /api/v2/identityproviders/identitynow`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-identitynow
   */
  async deleteIdentityprovidersIdentitynow(options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/identityproviders/identitynow",
    });
  }

  /**
   * Get Okta Identity Provider
   *
   * `GET /api/v2/identityproviders/okta`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-okta
   */
  async getIdentityprovidersOkta(options?: RequestOptions): Promise<Schemas.Okta> {
    return this.http.request<Schemas.Okta>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders/okta",
    });
  }

  /**
   * Update/Create Okta Identity Provider
   *
   * `PUT /api/v2/identityproviders/okta`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:add, sso:provider:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-okta
   */
  async putIdentityprovidersOkta(params: IdentityProvider_putIdentityprovidersOktaParams, options?: RequestOptions): Promise<Schemas.IdentityProvider> {
    return this.http.request<Schemas.IdentityProvider>({
      ...options,
      method: "PUT",
      path: "/api/v2/identityproviders/okta",
      body: params.body,
    });
  }

  /**
   * Delete Okta Identity Provider
   *
   * `DELETE /api/v2/identityproviders/okta`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-okta
   */
  async deleteIdentityprovidersOkta(options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/identityproviders/okta",
    });
  }

  /**
   * Get OneLogin Identity Provider
   *
   * `GET /api/v2/identityproviders/onelogin`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-onelogin
   */
  async getIdentityprovidersOnelogin(options?: RequestOptions): Promise<Schemas.OneLogin> {
    return this.http.request<Schemas.OneLogin>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders/onelogin",
    });
  }

  /**
   * Update/Create OneLogin Identity Provider
   *
   * `PUT /api/v2/identityproviders/onelogin`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:add, sso:provider:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-onelogin
   */
  async putIdentityprovidersOnelogin(params: IdentityProvider_putIdentityprovidersOneloginParams, options?: RequestOptions): Promise<Schemas.IdentityProvider> {
    return this.http.request<Schemas.IdentityProvider>({
      ...options,
      method: "PUT",
      path: "/api/v2/identityproviders/onelogin",
      body: params.body,
    });
  }

  /**
   * Delete OneLogin Identity Provider
   *
   * `DELETE /api/v2/identityproviders/onelogin`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-onelogin
   */
  async deleteIdentityprovidersOnelogin(options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/identityproviders/onelogin",
    });
  }

  /**
   * Get Ping Identity Provider
   *
   * `GET /api/v2/identityproviders/ping`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-ping
   */
  async getIdentityprovidersPing(options?: RequestOptions): Promise<Schemas.PingIdentity> {
    return this.http.request<Schemas.PingIdentity>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders/ping",
    });
  }

  /**
   * Update/Create Ping Identity Provider
   *
   * `PUT /api/v2/identityproviders/ping`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:add, sso:provider:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-ping
   */
  async putIdentityprovidersPing(params: IdentityProvider_putIdentityprovidersPingParams, options?: RequestOptions): Promise<Schemas.IdentityProvider> {
    return this.http.request<Schemas.IdentityProvider>({
      ...options,
      method: "PUT",
      path: "/api/v2/identityproviders/ping",
      body: params.body,
    });
  }

  /**
   * Delete Ping Identity Provider
   *
   * `DELETE /api/v2/identityproviders/ping`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-ping
   */
  async deleteIdentityprovidersPing(options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/identityproviders/ping",
    });
  }

  /**
   * Get PureCloud Identity Provider
   *
   * `GET /api/v2/identityproviders/purecloud`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-purecloud
   */
  async getIdentityprovidersPurecloud(options?: RequestOptions): Promise<Schemas.PureCloud> {
    return this.http.request<Schemas.PureCloud>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders/purecloud",
    });
  }

  /**
   * Update/Create PureCloud Identity Provider
   *
   * `PUT /api/v2/identityproviders/purecloud`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:add, sso:provider:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-purecloud
   */
  async putIdentityprovidersPurecloud(params: IdentityProvider_putIdentityprovidersPurecloudParams, options?: RequestOptions): Promise<Schemas.IdentityProvider> {
    return this.http.request<Schemas.IdentityProvider>({
      ...options,
      method: "PUT",
      path: "/api/v2/identityproviders/purecloud",
      body: params.body,
    });
  }

  /**
   * Delete PureCloud Identity Provider
   *
   * `DELETE /api/v2/identityproviders/purecloud`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-purecloud
   */
  async deleteIdentityprovidersPurecloud(options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/identityproviders/purecloud",
    });
  }

  /**
   * Get PureEngage Identity Provider
   *
   * `GET /api/v2/identityproviders/pureengage`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-pureengage
   */
  async getIdentityprovidersPureengage(options?: RequestOptions): Promise<Schemas.PureEngage> {
    return this.http.request<Schemas.PureEngage>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders/pureengage",
    });
  }

  /**
   * Update/Create PureEngage Identity Provider
   *
   * `PUT /api/v2/identityproviders/pureengage`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:add, sso:provider:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-pureengage
   */
  async putIdentityprovidersPureengage(params: IdentityProvider_putIdentityprovidersPureengageParams, options?: RequestOptions): Promise<Schemas.IdentityProvider> {
    return this.http.request<Schemas.IdentityProvider>({
      ...options,
      method: "PUT",
      path: "/api/v2/identityproviders/pureengage",
      body: params.body,
    });
  }

  /**
   * Delete PureEngage Identity Provider
   *
   * `DELETE /api/v2/identityproviders/pureengage`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-pureengage
   */
  async deleteIdentityprovidersPureengage(options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/identityproviders/pureengage",
    });
  }

  /**
   * Get Salesforce Identity Provider
   *
   * `GET /api/v2/identityproviders/salesforce`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-salesforce
   */
  async getIdentityprovidersSalesforce(options?: RequestOptions): Promise<Schemas.Salesforce> {
    return this.http.request<Schemas.Salesforce>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders/salesforce",
    });
  }

  /**
   * Update/Create Salesforce Identity Provider
   *
   * `PUT /api/v2/identityproviders/salesforce`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:add, sso:provider:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-salesforce
   */
  async putIdentityprovidersSalesforce(params: IdentityProvider_putIdentityprovidersSalesforceParams, options?: RequestOptions): Promise<Schemas.IdentityProvider> {
    return this.http.request<Schemas.IdentityProvider>({
      ...options,
      method: "PUT",
      path: "/api/v2/identityproviders/salesforce",
      body: params.body,
    });
  }

  /**
   * Delete Salesforce Identity Provider
   *
   * `DELETE /api/v2/identityproviders/salesforce`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-salesforce
   */
  async deleteIdentityprovidersSalesforce(options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/identityproviders/salesforce",
    });
  }

  /**
   * Get Identity Provider
   *
   * `GET /api/v2/identityproviders/{providerId}`
   * OAuth Scopes: identity-providers, identity-providers:readonly
   * Permissions (ANY): sso:provider:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders--providerId-
   */
  async getIdentityprovider(params: IdentityProvider_getIdentityproviderParams, options?: RequestOptions): Promise<Schemas.CustomProvider> {
    return this.http.request<Schemas.CustomProvider>({
      ...options,
      method: "GET",
      path: "/api/v2/identityproviders/{providerId}",
      pathParams: { providerId: params.providerId },
    });
  }

  /**
   * Update Identity Provider
   *
   * `PUT /api/v2/identityproviders/{providerId}`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders--providerId-
   */
  async putIdentityprovider(params: IdentityProvider_putIdentityproviderParams, options?: RequestOptions): Promise<Schemas.CustomProvider> {
    return this.http.request<Schemas.CustomProvider>({
      ...options,
      method: "PUT",
      path: "/api/v2/identityproviders/{providerId}",
      pathParams: { providerId: params.providerId },
      body: params.body,
    });
  }

  /**
   * Delete Identity Provider
   *
   * `DELETE /api/v2/identityproviders/{providerId}`
   * OAuth Scopes: identity-providers
   * Permissions (ANY): sso:provider:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders--providerId-
   */
  async deleteIdentityprovider(params: IdentityProvider_deleteIdentityproviderParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/identityproviders/{providerId}",
      pathParams: { providerId: params.providerId },
    });
  }

}
