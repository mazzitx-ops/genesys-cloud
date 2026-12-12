/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Data Extensions (data-extensions)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface DataExtensions_getDataextensionsCoretypeParams {
  /** The core type's name */
  coretypeName: "text" | "longtext" | "url" | "identifier" | "enum" | "date" | "datetime" | "integer" | "number" | "checkbox" | "tag";
}

/**
 * Data Extensions API (3 operations).
 * Data extensions
 * @see https://developer.genesys.cloud/devapps/api-explorer
 */
export class DataExtensionsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get the core types from which all schemas are built.
   *
   * `GET /api/v2/dataextensions/coretypes`
   * OAuth Scopes: data-extensions
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataextensions-coretypes
   */
  async getDataextensionsCoretypes(options?: RequestOptions): Promise<Schemas.CoretypeListing> {
    return this.http.request<Schemas.CoretypeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/dataextensions/coretypes",
    });
  }

  /**
   * Get a specific named core type.
   *
   * `GET /api/v2/dataextensions/coretypes/{coretypeName}`
   * OAuth Scopes: data-extensions
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataextensions-coretypes--coretypeName-
   */
  async getDataextensionsCoretype(params: DataExtensions_getDataextensionsCoretypeParams, options?: RequestOptions): Promise<Schemas.Coretype> {
    return this.http.request<Schemas.Coretype>({
      ...options,
      method: "GET",
      path: "/api/v2/dataextensions/coretypes/{coretypeName}",
      pathParams: { coretypeName: params.coretypeName },
    });
  }

  /**
   * Get quantitative limits on schemas
   *
   * `GET /api/v2/dataextensions/limits`
   * OAuth Scopes: data-extensions
   * Permissions (ANY): externalContacts:customFields:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataextensions-limits
   */
  async getDataextensionsLimits(options?: RequestOptions): Promise<Schemas.SchemaQuantityLimits> {
    return this.http.request<Schemas.SchemaQuantityLimits>({
      ...options,
      method: "GET",
      path: "/api/v2/dataextensions/limits",
    });
  }

}
