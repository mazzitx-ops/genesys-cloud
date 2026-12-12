/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Employee Engagement (employee-engagement)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface EmployeeEngagement_getEmployeeengagementCelebrationsParams {
  query?: {
    pageNumber?: number;
    pageSize?: number;
  };
}

export interface EmployeeEngagement_patchEmployeeengagementCelebrationParams {
  /** The ID of the celebration */
  celebrationId: string;
  /** Patch Celebration state */
  body: Schemas.CelebrationStateParam;
}

export interface EmployeeEngagement_deleteEmployeeengagementCelebrationParams {
  /** The ID of the celebration */
  celebrationId: string;
}

export interface EmployeeEngagement_getEmployeeengagementRecognitionsParams {
  query?: {
    /** The direction of the recognitions. */
    direction?: "sent" | "received";
    /** The ID of the recipient (when direction is sent). */
    recipient?: string;
    /** The start date of the search range. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    dateStart?: string;
    /** The end date of the search range. Date time is represented as an ISO-8601 string. For example: yyyy-MM-ddTHH:mm:ss[.mmm]Z */
    dateEnd?: string;
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface EmployeeEngagement_postEmployeeengagementRecognitionsParams {
  /** Create Recognition */
  body: Schemas.CreateRecognition;
}

export interface EmployeeEngagement_getEmployeeengagementRecognitionParams {
  /** The Recognition ID */
  recognitionId: string;
}

/**
 * Employee Engagement API (6 operations).
 * Employee Engagement
 * @see https://developer.genesys.cloud/useragentman/employeeengagement/
 */
export class EmployeeEngagementApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get all celebrations
   *
   * `GET /api/v2/employeeengagement/celebrations`
   * OAuth Scopes: employee-engagement, employee-engagement:readonly
   * Permissions (ANY): engagement:celebration:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeengagement-celebrations
   */
  async getEmployeeengagementCelebrations(params: EmployeeEngagement_getEmployeeengagementCelebrationsParams = {}, options?: RequestOptions): Promise<Schemas.GetCelebrationListing> {
    return this.http.request<Schemas.GetCelebrationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/employeeengagement/celebrations",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Set a state for a celebration
   *
   * `PATCH /api/v2/employeeengagement/celebrations/{celebrationId}`
   * OAuth Scopes: employee-engagement
   * Permissions (ANY): engagement:celebration:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-employeeengagement-celebrations--celebrationId-
   */
  async patchEmployeeengagementCelebration(params: EmployeeEngagement_patchEmployeeengagementCelebrationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/employeeengagement/celebrations/{celebrationId}",
      pathParams: { celebrationId: params.celebrationId },
      body: params.body,
    });
  }

  /**
   * Deletes a celebration
   *
   * `DELETE /api/v2/employeeengagement/celebrations/{celebrationId}`
   * OAuth Scopes: employee-engagement
   * Permissions (ANY): engagement:celebration:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-employeeengagement-celebrations--celebrationId-
   */
  async deleteEmployeeengagementCelebration(params: EmployeeEngagement_deleteEmployeeengagementCelebrationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/employeeengagement/celebrations/{celebrationId}",
      pathParams: { celebrationId: params.celebrationId },
    });
  }

  /**
   * Gets sent recognitions
   *
   * `GET /api/v2/employeeengagement/recognitions`
   * OAuth Scopes: employee-engagement, employee-engagement:readonly
   * Permissions (ANY): engagement:recognition:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeengagement-recognitions
   */
  async getEmployeeengagementRecognitions(params: EmployeeEngagement_getEmployeeengagementRecognitionsParams = {}, options?: RequestOptions): Promise<Schemas.Recognitions> {
    return this.http.request<Schemas.Recognitions>({
      ...options,
      method: "GET",
      path: "/api/v2/employeeengagement/recognitions",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Creates a recognition
   *
   * `POST /api/v2/employeeengagement/recognitions`
   * OAuth Scopes: employee-engagement
   * Permissions (ANY): engagement:recognition:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-employeeengagement-recognitions
   */
  async postEmployeeengagementRecognitions(params: EmployeeEngagement_postEmployeeengagementRecognitionsParams, options?: RequestOptions): Promise<Schemas.RecognitionBase> {
    return this.http.request<Schemas.RecognitionBase>({
      ...options,
      method: "POST",
      path: "/api/v2/employeeengagement/recognitions",
      body: params.body,
    });
  }

  /**
   * Gets a single recognition
   *
   * `GET /api/v2/employeeengagement/recognitions/{recognitionId}`
   * OAuth Scopes: employee-engagement, employee-engagement:readonly
   * Permissions (ANY): engagement:recognition:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-employeeengagement-recognitions--recognitionId-
   */
  async getEmployeeengagementRecognition(params: EmployeeEngagement_getEmployeeengagementRecognitionParams, options?: RequestOptions): Promise<Schemas.Recognition> {
    return this.http.request<Schemas.Recognition>({
      ...options,
      method: "GET",
      path: "/api/v2/employeeengagement/recognitions/{recognitionId}",
      pathParams: { recognitionId: params.recognitionId },
    });
  }

}
