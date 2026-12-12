/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Organization Authorization (organization-authorization)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface OrganizationAuthorization_postOrgauthorizationPairingsParams {
  /** Pairing Info */
  body: Schemas.TrustRequestCreate;
}

export interface OrganizationAuthorization_getOrgauthorizationPairingParams {
  /** Pairing Id */
  pairingId: string;
}

export interface OrganizationAuthorization_getOrgauthorizationTrusteesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface OrganizationAuthorization_postOrgauthorizationTrusteesParams {
  /** Trust */
  body: Schemas.TrustCreate;
}

export interface OrganizationAuthorization_postOrgauthorizationTrusteesAuditsParams {
  /** Values to scope the request. */
  body: Schemas.TrusteeAuditQueryRequest;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
  };
}

export interface OrganizationAuthorization_postOrgauthorizationTrusteesCareParams {
  query?: {
    /** Assign Admin role to default pairing with Customer Care */
    assignDefaultRole?: boolean;
    /** Automatically expire pairing after 30 days */
    autoExpire?: boolean;
    /** Grant Customer Care full access to the organization */
    assignFullAccess?: boolean;
    /** Make Customer Care a Trusted User */
    allowTrustedUserAccess?: boolean;
  };
}

export interface OrganizationAuthorization_postOrgauthorizationTrusteesDefaultParams {
  query?: {
    /** Assign Admin role to default pairing with Customer Care */
    assignDefaultRole?: boolean;
    /** Automatically expire pairing after 30 days */
    autoExpire?: boolean;
  };
}

export interface OrganizationAuthorization_getOrgauthorizationTrusteeParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
}

export interface OrganizationAuthorization_putOrgauthorizationTrusteeParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Client */
  body: Schemas.TrustUpdate;
}

export interface OrganizationAuthorization_deleteOrgauthorizationTrusteeParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
}

export interface OrganizationAuthorization_getOrgauthorizationTrusteeClonedusersParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
}

export interface OrganizationAuthorization_deleteOrgauthorizationTrusteeCloneduserParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Id of the cloned user to delete */
  trusteeUserId: string;
}

export interface OrganizationAuthorization_getOrgauthorizationTrusteeGroupsParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface OrganizationAuthorization_postOrgauthorizationTrusteeGroupsParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trust */
  body: Schemas.TrustMemberCreate;
}

export interface OrganizationAuthorization_getOrgauthorizationTrusteeGroupParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trustee Group Id */
  trusteeGroupId: string;
}

export interface OrganizationAuthorization_deleteOrgauthorizationTrusteeGroupParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trustee Group Id */
  trusteeGroupId: string;
}

export interface OrganizationAuthorization_putOrgauthorizationTrusteeGroupRoledivisionsParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trustee Group Id */
  trusteeGroupId: string;
  /** Set of roles with corresponding divisions to apply */
  body: Schemas.RoleDivisionGrants;
}

export interface OrganizationAuthorization_getOrgauthorizationTrusteeGroupRolesParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trustee Group Id */
  trusteeGroupId: string;
}

export interface OrganizationAuthorization_putOrgauthorizationTrusteeGroupRolesParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trustee Group Id */
  trusteeGroupId: string;
  /** List of roles */
  body: string[];
}

export interface OrganizationAuthorization_deleteOrgauthorizationTrusteeGroupRolesParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trustee Group Id */
  trusteeGroupId: string;
}

export interface OrganizationAuthorization_getOrgauthorizationTrusteeUsersParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface OrganizationAuthorization_postOrgauthorizationTrusteeUsersParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trust */
  body: Schemas.TrustMemberCreate;
}

export interface OrganizationAuthorization_getOrgauthorizationTrusteeUserParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trustee User Id */
  trusteeUserId: string;
}

export interface OrganizationAuthorization_deleteOrgauthorizationTrusteeUserParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trustee User Id */
  trusteeUserId: string;
}

export interface OrganizationAuthorization_putOrgauthorizationTrusteeUserRoledivisionsParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trustee User Id */
  trusteeUserId: string;
  /** Set of roles with corresponding divisions to apply */
  body: Schemas.RoleDivisionGrants;
}

export interface OrganizationAuthorization_getOrgauthorizationTrusteeUserRolesParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trustee User Id */
  trusteeUserId: string;
}

