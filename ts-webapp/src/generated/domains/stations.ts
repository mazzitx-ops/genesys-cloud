/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Stations (stations)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Stations_getStationsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort by */
    sortBy?: string;
    /** Name */
    name?: string;
    /** True for stations that the user can select otherwise false */
    userSelectable?: string;
    /** Filter for the webRtc station of the webRtcUserId */
    webRtcUserId?: string;
    /** Comma separated list of stationIds */
    id?: string;
    /** lineAppearanceId */
    lineAppearanceId?: string;
  };
}

export interface Stations_getStationParams {
  /** Station ID */
  stationId: string;
}

export interface Stations_deleteStationAssociateduserParams {
  /** Station ID */
  stationId: string;
}

/**
 * Stations API (3 operations).
 * Stations
 * @see https://developer.genesys.cloud/telephony/stations-apis
 */
export class StationsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get the list of available stations.
   *
   * `GET /api/v2/stations`
   * OAuth Scopes: stations, stations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-stations
   */
  async getStations(params: Stations_getStationsParams = {}, options?: RequestOptions): Promise<Schemas.StationEntityListing> {
    return this.http.request<Schemas.StationEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/stations",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get station.
   *
   * `GET /api/v2/stations/{stationId}`
   * OAuth Scopes: stations, stations:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-stations--stationId-
   */
  async getStation(params: Stations_getStationParams, options?: RequestOptions): Promise<Schemas.Station> {
    return this.http.request<Schemas.Station>({
      ...options,
      method: "GET",
      path: "/api/v2/stations/{stationId}",
      pathParams: { stationId: params.stationId },
    });
  }

  /**
   * Unassigns the user assigned to this station
   *
   * `DELETE /api/v2/stations/{stationId}/associateduser`
   * OAuth Scopes: stations
   * Permissions (ANY): telephony:station:disassociate
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-stations--stationId--associateduser
   */
  async deleteStationAssociateduser(params: Stations_deleteStationAssociateduserParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/stations/{stationId}/associateduser",
      pathParams: { stationId: params.stationId },
    });
  }

}
