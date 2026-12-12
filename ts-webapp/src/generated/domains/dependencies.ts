/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Dependencies (dependencies)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Dependencies_getDependenciesTypeEntityTypeIdEntityIdConnectionsRequiredbyParams {
  /** Entity type */
  entityType: "Integration" | "DataAction" | "Credential";
  /** Entity ID */
  entityId: string;
  query?: {
    /** Page size (max 100) */
    pageSize?: string;
    /** Cursor for previous page */
    beforeSourceType?: string;
    /** Cursor for previous page */
    beforeSourceId?: string;
    /** Cursor for next page */
    afterSourceType?: string;
    /** Cursor for next page */
    afterSourceId?: string;
  };
}

export interface Dependencies_getDependenciesTypeEntityTypeIdEntityIdConnectionsRequiredbycountsParams {
  /** Entity type */
  entityType: "Integration" | "DataAction" | "Credential";
  /** Entity ID */
  entityId: string;
}

export interface Dependencies_getDependenciesTypeEntityTypeIdEntityIdConnectionsRequiresParams {
  /** Entity type */
  entityType: "Integration" | "DataAction" | "Credential";
  /** Entity ID */
  entityId: string;
  query?: {
    /** Page size (max 100) */
    pageSize?: string;
    /** Cursor for previous page */
    beforeSourceType?: string;
    /** Cursor for previous page */
    beforeSourceId?: string;
    /** Cursor for next page */
    afterSourceType?: string;
    /** Cursor for next page */
    afterSourceId?: string;
  };
}

/**
 * Dependencies API (3 operations).
 * Dependency tracking for entities
 * @see https://developer.genesys.cloud/devapps/api-explorer
 */
export class DependenciesApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get entities that require the given entity
   *
   * `GET /api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requiredby`
   * OAuth Scopes: dependencies:readonly
   * Permissions (ANY): dependencies:dependency:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dependencies-type--entityType--id--entityId--connections-requiredby
   */
  async getDependenciesTypeEntityTypeIdEntityIdConnectionsRequiredby(params: Dependencies_getDependenciesTypeEntityTypeIdEntityIdConnectionsRequiredbyParams, options?: RequestOptions): Promise<Schemas.DependencyEntityListing> {
    return this.http.request<Schemas.DependencyEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requiredby",
      pathParams: { entityType: params.entityType, entityId: params.entityId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * An estimated count of entities that depend on this entity, including indirect dependencies.
   *
   * `GET /api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requiredbycounts`
   * OAuth Scopes: dependencies:readonly
   * Permissions (ANY): dependencies:dependency:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dependencies-type--entityType--id--entityId--connections-requiredbycounts
   */
  async getDependenciesTypeEntityTypeIdEntityIdConnectionsRequiredbycounts(params: Dependencies_getDependenciesTypeEntityTypeIdEntityIdConnectionsRequiredbycountsParams, options?: RequestOptions): Promise<Schemas.DependencyCount> {
    return this.http.request<Schemas.DependencyCount>({
      ...options,
      method: "GET",
      path: "/api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requiredbycounts",
      pathParams: { entityType: params.entityType, entityId: params.entityId },
    });
  }

  /**
   * Get entities that the given entity requires
   *
   * `GET /api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requires`
   * OAuth Scopes: dependencies:readonly
   * Permissions (ANY): dependencies:dependency:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dependencies-type--entityType--id--entityId--connections-requires
   */
  async getDependenciesTypeEntityTypeIdEntityIdConnectionsRequires(params: Dependencies_getDependenciesTypeEntityTypeIdEntityIdConnectionsRequiresParams, options?: RequestOptions): Promise<Schemas.DependencyEntityListing> {
    return this.http.request<Schemas.DependencyEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requires",
      pathParams: { entityType: params.entityType, entityId: params.entityId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
