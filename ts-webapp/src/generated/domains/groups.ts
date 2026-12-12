/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Groups (groups)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Groups_getFieldconfigParams {
  query: {
    /** Field type */
    type: "person" | "group" | "org";
  };
}

export interface Groups_getGroupsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** id */
    id?: string[];
    /** A list of jabberIds to fetch by bulk (cannot be used with the "id" parameter) */
    jabberId?: string[];
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

export interface Groups_postGroupsParams {
  /** Group */
  body: Schemas.GroupCreate;
}

export interface Groups_getGroupsSearchParams {
  query: {
    /** q64 */
    q64: string;
    /** expand */
    expand?: string[];
  };
}

export interface Groups_postGroupsSearchParams {
  /** Search request options */
  body: Schemas.GroupSearchRequest;
}

export interface Groups_getGroupParams {
  /** Group ID */
  groupId: string;
}

export interface Groups_putGroupParams {
  /** Group ID */
  groupId: string;
  /** Group */
  body?: Schemas.GroupUpdate;
}

export interface Groups_deleteGroupParams {
  /** Group ID */
  groupId: string;
}

export interface Groups_getGroupIndividualsParams {
  /** Group ID */
  groupId: string;
}

export interface Groups_getGroupMembersParams {
  /** Group ID */
  groupId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
    /** Which fields, if any, to expand */
    expand?: ("routingStatus" | "presence" | "integrationPresence" | "conversationSummary" | "outOfOffice" | "geolocation" | "station" | "authorization" | "lasttokenissued" | "authorization.unusedRoles" | "team" | "workPlanBidRanks" | "externalContactsSettings" | "groups" | "customAttributes" | "profileSkills" | "certifications" | "locations" | "skills" | "languages" | "languagePreference" | "employerInfo" | "biography" | "dateLastLogin" | "dateWelcomeSent")[];
  };
}

export interface Groups_postGroupMembersParams {
  /** Group ID */
  groupId: string;
  /** Add members */
  body: Schemas.GroupMembersUpdate;
}

export interface Groups_deleteGroupMembersParams {
  /** Group ID */
  groupId: string;
  query: {
    /** Comma separated list of userIds to remove. A maximum of 50 members are allowed per request. */
    ids: string;
  };
}

export interface Groups_getGroupProfileParams {
  /** groupId */
  groupId: string;
  query?: {
    /** Comma separated fields to return.  Allowable values can be found by querying /api/v2/fieldconfig?type=group and using the key for the elements returned by the fieldList */
    fields?: string;
  };
}

export interface Groups_getProfilesGroupsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** id */
    id?: string[];
    /** A list of jabberIds to fetch by bulk (cannot be used with the "id" parameter) */
    jabberId?: string[];
    /** Ascending or descending sort order */
    sortOrder?: "ascending" | "descending";
  };
}

/**
 * Groups API (14 operations).
 * Groups, members
 * @see https://developer.genesys.cloud/useragentman/groups/
 */
