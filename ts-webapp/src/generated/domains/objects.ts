/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Objects (objects)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Objects_getAuthorizationCustomattributesItemtypeParams {
  /** Item Type */
  itemType: "conversation" | "transcript" | "evaluation" | "workitem";
}

export interface Objects_postAuthorizationCustomattributesItemtypeParams {
  /** Item Type */
  itemType: "conversation" | "transcript" | "evaluation" | "workitem";
  /** The custom attribute meta data object */
  body: Schemas.AuthzDefaultSearchRequest;
}

export interface Objects_deleteAuthorizationCustomattributesItemtypeParams {
  /** Item Type */
  itemType: "conversation" | "transcript" | "evaluation" | "workitem";
}

export interface Objects_getAuthorizationDivisionsParams {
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

export interface Objects_postAuthorizationDivisionsParams {
  /** Division */
  body: Schemas.AuthzDivision;
}

export interface Objects_getAuthorizationDivisionsDeletedParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface Objects_getAuthorizationDivisionsQueryParams {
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

export interface Objects_getAuthorizationDivisionParams {
  /** Division ID */
  divisionId: string;
  query?: {
    /** Get count of objects in this division, grouped by type */
    objectCount?: "true" | "false";
  };
}

export interface Objects_putAuthorizationDivisionParams {
  /** Division ID */
  divisionId: string;
  /** Updated division data */
  body: Schemas.AuthzDivision;
}

export interface Objects_deleteAuthorizationDivisionParams {
  /** Division ID */
  divisionId: string;
  query?: {
    /** DEPRECATED -  Force delete this division. Warning: This option may cause any remaining objects in this division to be inaccessible. */
    force?: boolean;
  };
}

export interface Objects_postAuthorizationDivisionObjectParams {
  /** Division ID */
  divisionId: string;
  /** The type of the objects. Must be one of the valid object types */
  objectType: "QUEUE" | "CAMPAIGN" | "CONTACTLIST" | "DNCLIST" | "EMAILCAMPAIGN" | "MESSAGINGCAMPAIGN" | "MANAGEMENTUNIT" | "BUSINESSUNIT" | "FLOW" | "FLOWMILESTONE" | "FLOWOUTCOME" | "USER" | "CALLROUTE" | "EMERGENCYGROUPS" | "ROUTINGSCHEDULES" | "ROUTINGSCHEDULEGROUPS" | "DATATABLES" | "TEAM" | "WORKBIN" | "WORKTYPE" | "EXTENSIONPOOL" | "SKILLGROUP" | "SCRIPT" | "LIBRARY";
  /** Object Id List */
  body: string[];
}

export interface Objects_postAuthorizationDivisionRestoreParams {
  /** Division ID */
  divisionId: string;
  /** Recreated division data */
  body: Schemas.AuthzDivision;
}

/**
 * Objects API (14 operations).
 * Access-controlled objects in the platform
 * @see https://developer.mypurecloud.com/api/rest/v2/authorization/
 */
export class ObjectsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get the default search criteria for an itemType.
   *
   * `GET /api/v2/authorization/customattributes/itemtypes/{itemType}`
   * OAuth Scopes: authorization, authorization:readonly
   * Permissions (ANY): authorization:defaultSearchCriteria:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-customattributes-itemtypes--itemType-
   */
  async getAuthorizationCustomattributesItemtype(params: Objects_getAuthorizationCustomattributesItemtypeParams, options?: RequestOptions): Promise<Schemas.AuthzDefaultSearchResponse> {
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
  async postAuthorizationCustomattributesItemtype(params: Objects_postAuthorizationCustomattributesItemtypeParams, options?: RequestOptions): Promise<Schemas.AuthzDefaultSearchResponse> {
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
  async deleteAuthorizationCustomattributesItemtype(params: Objects_deleteAuthorizationCustomattributesItemtypeParams, options?: RequestOptions): Promise<void> {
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
  async getAuthorizationDivisions(params: Objects_getAuthorizationDivisionsParams = {}, options?: RequestOptions): Promise<Schemas.AuthzDivisionEntityListing> {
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
  async postAuthorizationDivisions(params: Objects_postAuthorizationDivisionsParams, options?: RequestOptions): Promise<Schemas.AuthzDivision> {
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
  async getAuthorizationDivisionsDeleted(params: Objects_getAuthorizationDivisionsDeletedParams = {}, options?: RequestOptions): Promise<Schemas.AuthzDivisionEntityListing> {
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
  async getAuthorizationDivisionsQuery(params: Objects_getAuthorizationDivisionsQueryParams = {}, options?: RequestOptions): Promise<Schemas.AuthzDivisionCursorListing> {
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
  async getAuthorizationDivision(params: Objects_getAuthorizationDivisionParams, options?: RequestOptions): Promise<Schemas.AuthzDivision> {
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
  async putAuthorizationDivision(params: Objects_putAuthorizationDivisionParams, options?: RequestOptions): Promise<Schemas.AuthzDivision> {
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
  async deleteAuthorizationDivision(params: Objects_deleteAuthorizationDivisionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/authorization/divisions/{divisionId}",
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
  async postAuthorizationDivisionObject(params: Objects_postAuthorizationDivisionObjectParams, options?: RequestOptions): Promise<void> {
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
  async postAuthorizationDivisionRestore(params: Objects_postAuthorizationDivisionRestoreParams, options?: RequestOptions): Promise<Schemas.AuthzDivision> {
    return this.http.request<Schemas.AuthzDivision>({
      ...options,
      method: "POST",
      path: "/api/v2/authorization/divisions/{divisionId}/restore",
      pathParams: { divisionId: params.divisionId },
      body: params.body,
    });
  }

}
