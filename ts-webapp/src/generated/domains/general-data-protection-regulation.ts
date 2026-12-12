/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: General Data Protection Regulation (general-data-protection-regulation)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface GeneralDataProtectionRegulation_getGdprRequestsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface GeneralDataProtectionRegulation_postGdprRequestsParams {
  /** GDPR request */
  body: Schemas.GDPRRequest;
  query?: {
    /** Confirm delete */
    deleteConfirmed?: boolean;
  };
}

export interface GeneralDataProtectionRegulation_getGdprRequestParams {
  /** Request id */
  requestId: string;
}

export interface GeneralDataProtectionRegulation_getGdprSubjectsParams {
  query: {
    /** Search Type */
    searchType: "NAME" | "ADDRESS" | "PHONE" | "EMAIL" | "TWITTER" | "INSTAGRAM" | "FACEBOOK" | "APPLE_MESSAGES" | "WHATSAPP" | "EXTERNAL_ID";
    /** Search Value */
    searchValue: string;
  };
}

/**
 * General Data Protection Regulation API (4 operations).
 * Working with General Data Protection Regulation (GDPR) requests
 * @see https://developer.genesys.cloud/gdprprivacy/
 */
export class GeneralDataProtectionRegulationApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get all GDPR requests
   *
   * `GET /api/v2/gdpr/requests`
   * OAuth Scopes: gdpr, gdpr:readonly
   * Permissions (ANY): gdpr:request:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gdpr-requests
   */
  async getGdprRequests(params: GeneralDataProtectionRegulation_getGdprRequestsParams = {}, options?: RequestOptions): Promise<Schemas.GDPRRequestEntityListing> {
    return this.http.request<Schemas.GDPRRequestEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/gdpr/requests",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Submit a new GDPR request
   *
   * `POST /api/v2/gdpr/requests`
   * OAuth Scopes: gdpr
   * Permissions (ANY): gdpr:request:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gdpr-requests
   */
  async postGdprRequests(params: GeneralDataProtectionRegulation_postGdprRequestsParams, options?: RequestOptions): Promise<Schemas.GDPRRequest> {
    return this.http.request<Schemas.GDPRRequest>({
      ...options,
      method: "POST",
      path: "/api/v2/gdpr/requests",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get an existing GDPR request
   *
   * `GET /api/v2/gdpr/requests/{requestId}`
   * OAuth Scopes: gdpr, gdpr:readonly
   * Permissions (ANY): gdpr:request:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gdpr-requests--requestId-
   */
  async getGdprRequest(params: GeneralDataProtectionRegulation_getGdprRequestParams, options?: RequestOptions): Promise<Schemas.GDPRRequest> {
    return this.http.request<Schemas.GDPRRequest>({
      ...options,
      method: "GET",
      path: "/api/v2/gdpr/requests/{requestId}",
      pathParams: { requestId: params.requestId },
    });
  }

  /**
   * Get GDPR subjects
   *
   * `GET /api/v2/gdpr/subjects`
   * OAuth Scopes: gdpr, gdpr:readonly
   * Permissions (ANY): gdpr:subject:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gdpr-subjects
   */
  async getGdprSubjects(params: GeneralDataProtectionRegulation_getGdprSubjectsParams, options?: RequestOptions): Promise<Schemas.GDPRSubjectEntityListing> {
    return this.http.request<Schemas.GDPRSubjectEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/gdpr/subjects",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