export class GroupsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Fetch field config for an entity type
   *
   * `GET /api/v2/fieldconfig`
   * OAuth Scopes: users, users:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fieldconfig
   */
  async getFieldconfig(params: Groups_getFieldconfigParams, options?: RequestOptions): Promise<Schemas.FieldConfig> {
    return this.http.request<Schemas.FieldConfig>({
      ...options,
      method: "GET",
      path: "/api/v2/fieldconfig",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a group list
   *
   * `GET /api/v2/groups`
   * OAuth Scopes: groups, groups:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups
   */
  async getGroups(params: Groups_getGroupsParams = {}, options?: RequestOptions): Promise<Schemas.GroupEntityListing> {
    return this.http.request<Schemas.GroupEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/groups",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", jabberId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a group
   *
   * `POST /api/v2/groups`
   * OAuth Scopes: groups
   * Permissions (ANY): directory:group:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-groups
   */
  async postGroups(params: Groups_postGroupsParams, options?: RequestOptions): Promise<Schemas.Group> {
    return this.http.request<Schemas.Group>({
      ...options,
      method: "POST",
      path: "/api/v2/groups",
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
  async getGroupsSearch(params: Groups_getGroupsSearchParams, options?: RequestOptions): Promise<Schemas.GroupsSearchResponse> {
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
  async postGroupsSearch(params: Groups_postGroupsSearchParams, options?: RequestOptions): Promise<Schemas.GroupsSearchResponse> {
    return this.http.request<Schemas.GroupsSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/groups/search",
      body: params.body,
    });
  }

  /**
   * Get group
   *
   * `GET /api/v2/groups/{groupId}`
   * OAuth Scopes: groups, groups:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId-
   */
  async getGroup(params: Groups_getGroupParams, options?: RequestOptions): Promise<Schemas.Group> {
    return this.http.request<Schemas.Group>({
      ...options,
      method: "GET",
      path: "/api/v2/groups/{groupId}",
      pathParams: { groupId: params.groupId },
    });
  }

  /**
   * Update group
   *
   * `PUT /api/v2/groups/{groupId}`
   * OAuth Scopes: groups
   * Permissions (ANY): directory:group:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-groups--groupId-
   */
  async putGroup(params: Groups_putGroupParams, options?: RequestOptions): Promise<Schemas.Group> {
    return this.http.request<Schemas.Group>({
      ...options,
      method: "PUT",
      path: "/api/v2/groups/{groupId}",
      pathParams: { groupId: params.groupId },
      body: params.body,
    });
  }

  /**
   * Delete group
   *
   * `DELETE /api/v2/groups/{groupId}`
   * OAuth Scopes: groups
   * Permissions (ANY): directory:group:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-groups--groupId-
   */
  async deleteGroup(params: Groups_deleteGroupParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/groups/{groupId}",
      pathParams: { groupId: params.groupId },
    });
  }

  /**
   * Get all individuals associated with the group
   *
   * `GET /api/v2/groups/{groupId}/individuals`
   * OAuth Scopes: groups, groups:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--individuals
   */
  async getGroupIndividuals(params: Groups_getGroupIndividualsParams, options?: RequestOptions): Promise<Schemas.UserEntityListing> {
    return this.http.request<Schemas.UserEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/groups/{groupId}/individuals",
      pathParams: { groupId: params.groupId },
    });
  }

  /**
   * Get group members, includes individuals, owners, and dynamically included people
   *
   * `GET /api/v2/groups/{groupId}/members`
   * OAuth Scopes: groups, groups:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--members
   */
  async getGroupMembers(params: Groups_getGroupMembersParams, options?: RequestOptions): Promise<Schemas.UserEntityListing> {
    return this.http.request<Schemas.UserEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/groups/{groupId}/members",
      pathParams: { groupId: params.groupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Add members
   *
   * `POST /api/v2/groups/{groupId}/members`
   * OAuth Scopes: groups
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-groups--groupId--members
   */
  async postGroupMembers(params: Groups_postGroupMembersParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "POST",
      path: "/api/v2/groups/{groupId}/members",
      pathParams: { groupId: params.groupId },
      body: params.body,
    });
  }

  /**
   * Remove members
   *
   * `DELETE /api/v2/groups/{groupId}/members`
   * OAuth Scopes: groups
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-groups--groupId--members
   */
  async deleteGroupMembers(params: Groups_deleteGroupMembersParams, options?: RequestOptions): Promise<Schemas.Empty> {
    return this.http.request<Schemas.Empty>({
      ...options,
      method: "DELETE",
      path: "/api/v2/groups/{groupId}/members",
      pathParams: { groupId: params.groupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get group profile
   *
   * This api is deprecated. Use /api/v2/groups instead
   *
   * `GET /api/v2/groups/{groupId}/profile`
   * OAuth Scopes: groups, groups:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--profile
   */
  async getGroupProfile(params: Groups_getGroupProfileParams, options?: RequestOptions): Promise<Schemas.GroupProfile> {
    return this.http.request<Schemas.GroupProfile>({
      ...options,
      method: "GET",
      path: "/api/v2/groups/{groupId}/profile",
      pathParams: { groupId: params.groupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get group profile listing
   *
   * This api is deprecated. Use /api/v2/groups instead.
   *
   * `GET /api/v2/profiles/groups`
   * OAuth Scopes: groups, groups:readonly
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-profiles-groups
   */
  async getProfilesGroups(params: Groups_getProfilesGroupsParams = {}, options?: RequestOptions): Promise<Schemas.GroupProfileEntityListing> {
    return this.http.request<Schemas.GroupProfileEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/profiles/groups",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi", jabberId: "multi" } as Record<string, CollectionFormat>,
    });
  }

}
