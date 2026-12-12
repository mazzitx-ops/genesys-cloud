/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Carrier Services (carrier-services)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface CarrierServices_getCarrierservicesIntegrationsEmergencylocationsMeParams {
  query: {
    /** Phone number in E164 format */
    phoneNumber: string;
  };
}

export interface CarrierServices_postCarrierservicesIntegrationsEmergencylocationsMeParams {
  body?: Schemas.EmergencyLocation;
}

/** Carrier Services API (2 operations). */
export class CarrierServicesApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get location for the logged in user
   *
   * `GET /api/v2/carrierservices/integrations/emergencylocations/me`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-carrierservices-integrations-emergencylocations-me
   */
  async getCarrierservicesIntegrationsEmergencylocationsMe(params: CarrierServices_getCarrierservicesIntegrationsEmergencylocationsMeParams, options?: RequestOptions): Promise<Schemas.EmergencyLocation> {
    return this.http.request<Schemas.EmergencyLocation>({
      ...options,
      method: "GET",
      path: "/api/v2/carrierservices/integrations/emergencylocations/me",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Set current location for the logged in user
   *
   * `POST /api/v2/carrierservices/integrations/emergencylocations/me`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-carrierservices-integrations-emergencylocations-me
   */
  async postCarrierservicesIntegrationsEmergencylocationsMe(params: CarrierServices_postCarrierservicesIntegrationsEmergencylocationsMeParams = {}, options?: RequestOptions): Promise<Schemas.EmergencyLocation> {
    return this.http.request<Schemas.EmergencyLocation>({
      ...options,
      method: "POST",
      path: "/api/v2/carrierservices/integrations/emergencylocations/me",
      body: params.body,
    });
  }

}
