/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Authorization (authorization)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Authorization_getAuthorizationCustomattributesItemtypeParams {
  /** Item Type */
  itemType: "conversation" | "transcript" | "evaluation" | "workitem";
}

export interface Authorization_postAuthorizationCustomattributesItemtypeParams {
  /** Item Type */
  itemType: "conversation" | "transcript" | "evaluation" | "workitem";
  /** The custom attribute meta data object */
  body: Schemas.AuthzDefaultSearchRequest;
}

export interface Authorization_deleteAuthorizationCustomattributesItemtypeParams {
  /** Item Type */
  itemType: "conversation" | "transcript" | "evaluation" | "workitem";
}

export interface Authorization_getAuthorizationDivisionsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** Include the count of objects contained in the division */
    objectCount?: boolean;
    /** Optionally request specific divisions by their IDs */
    id?: string[];
    /** Search term to filter by division name */
    name?: string;
  };
}

export interface Authorization_postAuthorizationDivisionsParams {
  /** Division */
  body: Schemas.AuthzDivision;
}

export interface Authorization_getAuthorizationDivisionsDeletedParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Authorization_getAuthorizationDivisionsQueryParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Page size (max 200, default 25) */
    pageSize?: string;
    /** Optionally request specific divisions by their IDs */
    id?: string[];
    /** Optionally request specific divisions by division name */
    name?: string;
  };
}

export interface Authorization_getAuthorizationDivisionParams {
  /** Division ID */
  divisionId: string;
  query?: {
    /** Get count of objects in this division, grouped by type */
    objectCount?: "true" | "false";
  };
}

export interface Authorization_putAuthorizationDivisionParams {
  /** Division ID */
  divisionId: string;
  /** Updated division data */
  body: Schemas.AuthzDivision;
}

export interface Authorization_deleteAuthorizationDivisionParams {
  /** Division ID */
  divisionId: string;
  query?: {
    /** DEPRECATED -  Force delete this division. Warning: This option may cause any remaining objects in this division to be inaccessible. */
    force?: boolean;
  };
}

export interface Authorization_getAuthorizationDivisionGrantsParams {
  /** Division ID */
  divisionId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Authorization_postAuthorizationDivisionObjectParams {
  /** Division ID */
  divisionId: string;
  /** The type of the objects. Must be one of the valid object types */
  objectType: "QUEUE" | "CAMPAIGN" | "CONTACTLIST" | "DNCLIST" | "EMAILCAMPAIGN" | "MESSAGINGCAMPAIGN" | "MANAGEMENTUNIT" | "BUSINESSUNIT" | "FLOW" | "FLOWMILESTONE" | "FLOWOUTCOME" | "USER" | "CALLROUTE" | "EMERGENCYGROUPS" | "ROUTINGSCHEDULES" | "ROUTINGSCHEDULEGROUPS" | "DATATABLES" | "TEAM" | "WORKBIN" | "WORKTYPE" | "EXTENSIONPOOL" | "SKILLGROUP" | "SCRIPT" | "LIBRARY";
  /** Object Id List */
  body: string[];
}

export interface Authorization_postAuthorizationDivisionRestoreParams {
  /** Division ID */
  divisionId: string;
  /** Recreated division data */
  body: Schemas.AuthzDivision;
}

export interface Authorization_getAuthorizationDivisionspermittedMeParams {
  query: {
    /** Search term to filter by division name */
    name?: string;
    /** The permission string, including the object to access, e.g. routing:queue:view */
    permission: string;
  };
}

export interface Authorization_getAuthorizationDivisionspermittedPagedMeParams {
  query: {
    /** The permission string, including the object to access, e.g. routing:queue:view */
    permission: string;
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Authorization_getAuthorizationDivisionspermittedPagedSubjectIdParams {
  /** Subject ID (user or group) */
  subjectId: string;
  query: {
    /** The permission string, including the object to access, e.g. routing:queue:view */
    permission: string;
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Authorization_getAuthorizationPermissionsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Query filter type */
    queryType?: "domain" | "permission";
    /** Comma-separated list of permissions or domains to query */
    query?: string;
  };
}

export interface Authorization_getAuthorizationPoliciesParams {
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: number;
  };
}

export interface Authorization_getAuthorizationPoliciesSubjectSubjectIdParams {
  /** The ID of the subject to which policies are applied */
  subjectId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: number;
  };
}

export interface Authorization_getAuthorizationPoliciesTargetParams {
  /** The domain:entity:action resource target to which policies are applied */
  targetName: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: number;
  };
}

export interface Authorization_postAuthorizationPoliciesTargetParams {
  /** The domain:entity:action target to which the policy will be applied */
  targetName: string;
  /** Access control policy */
  body: Schemas.AuthorizationPolicy;
  query?: {
    /** Skip lockout check; if true, policy will not be evaluated against current context for lockout risk */
    skipLockoutCheck?: boolean;
  };
}

export interface Authorization_putAuthorizationPoliciesTargetParams {
  /** The domain:entity:action target to which the policy will be applied */
  targetName: string;
  /** Access control policy */
  body: Schemas.AuthorizationPolicy;
  query?: {
    /** Skip lockout check; if true, policy will not be evaluated against current context for lockout risk */
    skipLockoutCheck?: boolean;
  };
}

export interface Authorization_getAuthorizationPoliciesTargetSubjectSubjectIdParams {
  /** The domain:entity:action resource target to which the policy is applied */
  targetName: string;
  /** The ID of the subject to which the policy is applied */
  subjectId: string;
}

export interface Authorization_deleteAuthorizationPoliciesTargetSubjectSubjectIdParams {
  /** The domain:entity:action target to which the policy is applied */
  targetName: string;
  /** The ID of the subject to which the policy is applied */
  subjectId: string;
}

