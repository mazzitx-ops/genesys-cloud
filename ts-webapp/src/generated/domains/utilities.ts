/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Utilities (utilities)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Utilities_postCertificateDetailsParams {
  /** Certificate */
  body: Schemas.Certificate;
}

export interface Utilities_getTimezonesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

/**
 * Utilities API (4 operations).
 * @see https://developer.genesys.cloud/organization/utilities-apis
 */
export class UtilitiesApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Returns the information about an X509 PEM encoded certificate or certificate chain.
   *
   * `POST /api/v2/certificate/details`
   * OAuth Scopes: user-basic-info
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-certificate-details
   */
  async postCertificateDetails(params: Utilities_postCertificateDetailsParams, options?: RequestOptions): Promise<Schemas.ParsedCertificate> {
    return this.http.request<Schemas.ParsedCertificate>({
      ...options,
      method: "POST",
      path: "/api/v2/certificate/details",
      body: params.body,
    });
  }

  /**
   * Get the current system date/time
   *
   * `GET /api/v2/date`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-date
   */
  async getDate(options?: RequestOptions): Promise<Schemas.ServerDate> {
    return this.http.request<Schemas.ServerDate>({
      ...options,
      method: "GET",
      path: "/api/v2/date",
    });
  }

  /**
   * Get public ip address ranges for Genesys Cloud
   *
   * `GET /api/v2/ipranges`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-ipranges
   */
  async getIpranges(options?: RequestOptions): Promise<Schemas.IpAddressRangeListing> {
    return this.http.request<Schemas.IpAddressRangeListing>({
      ...options,
      method: "GET",
      path: "/api/v2/ipranges",
    });
  }

  /**
   * Get time zones list
   *
   * `GET /api/v2/timezones`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-timezones
   */
  async getTimezones(params: Utilities_getTimezonesParams = {}, options?: RequestOptions): Promise<Schemas.TimeZoneEntityListing> {
    return this.http.request<Schemas.TimeZoneEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/timezones",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
