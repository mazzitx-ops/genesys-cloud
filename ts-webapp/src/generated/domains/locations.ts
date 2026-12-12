/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Locations (locations)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Locations_getLocationsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** id */
    id?: string[];
    /** Sort order */
    sortOrder?: "asc" | "desc";
  };
}

export interface Locations_postLocationsParams {
  /** Location */
  body: Schemas.LocationCreateDefinition;
}

export interface Locations_getLocationsSearchParams {
  query: {
    /** q64 */
    q64: string;
    /** Provides more details about a specified resource */
    expand?: ("images" | "addressVerificationDetails")[];
  };
}

export interface Locations_postLocationsSearchParams {
  /** Search request options */
  body: Schemas.LocationSearchRequest;
}

export interface Locations_getLocationParams {
  /** Location ID */
  locationId: string;
  query?: {
    /** Which fields, if any, to expand */
    expand?: ("images" | "addressVerificationDetails")[];
  };
}

export interface Locations_patchLocationParams {
  /** Location ID */
  locationId: string;
  /** Location */
  body: Schemas.LocationUpdateDefinition;
}

export interface Locations_deleteLocationParams {
  /** Location ID */
  locationId: string;
}

export interface Locations_getLocationSublocationsParams {
  /** Location ID */
  locationId: string;
}

/**
 * Locations API (8 operations).
 * Physical locations
 * @see https://developer.genesys.cloud/telephony/locations-apis
 */
export class LocationsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a list of all locations.
   *
   * `GET /api/v2/locations`
   * OAuth Scopes: locations, locations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations
   */
  async getLocations(params: Locations_getLocationsParams = {}, options?: RequestOptions): Promise<Schemas.LocationEntityListing> {
    return this.http.request<Schemas.LocationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/locations",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { id: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a location
   *
   * `POST /api/v2/locations`
   * OAuth Scopes: locations
   * Permissions (ALL): directory:location:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-locations
   */
  async postLocations(params: Locations_postLocationsParams, options?: RequestOptions): Promise<Schemas.LocationDefinition> {
    return this.http.request<Schemas.LocationDefinition>({
      ...options,
      method: "POST",
      path: "/api/v2/locations",
      body: params.body,
    });
  }

  /**
   * Search locations using the q64 value returned from a previous search
   *
   * `GET /api/v2/locations/search`
   * OAuth Scopes: locations, locations:readonly, search:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations-search
   */
  async getLocationsSearch(params: Locations_getLocationsSearchParams, options?: RequestOptions): Promise<Schemas.LocationsSearchResponse> {
    return this.http.request<Schemas.LocationsSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/locations/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Search locations
   *
   * `POST /api/v2/locations/search`
   * OAuth Scopes: locations, locations:readonly, search:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-locations-search
   */
  async postLocationsSearch(params: Locations_postLocationsSearchParams, options?: RequestOptions): Promise<Schemas.LocationsSearchResponse> {
    return this.http.request<Schemas.LocationsSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/locations/search",
      body: params.body,
    });
  }

  /**
   * Get Location by ID.
   *
   * `GET /api/v2/locations/{locationId}`
   * OAuth Scopes: locations, locations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations--locationId-
   */
  async getLocation(params: Locations_getLocationParams, options?: RequestOptions): Promise<Schemas.LocationDefinition> {
    return this.http.request<Schemas.LocationDefinition>({
      ...options,
      method: "GET",
      path: "/api/v2/locations/{locationId}",
      pathParams: { locationId: params.locationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a location
   *
   * `PATCH /api/v2/locations/{locationId}`
   * OAuth Scopes: locations
   * Permissions (ALL): directory:location:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-locations--locationId-
   */
  async patchLocation(params: Locations_patchLocationParams, options?: RequestOptions): Promise<Schemas.LocationDefinition> {
    return this.http.request<Schemas.LocationDefinition>({
      ...options,
      method: "PATCH",
      path: "/api/v2/locations/{locationId}",
      pathParams: { locationId: params.locationId },
      body: params.body,
    });
  }

  /**
   * Delete a location
   *
   * `DELETE /api/v2/locations/{locationId}`
   * OAuth Scopes: locations
   * Permissions (ALL): directory:location:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-locations--locationId-
   */
  async deleteLocation(params: Locations_deleteLocationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/locations/{locationId}",
      pathParams: { locationId: params.locationId },
    });
  }

  /**
   * Get sublocations for location ID.
   *
   * `GET /api/v2/locations/{locationId}/sublocations`
   * OAuth Scopes: locations, locations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations--locationId--sublocations
   */
  async getLocationSublocations(params: Locations_getLocationSublocationsParams, options?: RequestOptions): Promise<Schemas.LocationEntityListing> {
    return this.http.request<Schemas.LocationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/locations/{locationId}/sublocations",
      pathParams: { locationId: params.locationId },
    });
  }

}