export interface Authorization_postAuthorizationPoliciesTargetValidateParams {
  /** The domain:entity:action target to which the policy will be applied */
  targetName: string;
  /** Access control policy */
  body: Schemas.AuthorizationPolicy;
}

export interface Authorization_getAuthorizationPolicyParams {
  /** The ID of the policy to retrieve */
  policyId: string;
}

export interface Authorization_putAuthorizationPolicyParams {
  /** The ID of the policy to update */
  policyId: string;
  /** Access control policy */
  body: Schemas.AuthorizationPolicy;
  query?: {
    /** Skip lockout check; if true, policy will not be evaluated against current context for lockout risk */
    skipLockoutCheck?: boolean;
  };
}

export interface Authorization_getAuthorizationPolicyAttributesParams {
  /** The ID of the policy to retrieve attributes */
  policyId: string;
}

export interface Authorization_postAuthorizationPolicySimulateParams {
  /** The ID of the policy to test the simulated data against */
  policyId: string;
  /** A map of attribute names to type and simulated data value */
  body: Schemas.PolicyTestPayload;
}

export interface Authorization_getAuthorizationRolesParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    name?: string;
    permission?: string[];
    defaultRoleId?: string[];
    userCount?: boolean;
    /** id */
    id?: string[];
  };
}

export interface Authorization_postAuthorizationRolesParams {
  /** Organization role */
  body: Schemas.DomainOrganizationRoleCreate;
}

export interface Authorization_postAuthorizationRolesDefaultParams {
  query?: {
    /** Restore default roles */
    force?: boolean;
  };
}

export interface Authorization_putAuthorizationRolesDefaultParams {
  /** Organization roles list */
  body: Schemas.DomainOrganizationRole[];
}

export interface Authorization_putAuthorizationRolesSettingsParams {
  /** Authorization Role Settings */
  body: Schemas.RoleSettings;
}

export interface Authorization_getAuthorizationRoleComparedefaultRightRoleIdParams {
  /** Left Role ID */
  leftRoleId: string;
  /** Right Role id */
  rightRoleId: string;
}

export interface Authorization_postAuthorizationRoleComparedefaultRightRoleIdParams {
  /** Left Role ID */
  leftRoleId: string;
  /** Right Role id */
  rightRoleId: string;
  /** Organization role */
  body: Schemas.DomainOrganizationRole;
}

export interface Authorization_getAuthorizationRoleParams {
  /** Role ID */
  roleId: string;
  query?: {
    /** Fetch the count of users who have this role granted in at least one division. Setting this value or defaulting to 'true' can lead to slower load times or timeouts for role queries with large member counts. */
    userCount?: "true" | "false";
    /** Which fields, if any, to expand. "unusedPermissions" returns the permissions not used for the role */
    expand?: "unusedPermissions"[];
  };
}

export interface Authorization_postAuthorizationRoleParams {
  /** Role ID */
  roleId: string;
  /** Subjects and Divisions */
  body: Schemas.SubjectDivisions;
  query?: {
    /** what the type of the subjects are (PC_GROUP, PC_USER or PC_OAUTH_CLIENT) */
    subjectType?: string;
  };
}

export interface Authorization_putAuthorizationRoleParams {
  /** Role ID */
  roleId: string;
  /** Organization role */
  body: Schemas.DomainOrganizationRoleUpdate;
}

export interface Authorization_patchAuthorizationRoleParams {
  /** Role ID */
  roleId: string;
  /** Organization role */
  body: Schemas.DomainOrganizationRole;
}

export interface Authorization_deleteAuthorizationRoleParams {
  /** Role ID */
  roleId: string;
}

export interface Authorization_getAuthorizationRoleSubjectgrantsParams {
  /** Role ID */
  roleId: string;
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
  };
}

