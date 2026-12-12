/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: User Recordings (user-recordings)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface UserRecordings_getUserrecordingsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Which fields, if any, to expand. */
    expand?: "conversation"[];
  };
}

export interface UserRecordings_getUserrecordingParams {
  /** User Recording ID */
  recordingId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: "conversation"[];
  };
}

export interface UserRecordings_putUserrecordingParams {
  /** User Recording ID */
  recordingId: string;
  /** UserRecording */
  body: Schemas.UserRecording;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: "conversation"[];
  };
}

export interface UserRecordings_deleteUserrecordingParams {
  /** User Recording ID */
  recordingId: string;
}

export interface UserRecordings_getUserrecordingTranscodingParams {
  /** User Recording ID */
  recordingId: string;
  query?: {
    /** The desired media format. */
    formatId?: "WAV" | "WEBM" | "WAV_ULAW" | "OGG_VORBIS" | "OGG_OPUS" | "MP3" | "NONE";
  };
}

/**
 * User Recordings API (6 operations).
 * Summary, media
 * @see https://developer.genesys.cloud/analyticsdatamanagement/recording/userrecordings-apis
 */
export class UserRecordingsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a list of user recordings.
   *
   * `GET /api/v2/userrecordings`
   * OAuth Scopes: user-recordings, user-recordings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-userrecordings
   */
  async getUserrecordings(params: UserRecordings_getUserrecordingsParams = {}, options?: RequestOptions): Promise<Schemas.UserRecordingEntityListing> {
    return this.http.request<Schemas.UserRecordingEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/userrecordings",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get user recording summary
   *
   * `GET /api/v2/userrecordings/summary`
   * OAuth Scopes: user-recordings, user-recordings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-userrecordings-summary
   */
  async getUserrecordingsSummary(options?: RequestOptions): Promise<Schemas.FaxSummary> {
    return this.http.request<Schemas.FaxSummary>({
      ...options,
      method: "GET",
      path: "/api/v2/userrecordings/summary",
    });
  }

  /**
   * Get a user recording.
   *
   * `GET /api/v2/userrecordings/{recordingId}`
   * OAuth Scopes: user-recordings, user-recordings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-userrecordings--recordingId-
   */
  async getUserrecording(params: UserRecordings_getUserrecordingParams, options?: RequestOptions): Promise<Schemas.UserRecording> {
    return this.http.request<Schemas.UserRecording>({
      ...options,
      method: "GET",
      path: "/api/v2/userrecordings/{recordingId}",
      pathParams: { recordingId: params.recordingId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a user recording.
   *
   * `PUT /api/v2/userrecordings/{recordingId}`
   * OAuth Scopes: user-recordings
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-userrecordings--recordingId-
   */
  async putUserrecording(params: UserRecordings_putUserrecordingParams, options?: RequestOptions): Promise<Schemas.UserRecording> {
    return this.http.request<Schemas.UserRecording>({
      ...options,
      method: "PUT",
      path: "/api/v2/userrecordings/{recordingId}",
      pathParams: { recordingId: params.recordingId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Delete a user recording.
   *
   * `DELETE /api/v2/userrecordings/{recordingId}`
   * OAuth Scopes: user-recordings
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-userrecordings--recordingId-
   */
  async deleteUserrecording(params: UserRecordings_deleteUserrecordingParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/userrecordings/{recordingId}",
      pathParams: { recordingId: params.recordingId },
    });
  }

  /**
   * Download a user recording.
   *
   * `GET /api/v2/userrecordings/{recordingId}/transcoding`
   * OAuth Scopes: user-recordings, user-recordings:readonly
   * Permissions (ANY): They are enforced by the backend
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-userrecordings--recordingId--transcoding
   */
  async getUserrecordingTranscoding(params: UserRecordings_getUserrecordingTranscodingParams, options?: RequestOptions): Promise<Schemas.DownloadResponse> {
    return this.http.request<Schemas.DownloadResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/userrecordings/{recordingId}/transcoding",
      pathParams: { recordingId: params.recordingId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