export interface OrganizationAuthorization_putOrgauthorizationTrusteeUserRolesParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trustee User Id */
  trusteeUserId: string;
  /** List of roles */
  body: string[];
}

export interface OrganizationAuthorization_deleteOrgauthorizationTrusteeUserRolesParams {
  /** Trustee Organization Id */
  trusteeOrgId: string;
  /** Trustee User Id */
  trusteeUserId: string;
}

export interface OrganizationAuthorization_postOrgauthorizationTrustorAuditsParams {
  /** Values to scope the request. */
  body: Schemas.TrustorAuditQueryRequest;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort by */
    sortBy?: string;
    /** Sort order */
    sortOrder?: string;
  };
}

export interface OrganizationAuthorization_getOrgauthorizationTrustorsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface OrganizationAuthorization_getOrgauthorizationTrustorParams {
  /** Trustor Organization Id */
  trustorOrgId: string;
}

export interface OrganizationAuthorization_deleteOrgauthorizationTrustorParams {
  /** Trustor Organization Id */
  trustorOrgId: string;
}

export interface OrganizationAuthorization_getOrgauthorizationTrustorClonedusersParams {
  /** Trustor Organization Id */
  trustorOrgId: string;
}

export interface OrganizationAuthorization_getOrgauthorizationTrustorCloneduserParams {
  /** Trustor Organization Id */
  trustorOrgId: string;
  /** Trustee User Id */
  trusteeUserId: string;
}

export interface OrganizationAuthorization_putOrgauthorizationTrustorCloneduserParams {
  /** Trustor Organization Id */
  trustorOrgId: string;
  /** Trustee User Id */
  trusteeUserId: string;
}

export interface OrganizationAuthorization_deleteOrgauthorizationTrustorCloneduserParams {
  /** Trustor Organization Id */
  trustorOrgId: string;
  /** Trustee User Id */
  trusteeUserId: string;
}

export interface OrganizationAuthorization_getOrgauthorizationTrustorGroupsParams {
  /** Trustee Organization Id */
  trustorOrgId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface OrganizationAuthorization_getOrgauthorizationTrustorGroupParams {
  /** Trustor Organization Id */
  trustorOrgId: string;
  /** Trustor Group Id */
  trustorGroupId: string;
}

export interface OrganizationAuthorization_putOrgauthorizationTrustorGroupParams {
  /** Trustor Organization Id */
  trustorOrgId: string;
  /** Trustor Group Id */
  trustorGroupId: string;
}

export interface OrganizationAuthorization_deleteOrgauthorizationTrustorGroupParams {
  /** Trustor Organization Id */
  trustorOrgId: string;
  /** Trustor Group Id */
  trustorGroupId: string;
}

export interface OrganizationAuthorization_getOrgauthorizationTrustorUsersParams {
  /** Trustee Organization Id */
  trustorOrgId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface OrganizationAuthorization_getOrgauthorizationTrustorUserParams {
  /** Trustor Organization Id */
  trustorOrgId: string;
  /** Trustee User Id */
  trusteeUserId: string;
}

export interface OrganizationAuthorization_putOrgauthorizationTrustorUserParams {
  /** Trustor Organization Id */
  trustorOrgId: string;
  /** Trustee User Id */
  trusteeUserId: string;
}

export interface OrganizationAuthorization_deleteOrgauthorizationTrustorUserParams {
  /** Trustor Organization Id */
  trustorOrgId: string;
  /** Trustee User Id */
  trusteeUserId: string;
}

/**
 * Organization Authorization API (46 operations).
 * Organization Authorization
 * @see https://developer.genesys.cloud/authorization/oauth-apis/organizationauthorization-apis
 */
export class OrganizationAuthorizationApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * A pairing id is created by the trustee and given to the trustor to create a trust.
   *
   * `POST /api/v2/orgauthorization/pairings`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrustee:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-pairings
   */
  async postOrgauthorizationPairings(params: OrganizationAuthorization_postOrgauthorizationPairingsParams, options?: RequestOptions): Promise<Schemas.TrustRequest> {
    return this.http.request<Schemas.TrustRequest>({
      ...options,
      method: "POST",
      path: "/api/v2/orgauthorization/pairings",
      body: params.body,
    });
  }