export interface Authorization_getAuthorizationRoleUsersParams {
  /** Role ID */
  roleId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Authorization_putAuthorizationRoleUsersAddParams {
  /** Role ID */
  roleId: string;
  /** List of user IDs */
  body: string[];
}

export interface Authorization_putAuthorizationRoleUsersRemoveParams {
  /** Role ID */
  roleId: string;
  /** List of user IDs */
  body: string[];
}

export interface Authorization_patchAuthorizationSettingsParams {
  /** Authorization Settings */
  body: Schemas.AuthorizationSettings;
}

export interface Authorization_getAuthorizationSubjectsMeParams {
  query?: {
    /** Include multiple entries with the same role and division but different subjects */
    includeDuplicates?: "true" | "false";
    /** Include full role data with permission policies for each grant */
    includeFullRoles?: "true" | "false";
  };
}

export interface Authorization_getAuthorizationSubjectsRolecountsParams {
  query?: {
    /** id */
    id?: string[];
  };
}

export interface Authorization_getAuthorizationSubjectParams {
  /** Subject ID (user or group) */
  subjectId: string;
  query?: {
    /** Include multiple entries with the same role and division but different subjects */
    includeDuplicates?: "true" | "false";
    /** Include full role data with permission policies for each grant */
    includeFullRoles?: "true" | "false";
  };
}

export interface Authorization_postAuthorizationSubjectBulkaddParams {
  /** Subject ID (user or group) */
  subjectId: string;
  /** Pairs of role and division IDs */
  body: Schemas.RoleDivisionGrants;
  query?: {
    /** what the type of the subject is (PC_GROUP, PC_USER or PC_OAUTH_CLIENT) */
    subjectType?: string;
  };
}

export interface Authorization_postAuthorizationSubjectBulkremoveParams {
  /** Subject ID (user or group) */
  subjectId: string;
  /** Pairs of role and division IDs */
  body: Schemas.RoleDivisionGrants;
}

export interface Authorization_postAuthorizationSubjectBulkreplaceParams {
  /** Subject ID (user or group) */
  subjectId: string;
  /** Pairs of role and division IDs */
  body: Schemas.RoleDivisionGrants;
  query?: {
    /** what the type of the subject is (PC_GROUP, PC_USER or PC_OAUTH_CLIENT) */
    subjectType?: string;
  };
}

export interface Authorization_postAuthorizationSubjectDivisionsQueryParams {
  /** Subject ID (user or group) */
  subjectId: string;
  /** DivisionPermissionQuery */
  body: string[];
}

export interface Authorization_postAuthorizationSubjectDivisionRoleParams {
  /** Subject ID (user or group) */
  subjectId: string;
  /** the id of the division to which to make the grant */
  divisionId: string;
  /** the id of the role to grant */
  roleId: string;
  query?: {
    /** what the type of the subject is: PC_GROUP, PC_USER or PC_OAUTH_CLIENT (note: for cross-org authorization, please use the Organization Authorization endpoints) */
    subjectType?: string;
  };
}

export interface Authorization_deleteAuthorizationSubjectDivisionRoleParams {
  /** Subject ID (user or group) */
  subjectId: string;
  /** the id of the division of the grant */
  divisionId: string;
  /** the id of the role of the grant */
  roleId: string;
}

export interface Authorization_getUserRolesParams {
  /** User ID */
  subjectId: string;
}

export interface Authorization_putUserRolesParams {
  /** User ID */
  subjectId: string;
  /** List of roles */
  body: string[];
}

/**
 * Authorization API (63 operations).
 * Roles and permissions
 * @see https://developer.mypurecloud.com/api/rest/v2/authorization/
 */
export class AuthorizationApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get the default search criteria for an itemType.
   *
   * `GET /api/v2/authorization/customattributes/itemtypes/{itemType}`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:defaultSearchCriteria:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-customattributes-itemtypes--itemType-
   */
  async getAuthorizationCustomattributesItemtype(params: Authorization_getAuthorizationCustomattributesItemtypeParams, options?: RequestOptions): Promise<Schemas.AuthzDefaultSearchResponse> {
    return this.http.request<Schemas.AuthzDefaultSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/customattributes/itemtypes/{itemType}",
      pathParams: { itemType: params.itemType },
    });
  }

  /**
   * Add a new default search criteria for an itemType.
   *
   * `POST /api/v2/authorization/customattributes/itemtypes/{itemType}`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:defaultSearchCriteria:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-customattributes-itemtypes--itemType-
   */
  async postAuthorizationCustomattributesItemtype(params: Authorization_postAuthorizationCustomattributesItemtypeParams, options?: RequestOptions): Promise<Schemas.AuthzDefaultSearchResponse> {
    return this.http.request<Schemas.AuthzDefaultSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/customattributes/itemtypes/{itemType}",
      pathParams: { itemType: params.itemType },
      body: params.body,
    });
  }

  /**
   * Delete the default search criteria for an itemType.
   *
   * `DELETE /api/v2/authorization/customattributes/itemtypes/{itemType}`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:defaultSearchCriteria:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-customattributes-itemtypes--itemType-
   */
  async deleteAuthorizationCustomattributesItemtype(params: Authorization_deleteAuthorizationCustomattributesItemtypeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/authorization/customattributes/itemtypes/{itemType}",
      pathParams: { itemType: params.itemType },
    });
  }

  /**
   * Retrieve a list of all divisions defined for the organization
   *
   * Request specific divisions by id using a query param "id", e.g.
   * ?id=5f777167-63be-4c24-ad41-374155d9e28b&id=72e9fb25-c484-488d-9312-7acba82435b3
   *
   * `GET /api/v2/authorization/divisions`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions
   */
  async getAuthorizationDivisions(params: Authorization_getAuthorizationDivisionsParams = {}, options?: RequestOptions): Promise<Schemas.AuthzDivisionEntityListing> {
    return this.http.request<Schemas.AuthzDivisionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisions",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a division.
   *
   * `POST /api/v2/authorization/divisions`
   * OAuth Scopes: authorization
   * Permissions (ALL): authorization:division:add, authorization:grant:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-divisions
   */
  async postAuthorizationDivisions(params: Authorization_postAuthorizationDivisionsParams, options?: RequestOptions): Promise<Schemas.AuthzDivision> {
    return this.http.request<Schemas.AuthzDivision>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/divisions",
      body: params.body,
    });
  }

  /**
   * Get a list of soft deleted divisions for the org
   *
   * `GET /api/v2/authorization/divisions/deleted`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:divisionDeleted:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions-deleted
   */
  async getAuthorizationDivisionsDeleted(params: Authorization_getAuthorizationDivisionsDeletedParams = {}, options?: RequestOptions): Promise<Schemas.AuthzDivisionEntityListing> {
    return this.http.request<Schemas.AuthzDivisionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisions/deleted",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieve the home division for the organization.
   *
   * Will not include object counts.
   *
   * `GET /api/v2/authorization/divisions/home`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions-home
   */
  async getAuthorizationDivisionsHome(options?: RequestOptions): Promise<Schemas.AuthzDivision> {
    return this.http.request<Schemas.AuthzDivision>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisions/home",
    });
  }

  /**
   * Returns the maximum allowed number of divisions.
   *
   * `GET /api/v2/authorization/divisions/limit`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions-limit
   */
  async getAuthorizationDivisionsLimit(options?: RequestOptions): Promise<number> {
    return this.http.request<number>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisions/limit",
    });
  }

  /**
   * Retrieve a list of all divisions defined for the organization with cursor
   *
   * Use "after" and "before" param to fetch next/previous page}
   *
   * `GET /api/v2/authorization/divisions/query`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions-query
   */
  async getAuthorizationDivisionsQuery(params: Authorization_getAuthorizationDivisionsQueryParams = {}, options?: RequestOptions): Promise<Schemas.AuthzDivisionCursorListing> {
    return this.http.request<Schemas.AuthzDivisionCursorListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisions/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Returns an authorization division.
   *
   * `GET /api/v2/authorization/divisions/{divisionId}`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions--divisionId-
   */
  async getAuthorizationDivision(params: Authorization_getAuthorizationDivisionParams, options?: RequestOptions): Promise<Schemas.AuthzDivision> {
    return this.http.request<Schemas.AuthzDivision>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisions/{divisionId}",
      pathParams: { divisionId: params.divisionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a division.
   *
   * `PUT /api/v2/authorization/divisions/{divisionId}`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:division:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-divisions--divisionId-
   */
  async putAuthorizationDivision(params: Authorization_putAuthorizationDivisionParams, options?: RequestOptions): Promise<Schemas.AuthzDivision> {
    return this.http.request<Schemas.AuthzDivision>({
      ...options,
      method: "PUT",
      path: "/api/v2/authorization/divisions/{divisionId}",
      pathParams: { divisionId: params.divisionId },
      body: params.body,
    });
  }

  /**
   * Delete a division.
   *
   * `DELETE /api/v2/authorization/divisions/{divisionId}`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:division:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-divisions--divisionId-
   */
  async deleteAuthorizationDivision(params: Authorization_deleteAuthorizationDivisionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/authorization/divisions/{divisionId}",
      pathParams: { divisionId: params.divisionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Gets all grants for a given division.
   *
   * Returns all grants assigned to a given division. Maximum page size is 500.
   *
   * `GET /api/v2/authorization/divisions/{divisionId}/grants`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:grant:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions--divisionId--grants
   */
  async getAuthorizationDivisionGrants(params: Authorization_getAuthorizationDivisionGrantsParams, options?: RequestOptions): Promise<Schemas.AuthzDivisionGrantEntityListing> {
    return this.http.request<Schemas.AuthzDivisionGrantEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisions/{divisionId}/grants",
      pathParams: { divisionId: params.divisionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Assign a list of objects to a division
   *
   * Set the division of a specified list of objects. The objects must all be of the same type, one of:
   * CAMPAIGN, MANAGEMENTUNIT, FLOW, QUEUE, DATATABLES or USER.
   * The body of the request is a list of object IDs, which are expected to be
   * GUIDs, e.g. ["206ce31f-61ec-40ed-a8b1-be6f06303998","250a754e-f5e4-4f51-800f-a92f09d3bf8c"]
   *
   * `POST /api/v2/authorization/divisions/{divisionId}/objects/{objectType}`
   * OAuth Scopes: authorization
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-divisions--divisionId--objects--objectType-
   */
  async postAuthorizationDivisionObject(params: Authorization_postAuthorizationDivisionObjectParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/divisions/{divisionId}/objects/{objectType}",
      pathParams: { divisionId: params.divisionId, objectType: params.objectType },
      body: params.body,
    });
  }

  /**
   * Recreate a previously deleted division.
   *
   * `POST /api/v2/authorization/divisions/{divisionId}/restore`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:division:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-divisions--divisionId--restore
   */
  async postAuthorizationDivisionRestore(params: Authorization_postAuthorizationDivisionRestoreParams, options?: RequestOptions): Promise<Schemas.AuthzDivision> {
    return this.http.request<Schemas.AuthzDivision>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/divisions/{divisionId}/restore",
      pathParams: { divisionId: params.divisionId },
      body: params.body,
    });
  }

  /**
   * Returns which divisions the current user has the given permission in.
   *
   * This route is deprecated, use authorization/divisionspermitted/paged/me instead.
   *
   * `GET /api/v2/authorization/divisionspermitted/me`
   * OAuth Scopes: authorization, authorization:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-me
   */
  async getAuthorizationDivisionspermittedMe(params: Authorization_getAuthorizationDivisionspermittedMeParams, options?: RequestOptions): Promise<Schemas.AuthzDivision[]> {
    return this.http.request<Schemas.AuthzDivision[]>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisionspermitted/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Returns which divisions the current user has the given permission in.
   *
   * `GET /api/v2/authorization/divisionspermitted/paged/me`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-paged-me
   */
  async getAuthorizationDivisionspermittedPagedMe(params: Authorization_getAuthorizationDivisionspermittedPagedMeParams, options?: RequestOptions): Promise<Schemas.DivsPermittedEntityListing> {
    return this.http.request<Schemas.DivsPermittedEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisionspermitted/paged/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Returns which divisions the specified user has the given permission in.
   *
   * This route is deprecated, use authorization/divisionspermitted/paged/me instead.
   *
   * `GET /api/v2/authorization/divisionspermitted/paged/{subjectId}`
   * OAuth Scopes: authorization, authorization:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-paged--subjectId-
   */
  async getAuthorizationDivisionspermittedPagedSubjectId(params: Authorization_getAuthorizationDivisionspermittedPagedSubjectIdParams, options?: RequestOptions): Promise<Schemas.DivsPermittedEntityListing> {
    return this.http.request<Schemas.DivsPermittedEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/divisionspermitted/paged/{subjectId}",
      pathParams: { subjectId: params.subjectId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get all permissions.
   *
   * Retrieve a list of all permission defined in the system.
   *
   * `GET /api/v2/authorization/permissions`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-permissions
   */
  async getAuthorizationPermissions(params: Authorization_getAuthorizationPermissionsParams = {}, options?: RequestOptions): Promise<Schemas.PermissionCollectionEntityListing> {
    return this.http.request<Schemas.PermissionCollectionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/permissions",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a page of access policies for an organization
   *
   * `GET /api/v2/authorization/policies`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:policy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies
   */
  async getAuthorizationPolicies(params: Authorization_getAuthorizationPoliciesParams = {}, options?: RequestOptions): Promise<Schemas.AuthorizationPolicyEntityListing> {
    return this.http.request<Schemas.AuthorizationPolicyEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/policies",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a page of access policies for a given subject
   *
   * `GET /api/v2/authorization/policies/subject/{subjectId}`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:policy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies-subject--subjectId-
   */
  async getAuthorizationPoliciesSubjectSubjectId(params: Authorization_getAuthorizationPoliciesSubjectSubjectIdParams, options?: RequestOptions): Promise<Schemas.AuthorizationPolicyEntityListing> {
    return this.http.request<Schemas.AuthorizationPolicyEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/policies/subject/{subjectId}",
      pathParams: { subjectId: params.subjectId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a map of policy targets to valid attributes for those targets
   *
   * `GET /api/v2/authorization/policies/targets`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:policy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies-targets
   */
  async getAuthorizationPoliciesTargets(options?: RequestOptions): Promise<Schemas.TargetAttributes> {
    return this.http.request<Schemas.TargetAttributes>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/policies/targets",
    });
  }

  /**
   * Get a page of access policies for a given policy target
   *
   * `GET /api/v2/authorization/policies/targets/{targetName}`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:policy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies-targets--targetName-
   */
  async getAuthorizationPoliciesTarget(params: Authorization_getAuthorizationPoliciesTargetParams, options?: RequestOptions): Promise<Schemas.AuthorizationPolicyEntityListing> {
    return this.http.request<Schemas.AuthorizationPolicyEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/policies/targets/{targetName}",
      pathParams: { targetName: params.targetName },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add an access control policy for a specified resource target and subject
   *
   * `POST /api/v2/authorization/policies/targets/{targetName}`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:policy:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-policies-targets--targetName-
   */
  async postAuthorizationPoliciesTarget(params: Authorization_postAuthorizationPoliciesTargetParams, options?: RequestOptions): Promise<Schemas.AuthorizationPolicy> {
    return this.http.request<Schemas.AuthorizationPolicy>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/policies/targets/{targetName}",
      pathParams: { targetName: params.targetName },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Add an access control policy for a specified resource target and subject, overwriting any existing policy
   *
   * `PUT /api/v2/authorization/policies/targets/{targetName}`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:policy:add, authorization:policy:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-policies-targets--targetName-
   */
  async putAuthorizationPoliciesTarget(params: Authorization_putAuthorizationPoliciesTargetParams, options?: RequestOptions): Promise<Schemas.AuthorizationPolicy> {
    return this.http.request<Schemas.AuthorizationPolicy>({
      ...options,
      method: "PUT",
      path: "/api/v2/authorization/policies/targets/{targetName}",
      pathParams: { targetName: params.targetName },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get an access control policy for a specified resource target and subject
   *
   * `GET /api/v2/authorization/policies/targets/{targetName}/subject/{subjectId}`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:policy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies-targets--targetName--subject--subjectId-
   */
  async getAuthorizationPoliciesTargetSubjectSubjectId(params: Authorization_getAuthorizationPoliciesTargetSubjectSubjectIdParams, options?: RequestOptions): Promise<Schemas.AuthorizationPolicy> {
    return this.http.request<Schemas.AuthorizationPolicy>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/policies/targets/{targetName}/subject/{subjectId}",
      pathParams: { targetName: params.targetName, subjectId: params.subjectId },
    });
  }

  /**
   * Delete an access control policy
   *
   * `DELETE /api/v2/authorization/policies/targets/{targetName}/subject/{subjectId}`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:policy:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-policies-targets--targetName--subject--subjectId-
   */
  async deleteAuthorizationPoliciesTargetSubjectSubjectId(params: Authorization_deleteAuthorizationPoliciesTargetSubjectSubjectIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/authorization/policies/targets/{targetName}/subject/{subjectId}",
      pathParams: { targetName: params.targetName, subjectId: params.subjectId },
    });
  }

  /**
   * Validate the conditions and attributes of an access control policy for a specified resource target
   *
   * `POST /api/v2/authorization/policies/targets/{targetName}/validate`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:policy:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-policies-targets--targetName--validate
   */
  async postAuthorizationPoliciesTargetValidate(params: Authorization_postAuthorizationPoliciesTargetValidateParams, options?: RequestOptions): Promise<Schemas.ValidationErrorListing> {
    return this.http.request<Schemas.ValidationErrorListing>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/policies/targets/{targetName}/validate",
      pathParams: { targetName: params.targetName },
      body: params.body,
    });
  }

  /**
   * Get an access control policy with the specified policy ID
   *
   * `GET /api/v2/authorization/policies/{policyId}`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:policy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies--policyId-
   */
  async getAuthorizationPolicy(params: Authorization_getAuthorizationPolicyParams, options?: RequestOptions): Promise<Schemas.AuthorizationPolicy> {
    return this.http.request<Schemas.AuthorizationPolicy>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/policies/{policyId}",
      pathParams: { policyId: params.policyId },
    });
  }

  /**
   * Update an access control policy with a given ID
   *
   * `PUT /api/v2/authorization/policies/{policyId}`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:policy:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-policies--policyId-
   */
  async putAuthorizationPolicy(params: Authorization_putAuthorizationPolicyParams, options?: RequestOptions): Promise<Schemas.AuthorizationPolicy> {
    return this.http.request<Schemas.AuthorizationPolicy>({
      ...options,
      method: "PUT",
      path: "/api/v2/authorization/policies/{policyId}",
      pathParams: { policyId: params.policyId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get the list of attributes used to evaluate an access control policy with the specified policy ID
   *
   * `GET /api/v2/authorization/policies/{policyId}/attributes`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:policy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies--policyId--attributes
   */
  async getAuthorizationPolicyAttributes(params: Authorization_getAuthorizationPolicyAttributesParams, options?: RequestOptions): Promise<Schemas.PolicyAttributeSet> {
    return this.http.request<Schemas.PolicyAttributeSet>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/policies/{policyId}/attributes",
      pathParams: { policyId: params.policyId },
    });
  }

  /**
   * Simulate a request and evaluate the specified policy ID against the provided values
   *
   * `POST /api/v2/authorization/policies/{policyId}/simulate`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:policy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-policies--policyId--simulate
   */
  async postAuthorizationPolicySimulate(params: Authorization_postAuthorizationPolicySimulateParams, options?: RequestOptions): Promise<Schemas.PolicyTestResult> {
    return this.http.request<Schemas.PolicyTestResult>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/policies/{policyId}/simulate",
      pathParams: { policyId: params.policyId },
      body: params.body,
    });
  }

  /**
   * Get the list of enabled products
   *
   * Gets the list of enabled products. Some example product names are: collaborateFree, collaboratePro, communicate, and engage.
   *
   * `GET /api/v2/authorization/products`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-products
   */
  async getAuthorizationProducts(options?: RequestOptions): Promise<Schemas.OrganizationProductEntityListing> {
    return this.http.request<Schemas.OrganizationProductEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/products",
    });
  }

  /**
   * Retrieve a list of all roles defined for the organization
   *
   * `GET /api/v2/authorization/roles`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:role:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles
   */
  async getAuthorizationRoles(params: Authorization_getAuthorizationRolesParams = {}, options?: RequestOptions): Promise<Schemas.OrganizationRoleEntityListing> {
    return this.http.request<Schemas.OrganizationRoleEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/roles",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", permission: "multi", defaultRoleId: "multi", id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create an organization role.
   *
   * `POST /api/v2/authorization/roles`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:role:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-roles
   */
  async postAuthorizationRoles(params: Authorization_postAuthorizationRolesParams, options?: RequestOptions): Promise<Schemas.DomainOrganizationRole> {
    return this.http.request<Schemas.DomainOrganizationRole>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/roles",
      body: params.body,
    });
  }

  /**
   * Restores all default roles
   *
   * This endpoint serves several purposes. 1. It provides the org with default roles. This is important for default roles that will be added after go-live (they can retroactively add the new default-role). Note: When not using a query param of force=true, it only adds the default roles not configured for the org; it does not overwrite roles. 2. Using the query param force=true, you can restore all default roles. Note: This does not have an effect on custom roles.
   *
   * `POST /api/v2/authorization/roles/default`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:role:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-roles-default
   */
  async postAuthorizationRolesDefault(params: Authorization_postAuthorizationRolesDefaultParams = {}, options?: RequestOptions): Promise<Schemas.OrganizationRoleEntityListing> {
    return this.http.request<Schemas.OrganizationRoleEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/roles/default",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Restore specified default roles
   *
   * `PUT /api/v2/authorization/roles/default`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:role:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles-default
   */
  async putAuthorizationRolesDefault(params: Authorization_putAuthorizationRolesDefaultParams, options?: RequestOptions): Promise<Schemas.OrganizationRoleEntityListing> {
    return this.http.request<Schemas.OrganizationRoleEntityListing>({
      ...options,
      method: "PUT",
      path: "/api/v2/authorization/roles/default",
      body: params.body,
    });
  }

  /**
   * Get authorization role settings
   *
   * `GET /api/v2/authorization/roles/settings`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:settings:view, directory:organization:admin
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles-settings
   */
  async getAuthorizationRolesSettings(options?: RequestOptions): Promise<Schemas.RoleSettings> {
    return this.http.request<Schemas.RoleSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/roles/settings",
    });
  }

  /**
   * Change authorization role settings
   *
   * Change role settings
   *
   * `PUT /api/v2/authorization/roles/settings`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:settings:edit, directory:organization:admin
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles-settings
   */
  async putAuthorizationRolesSettings(params: Authorization_putAuthorizationRolesSettingsParams, options?: RequestOptions): Promise<Schemas.RoleSettings> {
    return this.http.request<Schemas.RoleSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/authorization/roles/settings",
      body: params.body,
    });
  }

  /**
   * Get an org role to default role comparison
   *
   * Compares any organization role to a default role id and show differences
   *
   * `GET /api/v2/authorization/roles/{leftRoleId}/comparedefault/{rightRoleId}`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:role:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles--leftRoleId--comparedefault--rightRoleId-
   */
  async getAuthorizationRoleComparedefaultRightRoleId(params: Authorization_getAuthorizationRoleComparedefaultRightRoleIdParams, options?: RequestOptions): Promise<Schemas.DomainOrgRoleDifference> {
    return this.http.request<Schemas.DomainOrgRoleDifference>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/roles/{leftRoleId}/comparedefault/{rightRoleId}",
      pathParams: { leftRoleId: params.leftRoleId, rightRoleId: params.rightRoleId },
    });
  }

  /**
   * Get an unsaved org role to default role comparison
   *
   * Allows users to compare their existing roles in an unsaved state to its default role
   *
   * `POST /api/v2/authorization/roles/{leftRoleId}/comparedefault/{rightRoleId}`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:role:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-roles--leftRoleId--comparedefault--rightRoleId-
   */
  async postAuthorizationRoleComparedefaultRightRoleId(params: Authorization_postAuthorizationRoleComparedefaultRightRoleIdParams, options?: RequestOptions): Promise<Schemas.DomainOrgRoleDifference> {
    return this.http.request<Schemas.DomainOrgRoleDifference>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/roles/{leftRoleId}/comparedefault/{rightRoleId}",
      pathParams: { leftRoleId: params.leftRoleId, rightRoleId: params.rightRoleId },
      body: params.body,
    });
  }

  /**
   * Get a single organization role.
   *
   * Get the organization role specified by its ID.
   *
   * `GET /api/v2/authorization/roles/{roleId}`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:role:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles--roleId-
   */
  async getAuthorizationRole(params: Authorization_getAuthorizationRoleParams, options?: RequestOptions): Promise<Schemas.DomainOrganizationRole> {
    return this.http.request<Schemas.DomainOrganizationRole>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/roles/{roleId}",
      pathParams: { roleId: params.roleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Bulk-grant subjects and divisions with an organization role.
   *
   * `POST /api/v2/authorization/roles/{roleId}`
   * OAuth Scopes: authorization
   * Permissions (ALL): authorization:grant:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-roles--roleId-
   */
  async postAuthorizationRole(params: Authorization_postAuthorizationRoleParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/roles/{roleId}",
      pathParams: { roleId: params.roleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Update an organization role.
   *
   * Update
   *
   * `PUT /api/v2/authorization/roles/{roleId}`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:role:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles--roleId-
   */
  async putAuthorizationRole(params: Authorization_putAuthorizationRoleParams, options?: RequestOptions): Promise<Schemas.DomainOrganizationRole> {
    return this.http.request<Schemas.DomainOrganizationRole>({
      ...options,
      method: "PUT",
      path: "/api/v2/authorization/roles/{roleId}",
      pathParams: { roleId: params.roleId },
      body: params.body,
    });
  }

  /**
   * Patch Organization Role for needsUpdate Field
   *
   * `PATCH /api/v2/authorization/roles/{roleId}`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:role:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-authorization-roles--roleId-
   */
  async patchAuthorizationRole(params: Authorization_patchAuthorizationRoleParams, options?: RequestOptions): Promise<Schemas.DomainOrganizationRole> {
    return this.http.request<Schemas.DomainOrganizationRole>({
      ...options,
      method: "PATCH",
      path: "/api/v2/authorization/roles/{roleId}",
      pathParams: { roleId: params.roleId },
      body: params.body,
    });
  }

  /**
   * Delete an organization role.
   *
   * `DELETE /api/v2/authorization/roles/{roleId}`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:role:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-roles--roleId-
   */
  async deleteAuthorizationRole(params: Authorization_deleteAuthorizationRoleParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/authorization/roles/{roleId}",
      pathParams: { roleId: params.roleId },
    });
  }

  /**
   * Get the subjects' granted divisions in the specified role.
   *
   * Includes the divisions for which the subject has a grant.
   *
   * `GET /api/v2/authorization/roles/{roleId}/subjectgrants`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:role:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles--roleId--subjectgrants
   */
  async getAuthorizationRoleSubjectgrants(params: Authorization_getAuthorizationRoleSubjectgrantsParams, options?: RequestOptions): Promise<Schemas.SubjectDivisionGrantsEntityListing> {
    return this.http.request<Schemas.SubjectDivisionGrantsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/roles/{roleId}/subjectgrants",
      pathParams: { roleId: params.roleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a list of the users in a specified role.
   *
   * Get an array of the UUIDs of the users in the specified role.
   *
   * `GET /api/v2/authorization/roles/{roleId}/users`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles--roleId--users
   */
  async getAuthorizationRoleUsers(params: Authorization_getAuthorizationRoleUsersParams, options?: RequestOptions): Promise<Schemas.UserReferenceEntityListing> {
    return this.http.request<Schemas.UserReferenceEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/roles/{roleId}/users",
      pathParams: { roleId: params.roleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Sets the users for the role
   *
   * `PUT /api/v2/authorization/roles/{roleId}/users/add`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:grant:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles--roleId--users-add
   */
  async putAuthorizationRoleUsersAdd(params: Authorization_putAuthorizationRoleUsersAddParams, options?: RequestOptions): Promise<string[]> {
    return this.http.request<string[]>({
      ...options,
      method: "PUT",
      path: "/api/v2/authorization/roles/{roleId}/users/add",
      pathParams: { roleId: params.roleId },
      body: params.body,
    });
  }

  /**
   * Removes the users from the role
   *
   * `PUT /api/v2/authorization/roles/{roleId}/users/remove`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:grant:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles--roleId--users-remove
   */
  async putAuthorizationRoleUsersRemove(params: Authorization_putAuthorizationRoleUsersRemoveParams, options?: RequestOptions): Promise<string[]> {
    return this.http.request<string[]>({
      ...options,
      method: "PUT",
      path: "/api/v2/authorization/roles/{roleId}/users/remove",
      pathParams: { roleId: params.roleId },
      body: params.body,
    });
  }

  /**
   * Get authorization settings
   *
   * `GET /api/v2/authorization/settings`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:settings:view, directory:organization:admin
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-settings
   */
  async getAuthorizationSettings(options?: RequestOptions): Promise<Schemas.AuthorizationSettings> {
    return this.http.request<Schemas.AuthorizationSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/settings",
    });
  }

  /**
   * Change authorization settings
   *
   * `PATCH /api/v2/authorization/settings`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:settings:edit, directory:organization:admin
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-authorization-settings
   */
  async patchAuthorizationSettings(params: Authorization_patchAuthorizationSettingsParams, options?: RequestOptions): Promise<Schemas.AuthorizationSettings> {
    return this.http.request<Schemas.AuthorizationSettings>({
      ...options,
      method: "PATCH",
      path: "/api/v2/authorization/settings",
      body: params.body,
    });
  }

  /**
   * Returns a listing of roles and permissions for the currently authenticated user.
   *
   * `GET /api/v2/authorization/subjects/me`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects-me
   */
  async getAuthorizationSubjectsMe(params: Authorization_getAuthorizationSubjectsMeParams = {}, options?: RequestOptions): Promise<Schemas.AuthzSubject> {
    return this.http.request<Schemas.AuthzSubject>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/subjects/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the count of roles granted to a list of subjects
   *
   * `GET /api/v2/authorization/subjects/rolecounts`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:grant:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects-rolecounts
   */
  async getAuthorizationSubjectsRolecounts(params: Authorization_getAuthorizationSubjectsRolecountsParams = {}, options?: RequestOptions): Promise<{ [key: string]: { [key: string]: unknown } }> {
    return this.http.request<{ [key: string]: { [key: string]: unknown } }>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/subjects/rolecounts",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Returns a listing of roles and permissions for a user.
   *
   * `GET /api/v2/authorization/subjects/{subjectId}`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:grant:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects--subjectId-
   */
  async getAuthorizationSubject(params: Authorization_getAuthorizationSubjectParams, options?: RequestOptions): Promise<Schemas.AuthzSubject> {
    return this.http.request<Schemas.AuthzSubject>({
      ...options,
      method: "GET",
      path: "/api/v2/authorization/subjects/{subjectId}",
      pathParams: { subjectId: params.subjectId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Bulk-grant roles and divisions to a subject.
   *
   * `POST /api/v2/authorization/subjects/{subjectId}/bulkadd`
   * OAuth Scopes: authorization
   * Permissions (ALL): authorization:grant:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkadd
   */
  async postAuthorizationSubjectBulkadd(params: Authorization_postAuthorizationSubjectBulkaddParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/subjects/{subjectId}/bulkadd",
      pathParams: { subjectId: params.subjectId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Bulk-remove grants from a subject.
   *
   * `POST /api/v2/authorization/subjects/{subjectId}/bulkremove`
   * OAuth Scopes: authorization
   * Permissions (ALL): authorization:grant:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkremove
   */
  async postAuthorizationSubjectBulkremove(params: Authorization_postAuthorizationSubjectBulkremoveParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/subjects/{subjectId}/bulkremove",
      pathParams: { subjectId: params.subjectId },
      body: params.body,
    });
  }

  /**
   * Replace subject's roles and divisions with the exact list supplied in the request.
   *
   * This operation will not remove grants that are inherited from group membership. It will only set the grants directly applied to the subject.
   *
   * `POST /api/v2/authorization/subjects/{subjectId}/bulkreplace`
   * OAuth Scopes: authorization
   * Permissions (ALL): authorization:grant:add, authorization:grant:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkreplace
   */
  async postAuthorizationSubjectBulkreplace(params: Authorization_postAuthorizationSubjectBulkreplaceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/subjects/{subjectId}/bulkreplace",
      pathParams: { subjectId: params.subjectId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Gets all divisions for a particular user in an org.
   *
   * `POST /api/v2/authorization/subjects/{subjectId}/divisions/query`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:grant:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--divisions-query
   */
  async postAuthorizationSubjectDivisionsQuery(params: Authorization_postAuthorizationSubjectDivisionsQueryParams, options?: RequestOptions): Promise<Schemas.DomainUserDivisionsResultListing> {
    return this.http.request<Schemas.DomainUserDivisionsResultListing>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/subjects/{subjectId}/divisions/query",
      pathParams: { subjectId: params.subjectId },
      body: params.body,
    });
  }

  /**
   * Make a grant of a role in a division
   *
   * `POST /api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}`
   * OAuth Scopes: authorization
   * Permissions (ALL): authorization:grant:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--divisions--divisionId--roles--roleId-
   */
  async postAuthorizationSubjectDivisionRole(params: Authorization_postAuthorizationSubjectDivisionRoleParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}",
      pathParams: { subjectId: params.subjectId, divisionId: params.divisionId, roleId: params.roleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Delete a grant of a role in a division
   *
   * `DELETE /api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}`
   * OAuth Scopes: authorization
   * Permissions (ALL): authorization:grant:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-subjects--subjectId--divisions--divisionId--roles--roleId-
   */
  async deleteAuthorizationSubjectDivisionRole(params: Authorization_deleteAuthorizationSubjectDivisionRoleParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}",
      pathParams: { subjectId: params.subjectId, divisionId: params.divisionId, roleId: params.roleId },
    });
  }

  /**
   * Returns a listing of roles and permissions for a user.
   *
   * `GET /api/v2/users/{subjectId}/roles`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:grant:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--subjectId--roles
   */
  async getUserRoles(params: Authorization_getUserRolesParams, options?: RequestOptions): Promise<Schemas.UserAuthorization> {
    return this.http.request<Schemas.UserAuthorization>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{subjectId}/roles",
      pathParams: { subjectId: params.subjectId },
    });
  }

  /**
   * Sets the user's roles
   *
   * `PUT /api/v2/users/{subjectId}/roles`
   * OAuth Scopes: authorization
   * Permissions (ANY): authorization:grant:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--subjectId--roles
   */
  async putUserRoles(params: Authorization_putUserRolesParams, options?: RequestOptions): Promise<Schemas.UserAuthorization> {
    return this.http.request<Schemas.UserAuthorization>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/{subjectId}/roles",
      pathParams: { subjectId: params.subjectId },
      body: params.body,
    });
  }

}
