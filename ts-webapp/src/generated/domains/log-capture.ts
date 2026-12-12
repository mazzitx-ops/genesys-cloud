/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Log Capture (log-capture)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface LogCapture_postDiagnosticsLogcaptureBrowserEntriesDownloadJobsParams {
  body?: Schemas.LogCaptureQueryRequest;
}

export interface LogCapture_getDiagnosticsLogcaptureBrowserEntriesDownloadJobParams {
  /** Job ID */
  jobId: string;
}

export interface LogCapture_postDiagnosticsLogcaptureBrowserEntriesQueryParams {
  body?: Schemas.LogCaptureQueryRequest;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
  };
}

export interface LogCapture_getDiagnosticsLogcaptureBrowserUsersParams {
  query?: {
    /** Include expired users with log captures still available for search or download */
    includeExpired?: boolean;
  };
}

export interface LogCapture_getDiagnosticsLogcaptureBrowserUserParams {
  /** The id of the user to get browser log capture configuration */
  userId: string;
}

export interface LogCapture_postDiagnosticsLogcaptureBrowserUserParams {
  /** The id of the user to enable browser log capture */
  userId: string;
  body?: Schemas.LogCaptureUserConfiguration;
}

export interface LogCapture_deleteDiagnosticsLogcaptureBrowserUserParams {
  /** The id of the user to disable browser log capture */
  userId: string;
}

/**
 * Log Capture API (7 operations).
 * Browser Log Capture
 */
export class LogCaptureApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Creates an async download execution
   *
   * `POST /api/v2/diagnostics/logcapture/browser/entries/download/jobs`
   * OAuth Scopes: logcapture, logcapture:readonly
   * Permissions (ANY): troubleshooting:logCapture:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-diagnostics-logcapture-browser-entries-download-jobs
   */
  async postDiagnosticsLogcaptureBrowserEntriesDownloadJobs(params: LogCapture_postDiagnosticsLogcaptureBrowserEntriesDownloadJobsParams = {}, options?: RequestOptions): Promise<Schemas.LogCaptureDownloadExecutionResponse> {
    return this.http.request<Schemas.LogCaptureDownloadExecutionResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/diagnostics/logcapture/browser/entries/download/jobs",
      body: params.body,
    });
  }

  /**
   * Gets status of async download execution
   *
   * `GET /api/v2/diagnostics/logcapture/browser/entries/download/jobs/{jobId}`
   * OAuth Scopes: logcapture, logcapture:readonly
   * Permissions (ALL): troubleshooting:logCapture:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-diagnostics-logcapture-browser-entries-download-jobs--jobId-
   */
  async getDiagnosticsLogcaptureBrowserEntriesDownloadJob(params: LogCapture_getDiagnosticsLogcaptureBrowserEntriesDownloadJobParams, options?: RequestOptions): Promise<Schemas.LogCaptureDownloadExecutionResponse> {
    return this.http.request<Schemas.LogCaptureDownloadExecutionResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/diagnostics/logcapture/browser/entries/download/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Query collected log entries. It returns a limited amount of records, to get all records use download endpoint.
   *
   * `POST /api/v2/diagnostics/logcapture/browser/entries/query`
   * OAuth Scopes: logcapture, logcapture:readonly
   * Permissions (ANY): troubleshooting:logCapture:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-diagnostics-logcapture-browser-entries-query
   */
  async postDiagnosticsLogcaptureBrowserEntriesQuery(params: LogCapture_postDiagnosticsLogcaptureBrowserEntriesQueryParams = {}, options?: RequestOptions): Promise<Schemas.LogCaptureQueryResponse> {
    return this.http.request<Schemas.LogCaptureQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/diagnostics/logcapture/browser/entries/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get all log capture enabled users for an org
   *
   * `GET /api/v2/diagnostics/logcapture/browser/users`
   * OAuth Scopes: logcapture, logcapture:readonly
   * Permissions (ANY): troubleshooting:logCapture:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-diagnostics-logcapture-browser-users
   */
  async getDiagnosticsLogcaptureBrowserUsers(params: LogCapture_getDiagnosticsLogcaptureBrowserUsersParams = {}, options?: RequestOptions): Promise<Schemas.LogCaptureUserConfigurationListing> {
    return this.http.request<Schemas.LogCaptureUserConfigurationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/diagnostics/logcapture/browser/users",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get log capture configuration for the user
   *
   * `GET /api/v2/diagnostics/logcapture/browser/users/{userId}`
   * OAuth Scopes: logcapture, logcapture:readonly
   * Permissions (ANY): troubleshooting:logCapture:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-diagnostics-logcapture-browser-users--userId-
   */
  async getDiagnosticsLogcaptureBrowserUser(params: LogCapture_getDiagnosticsLogcaptureBrowserUserParams, options?: RequestOptions): Promise<Schemas.LogCaptureUserConfigurationResponse> {
    return this.http.request<Schemas.LogCaptureUserConfigurationResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/diagnostics/logcapture/browser/users/{userId}",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Enable log capture for a user or update expiration
   *
   * `POST /api/v2/diagnostics/logcapture/browser/users/{userId}`
   * OAuth Scopes: logcapture
   * Permissions (ANY): troubleshooting:logCapture:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-diagnostics-logcapture-browser-users--userId-
   */
  async postDiagnosticsLogcaptureBrowserUser(params: LogCapture_postDiagnosticsLogcaptureBrowserUserParams, options?: RequestOptions): Promise<Schemas.LogCaptureUserConfiguration> {
    return this.http.request<Schemas.LogCaptureUserConfiguration>({
      ...options,
      method: "POST",
      path: "/api/v2/diagnostics/logcapture/browser/users/{userId}",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Disable browser log capture for the user
   *
   * `DELETE /api/v2/diagnostics/logcapture/browser/users/{userId}`
   * OAuth Scopes: logcapture
   * Permissions (ANY): troubleshooting:logCapture:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-diagnostics-logcapture-browser-users--userId-
   */
  async deleteDiagnosticsLogcaptureBrowserUser(params: LogCapture_deleteDiagnosticsLogcaptureBrowserUserParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/diagnostics/logcapture/browser/users/{userId}",
      pathParams: { userId: params.userId },
    });
  }

}