  /**
   * Get Pairing Info
   *
   * `GET /api/v2/orgauthorization/pairings/{pairingId}`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrustee:view, authorization:orgTrustor:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-pairings--pairingId-
   */
  async getOrgauthorizationPairing(params: OrganizationAuthorization_getOrgauthorizationPairingParams, options?: RequestOptions): Promise<Schemas.TrustRequest> {
    return this.http.request<Schemas.TrustRequest>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/pairings/{pairingId}",
      pathParams: { pairingId: params.pairingId },
    });
  }

  /**
   * The list of trustees for this organization (i.e. organizations granted access to this organization).
   *
   * `GET /api/v2/orgauthorization/trustees`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrustee:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees
   */
  async getOrgauthorizationTrustees(params: OrganizationAuthorization_getOrgauthorizationTrusteesParams = {}, options?: RequestOptions): Promise<Schemas.TrustEntityListing> {
    return this.http.request<Schemas.TrustEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustees",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new organization authorization trust. This is required to grant other organizations access to your organization.
   *
   * `POST /api/v2/orgauthorization/trustees`
   * OAuth Scopes: organization-authorization
   * Permissions (ALL): authorization:orgTrustee:add, authorization:orgTrusteeUser:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees
   */
  async postOrgauthorizationTrustees(params: OrganizationAuthorization_postOrgauthorizationTrusteesParams, options?: RequestOptions): Promise<Schemas.Trustee> {
    return this.http.request<Schemas.Trustee>({
      ...options,
      method: "POST",
      path: "/api/v2/orgauthorization/trustees",
      body: params.body,
    });
  }

  /**
   * Get Org Trustee Audits
   *
   * `POST /api/v2/orgauthorization/trustees/audits`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:audit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees-audits
   */
  async postOrgauthorizationTrusteesAudits(params: OrganizationAuthorization_postOrgauthorizationTrusteesAuditsParams, options?: RequestOptions): Promise<Schemas.AuditQueryResponse> {
    return this.http.request<Schemas.AuditQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/orgauthorization/trustees/audits",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get Customer Care organization ids.
   *
   * `GET /api/v2/orgauthorization/trustees/care`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrustee:view, authorization:orgTrusteeUser:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees-care
   */
  async getOrgauthorizationTrusteesCare(options?: RequestOptions): Promise<Schemas.TrusteeReferenceList> {
    return this.http.request<Schemas.TrusteeReferenceList>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustees/care",
    });
  }

  /**
   * Create a new organization authorization trust with Customer Care. This is required to grant your regional Customer Care organization access to your organization.
   *
   * `POST /api/v2/orgauthorization/trustees/care`
   * OAuth Scopes: organization-authorization
   * Permissions (ALL): authorization:orgTrustee:add, authorization:orgTrusteeUser:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees-care
   */
  async postOrgauthorizationTrusteesCare(params: OrganizationAuthorization_postOrgauthorizationTrusteesCareParams = {}, options?: RequestOptions): Promise<Schemas.TrustEntityListing> {
    return this.http.request<Schemas.TrustEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/orgauthorization/trustees/care",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get organization authorization trust with Customer Care, if one exists.
   *
   * `GET /api/v2/orgauthorization/trustees/default`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrustee:view, authorization:orgTrusteeUser:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees-default
   */
  async getOrgauthorizationTrusteesDefault(options?: RequestOptions): Promise<Schemas.Trustee> {
    return this.http.request<Schemas.Trustee>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustees/default",
    });
  }

  /**
   * Create a new organization authorization trust with Customer Care. This is required to grant your regional Customer Care organization access to your organization.
   *
   * `POST /api/v2/orgauthorization/trustees/default`
   * OAuth Scopes: organization-authorization
   * Permissions (ALL): authorization:orgTrustee:add, authorization:orgTrusteeUser:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees-default
   */
  async postOrgauthorizationTrusteesDefault(params: OrganizationAuthorization_postOrgauthorizationTrusteesDefaultParams = {}, options?: RequestOptions): Promise<Schemas.Trustee> {
    return this.http.request<Schemas.Trustee>({
      ...options,
      method: "POST",
      path: "/api/v2/orgauthorization/trustees/default",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get Org Trust
   *
   * `GET /api/v2/orgauthorization/trustees/{trusteeOrgId}`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrustee:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId-
   */
  async getOrgauthorizationTrustee(params: OrganizationAuthorization_getOrgauthorizationTrusteeParams, options?: RequestOptions): Promise<Schemas.Trustee> {
    return this.http.request<Schemas.Trustee>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}",
      pathParams: { trusteeOrgId: params.trusteeOrgId },
    });
  }

  /**
   * Update Org Trust
   *
   * `PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrustee:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId-
   */
  async putOrgauthorizationTrustee(params: OrganizationAuthorization_putOrgauthorizationTrusteeParams, options?: RequestOptions): Promise<Schemas.Trustee> {
    return this.http.request<Schemas.Trustee>({
      ...options,
      method: "PUT",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}",
      pathParams: { trusteeOrgId: params.trusteeOrgId },
      body: params.body,
    });
  }

  /**
   * Delete Org Trust
   *
   * `DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrustee:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId-
   */
  async deleteOrgauthorizationTrustee(params: OrganizationAuthorization_deleteOrgauthorizationTrusteeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}",
      pathParams: { trusteeOrgId: params.trusteeOrgId },
    });
  }

  /**
   * The list of cloned users from the trustee organization (i.e. users with a native user record).
   *
   * There can be no more than 5 cloned users per organization, so results are represented as simple list and not paged
   *
   * `GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/clonedusers`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): directory:user:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--clonedusers
   */
  async getOrgauthorizationTrusteeClonedusers(params: OrganizationAuthorization_getOrgauthorizationTrusteeClonedusersParams, options?: RequestOptions): Promise<Schemas.ClonedUserEntityListing> {
    return this.http.request<Schemas.ClonedUserEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/clonedusers",
      pathParams: { trusteeOrgId: params.trusteeOrgId },
    });
  }

  /**
   * Deletes cloned user
   *
   * `DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/clonedusers/{trusteeUserId}`
   * OAuth Scopes: users
   * Permissions (ANY): directory:user:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--clonedusers--trusteeUserId-
   */
  async deleteOrgauthorizationTrusteeCloneduser(params: OrganizationAuthorization_deleteOrgauthorizationTrusteeCloneduserParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/clonedusers/{trusteeUserId}",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeUserId: params.trusteeUserId },
    });
  }

  /**
   * The list of trustee groups for this organization (i.e. groups granted access to this organization).
   *
   * `GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrusteeGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--groups
   */
  async getOrgauthorizationTrusteeGroups(params: OrganizationAuthorization_getOrgauthorizationTrusteeGroupsParams, options?: RequestOptions): Promise<Schemas.TrustGroupEntityListing> {
    return this.http.request<Schemas.TrustGroupEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups",
      pathParams: { trusteeOrgId: params.trusteeOrgId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add a group to the trust.
   *
   * `POST /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeGroup:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees--trusteeOrgId--groups
   */
  async postOrgauthorizationTrusteeGroups(params: OrganizationAuthorization_postOrgauthorizationTrusteeGroupsParams, options?: RequestOptions): Promise<Schemas.TrustGroup> {
    return this.http.request<Schemas.TrustGroup>({
      ...options,
      method: "POST",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups",
      pathParams: { trusteeOrgId: params.trusteeOrgId },
      body: params.body,
    });
  }

  /**
   * Get Trustee Group
   *
   * `GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrusteeGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId-
   */
  async getOrgauthorizationTrusteeGroup(params: OrganizationAuthorization_getOrgauthorizationTrusteeGroupParams, options?: RequestOptions): Promise<Schemas.TrustGroup> {
    return this.http.request<Schemas.TrustGroup>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeGroupId: params.trusteeGroupId },
    });
  }

  /**
   * Delete Trustee Group
   *
   * `DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeGroup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId-
   */
  async deleteOrgauthorizationTrusteeGroup(params: OrganizationAuthorization_deleteOrgauthorizationTrusteeGroupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeGroupId: params.trusteeGroupId },
    });
  }

  /**
   * Update Trustee Group Roles
   *
   * `PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roledivisions`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeGroup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId--roledivisions
   */
  async putOrgauthorizationTrusteeGroupRoledivisions(params: OrganizationAuthorization_putOrgauthorizationTrusteeGroupRoledivisionsParams, options?: RequestOptions): Promise<Schemas.UserAuthorization> {
    return this.http.request<Schemas.UserAuthorization>({
      ...options,
      method: "PUT",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roledivisions",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeGroupId: params.trusteeGroupId },
      body: params.body,
    });
  }

  /**
   * Get Trustee Group Roles
   *
   * `GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrusteeGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId--roles
   */
  async getOrgauthorizationTrusteeGroupRoles(params: OrganizationAuthorization_getOrgauthorizationTrusteeGroupRolesParams, options?: RequestOptions): Promise<Schemas.UserAuthorization> {
    return this.http.request<Schemas.UserAuthorization>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeGroupId: params.trusteeGroupId },
    });
  }

  /**
   * Update Trustee Group Roles
   *
   * `PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeGroup:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId--roles
   */
  async putOrgauthorizationTrusteeGroupRoles(params: OrganizationAuthorization_putOrgauthorizationTrusteeGroupRolesParams, options?: RequestOptions): Promise<Schemas.UserAuthorization> {
    return this.http.request<Schemas.UserAuthorization>({
      ...options,
      method: "PUT",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeGroupId: params.trusteeGroupId },
      body: params.body,
    });
  }

  /**
   * Delete Trustee Group Roles
   *
   * `DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeGroup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId--roles
   */
  async deleteOrgauthorizationTrusteeGroupRoles(params: OrganizationAuthorization_deleteOrgauthorizationTrusteeGroupRolesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeGroupId: params.trusteeGroupId },
    });
  }

  /**
   * The list of trustee users for this organization (i.e. users granted access to this organization).
   *
   * `GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/users`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrusteeUser:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--users
   */
  async getOrgauthorizationTrusteeUsers(params: OrganizationAuthorization_getOrgauthorizationTrusteeUsersParams, options?: RequestOptions): Promise<Schemas.TrustUserEntityListing> {
    return this.http.request<Schemas.TrustUserEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/users",
      pathParams: { trusteeOrgId: params.trusteeOrgId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add a user to the trust.
   *
   * `POST /api/v2/orgauthorization/trustees/{trusteeOrgId}/users`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeUser:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees--trusteeOrgId--users
   */
  async postOrgauthorizationTrusteeUsers(params: OrganizationAuthorization_postOrgauthorizationTrusteeUsersParams, options?: RequestOptions): Promise<Schemas.TrustUser> {
    return this.http.request<Schemas.TrustUser>({
      ...options,
      method: "POST",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/users",
      pathParams: { trusteeOrgId: params.trusteeOrgId },
      body: params.body,
    });
  }

  /**
   * Get Trustee User
   *
   * `GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrusteeUser:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId-
   */
  async getOrgauthorizationTrusteeUser(params: OrganizationAuthorization_getOrgauthorizationTrusteeUserParams, options?: RequestOptions): Promise<Schemas.TrustUser> {
    return this.http.request<Schemas.TrustUser>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeUserId: params.trusteeUserId },
    });
  }

  /**
   * Delete Trustee User
   *
   * `DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeUser:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId-
   */
  async deleteOrgauthorizationTrusteeUser(params: OrganizationAuthorization_deleteOrgauthorizationTrusteeUserParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeUserId: params.trusteeUserId },
    });
  }

  /**
   * Update Trustee User Roles
   *
   * `PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roledivisions`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeUser:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId--roledivisions
   */
  async putOrgauthorizationTrusteeUserRoledivisions(params: OrganizationAuthorization_putOrgauthorizationTrusteeUserRoledivisionsParams, options?: RequestOptions): Promise<Schemas.UserAuthorization> {
    return this.http.request<Schemas.UserAuthorization>({
      ...options,
      method: "PUT",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roledivisions",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeUserId: params.trusteeUserId },
      body: params.body,
    });
  }

  /**
   * Get Trustee User Roles
   *
   * `GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrusteeUser:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId--roles
   */
  async getOrgauthorizationTrusteeUserRoles(params: OrganizationAuthorization_getOrgauthorizationTrusteeUserRolesParams, options?: RequestOptions): Promise<Schemas.UserAuthorization> {
    return this.http.request<Schemas.UserAuthorization>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeUserId: params.trusteeUserId },
    });
  }

  /**
   * Update Trustee User Roles
   *
   * `PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeUser:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId--roles
   */
  async putOrgauthorizationTrusteeUserRoles(params: OrganizationAuthorization_putOrgauthorizationTrusteeUserRolesParams, options?: RequestOptions): Promise<Schemas.UserAuthorization> {
    return this.http.request<Schemas.UserAuthorization>({
      ...options,
      method: "PUT",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeUserId: params.trusteeUserId },
      body: params.body,
    });
  }

  /**
   * Delete Trustee User Roles
   *
   * `DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeUser:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId--roles
   */
  async deleteOrgauthorizationTrusteeUserRoles(params: OrganizationAuthorization_deleteOrgauthorizationTrusteeUserRolesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles",
      pathParams: { trusteeOrgId: params.trusteeOrgId, trusteeUserId: params.trusteeUserId },
    });
  }

  /**
   * Get Org Trustor Audits
   *
   * `POST /api/v2/orgauthorization/trustor/audits`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:audit:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustor-audits
   */
  async postOrgauthorizationTrustorAudits(params: OrganizationAuthorization_postOrgauthorizationTrustorAuditsParams, options?: RequestOptions): Promise<Schemas.AuditQueryResponse> {
    return this.http.request<Schemas.AuditQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/orgauthorization/trustor/audits",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * The list of organizations that have authorized/trusted your organization.
   *
   * `GET /api/v2/orgauthorization/trustors`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrustor:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors
   */
  async getOrgauthorizationTrustors(params: OrganizationAuthorization_getOrgauthorizationTrustorsParams = {}, options?: RequestOptions): Promise<Schemas.TrustorEntityListing> {
    return this.http.request<Schemas.TrustorEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustors",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get Org Trust
   *
   * `GET /api/v2/orgauthorization/trustors/{trustorOrgId}`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrustor:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId-
   */
  async getOrgauthorizationTrustor(params: OrganizationAuthorization_getOrgauthorizationTrustorParams, options?: RequestOptions): Promise<Schemas.Trustor> {
    return this.http.request<Schemas.Trustor>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}",
      pathParams: { trustorOrgId: params.trustorOrgId },
    });
  }

  /**
   * Delete Org Trust
   *
   * `DELETE /api/v2/orgauthorization/trustors/{trustorOrgId}`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrustor:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustors--trustorOrgId-
   */
  async deleteOrgauthorizationTrustor(params: OrganizationAuthorization_deleteOrgauthorizationTrustorParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}",
      pathParams: { trustorOrgId: params.trustorOrgId },
    });
  }

  /**
   * The list of cloned users in the trustor organization (i.e. users with a native user record).
   *
   * `GET /api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrusteeClonedUser:view, authorization:orgTrusteeUser:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--clonedusers
   */
  async getOrgauthorizationTrustorClonedusers(params: OrganizationAuthorization_getOrgauthorizationTrustorClonedusersParams, options?: RequestOptions): Promise<Schemas.ClonedUserEntityListing> {
    return this.http.request<Schemas.ClonedUserEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers",
      pathParams: { trustorOrgId: params.trustorOrgId },
    });
  }

  /**
   * Get Cloned User
   *
   * `GET /api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrusteeClonedUser:view, authorization:orgTrusteeUser:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--clonedusers--trusteeUserId-
   */
  async getOrgauthorizationTrustorCloneduser(params: OrganizationAuthorization_getOrgauthorizationTrustorCloneduserParams, options?: RequestOptions): Promise<Schemas.ClonedUser> {
    return this.http.request<Schemas.ClonedUser>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}",
      pathParams: { trustorOrgId: params.trustorOrgId, trusteeUserId: params.trusteeUserId },
    });
  }

  /**
   * Creates a clone of the trustee user in the trustor org.
   *
   * `PUT /api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeClonedUser:add, authorization:orgTrusteeUser:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustors--trustorOrgId--clonedusers--trusteeUserId-
   */
  async putOrgauthorizationTrustorCloneduser(params: OrganizationAuthorization_putOrgauthorizationTrustorCloneduserParams, options?: RequestOptions): Promise<Schemas.ClonedUser> {
    return this.http.request<Schemas.ClonedUser>({
      ...options,
      method: "PUT",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}",
      pathParams: { trustorOrgId: params.trustorOrgId, trusteeUserId: params.trusteeUserId },
    });
  }

  /**
   * Delete Cloned User
   *
   * `DELETE /api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeClonedUser:delete, authorization:orgTrusteeUser:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustors--trustorOrgId--clonedusers--trusteeUserId-
   */
  async deleteOrgauthorizationTrustorCloneduser(params: OrganizationAuthorization_deleteOrgauthorizationTrustorCloneduserParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}",
      pathParams: { trustorOrgId: params.trustorOrgId, trusteeUserId: params.trusteeUserId },
    });
  }

  /**
   * The list of groups in the trustor organization (i.e. groups granted access).
   *
   * `GET /api/v2/orgauthorization/trustors/{trustorOrgId}/groups`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrusteeGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--groups
   */
  async getOrgauthorizationTrustorGroups(params: OrganizationAuthorization_getOrgauthorizationTrustorGroupsParams, options?: RequestOptions): Promise<Schemas.TrustGroupEntityListing> {
    return this.http.request<Schemas.TrustGroupEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}/groups",
      pathParams: { trustorOrgId: params.trustorOrgId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get Trustee Group
   *
   * `GET /api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrusteeGroup:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--groups--trustorGroupId-
   */
  async getOrgauthorizationTrustorGroup(params: OrganizationAuthorization_getOrgauthorizationTrustorGroupParams, options?: RequestOptions): Promise<Schemas.TrustGroup> {
    return this.http.request<Schemas.TrustGroup>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}",
      pathParams: { trustorOrgId: params.trustorOrgId, trustorGroupId: params.trustorGroupId },
    });
  }

  /**
   * Add a Trustee Group to the trust.
   *
   * `PUT /api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}`
   * OAuth Scopes: organization-authorization
   * Permissions (ALL): authorization:orgTrusteeGroup:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustors--trustorOrgId--groups--trustorGroupId-
   */
  async putOrgauthorizationTrustorGroup(params: OrganizationAuthorization_putOrgauthorizationTrustorGroupParams, options?: RequestOptions): Promise<Schemas.TrustGroup> {
    return this.http.request<Schemas.TrustGroup>({
      ...options,
      method: "PUT",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}",
      pathParams: { trustorOrgId: params.trustorOrgId, trustorGroupId: params.trustorGroupId },
    });
  }

  /**
   * Delete Trustee Group
   *
   * `DELETE /api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeGroup:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustors--trustorOrgId--groups--trustorGroupId-
   */
  async deleteOrgauthorizationTrustorGroup(params: OrganizationAuthorization_deleteOrgauthorizationTrustorGroupParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}",
      pathParams: { trustorOrgId: params.trustorOrgId, trustorGroupId: params.trustorGroupId },
    });
  }

  /**
   * The list of users in the trustor organization (i.e. users granted access).
   *
   * `GET /api/v2/orgauthorization/trustors/{trustorOrgId}/users`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrusteeUser:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--users
   */
  async getOrgauthorizationTrustorUsers(params: OrganizationAuthorization_getOrgauthorizationTrustorUsersParams, options?: RequestOptions): Promise<Schemas.TrustUserEntityListing> {
    return this.http.request<Schemas.TrustUserEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}/users",
      pathParams: { trustorOrgId: params.trustorOrgId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get Trustee User
   *
   * `GET /api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}`
   * OAuth Scopes: organization-authorization, organization-authorization:readonly
   * Permissions (ANY): authorization:orgTrusteeUser:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--users--trusteeUserId-
   */
  async getOrgauthorizationTrustorUser(params: OrganizationAuthorization_getOrgauthorizationTrustorUserParams, options?: RequestOptions): Promise<Schemas.TrustUser> {
    return this.http.request<Schemas.TrustUser>({
      ...options,
      method: "GET",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}",
      pathParams: { trustorOrgId: params.trustorOrgId, trusteeUserId: params.trusteeUserId },
    });
  }

  /**
   * Add a Trustee user to the trust.
   *
   * `PUT /api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}`
   * OAuth Scopes: organization-authorization
   * Permissions (ALL): authorization:orgTrusteeUser:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustors--trustorOrgId--users--trusteeUserId-
   */
  async putOrgauthorizationTrustorUser(params: OrganizationAuthorization_putOrgauthorizationTrustorUserParams, options?: RequestOptions): Promise<Schemas.TrustUser> {
    return this.http.request<Schemas.TrustUser>({
      ...options,
      method: "PUT",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}",
      pathParams: { trustorOrgId: params.trustorOrgId, trusteeUserId: params.trusteeUserId },
    });
  }

  /**
   * Delete Trustee User
   *
   * `DELETE /api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}`
   * OAuth Scopes: organization-authorization
   * Permissions (ANY): authorization:orgTrusteeUser:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustors--trustorOrgId--users--trusteeUserId-
   */
  async deleteOrgauthorizationTrustorUser(params: OrganizationAuthorization_deleteOrgauthorizationTrustorUserParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}",
      pathParams: { trustorOrgId: params.trustorOrgId, trusteeUserId: params.trusteeUserId },
    });
  }

}
