/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Geolocation (geolocation)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Geolocation_patchGeolocationsSettingsParams {
  /** Geolocation settings */
  body: Schemas.GeolocationSettings;
}

export interface Geolocation_getUserGeolocationParams {
  /** user Id */
  userId: string;
  /** client Id */
  clientId: string;
}

export interface Geolocation_patchUserGeolocationParams {
  /** user Id */
  userId: string;
  /** client Id */
  clientId: string;
  /** Geolocation */
  body: Schemas.Geolocation;
}

/**
 * Geolocation API (4 operations).
 * @see https://developer.genesys.cloud/platform/geolocation-apis
 */
export class GeolocationApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a organization's GeolocationSettings
   *
   * `GET /api/v2/geolocations/settings`
   * OAuth Scopes: geolocation, geolocation:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-geolocations-settings
   */
  async getGeolocationsSettings(options?: RequestOptions): Promise<Schemas.GeolocationSettings> {
    return this.http.request<Schemas.GeolocationSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/geolocations/settings",
    });
  }

  /**
   * Patch a organization's GeolocationSettings
   *
   * `PATCH /api/v2/geolocations/settings`
   * OAuth Scopes: geolocation
   * Permissions (ANY): geolocation:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-geolocations-settings
   */
  async patchGeolocationsSettings(params: Geolocation_patchGeolocationsSettingsParams, options?: RequestOptions): Promise<Schemas.GeolocationSettings> {
    return this.http.request<Schemas.GeolocationSettings>({
      ...options,
      method: "PATCH",
      path: "/api/v2/geolocations/settings",
      body: params.body,
    });
  }

  /**
   * Get a user's Geolocation
   *
   * `GET /api/v2/users/{userId}/geolocations/{clientId}`
   * OAuth Scopes: geolocation, geolocation:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--geolocations--clientId-
   */
  async getUserGeolocation(params: Geolocation_getUserGeolocationParams, options?: RequestOptions): Promise<Schemas.Geolocation> {
    return this.http.request<Schemas.Geolocation>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/geolocations/{clientId}",
      pathParams: { userId: params.userId, clientId: params.clientId },
    });
  }

  /**
   * Patch a user's Geolocation
   *
   * The geolocation object can be patched one of three ways. Option 1: Set the 'primary' property to true. This will set the client as the user's primary geolocation source.  Option 2: Provide the 'latitude' and 'longitude' values.  This will enqueue an asynchronous update of the 'city', 'region', and 'country', generating a notification. A subsequent GET operation will include the new values for 'city', 'region' and 'country'.  Option 3:  Provide the 'city', 'region', 'country' values.  Option 1 can be combined with Option 2 or Option 3.  For example, update the client as primary and provide latitude and longitude values.
   *
   * `PATCH /api/v2/users/{userId}/geolocations/{clientId}`
   * OAuth Scopes: geolocation
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--geolocations--clientId-
   */
  async patchUserGeolocation(params: Geolocation_patchUserGeolocationParams, options?: RequestOptions): Promise<Schemas.Geolocation> {
    return this.http.request<Schemas.Geolocation>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/{userId}/geolocations/{clientId}",
      pathParams: { userId: params.userId, clientId: params.clientId },
      body: params.body,
    });
  }

}
