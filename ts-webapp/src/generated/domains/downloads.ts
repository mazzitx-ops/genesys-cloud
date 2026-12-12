/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Downloads (downloads)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Downloads_getDownloadParams {
  /** Download ID */
  downloadId: string;
  query?: {
    contentDisposition?: string;
    issueRedirect?: boolean;
    redirectToAuth?: boolean;
  };
}

/**
 * Downloads API (1 operations).
 * Download file
 * @see https://developer.genesys.cloud/devapps/api-explorer
 */
export class DownloadsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Issues a redirect to a signed secure download URL for specified download
   *
   * this method will issue a redirect to the url to the content
   *
   * `GET /api/v2/downloads/{downloadId}`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-downloads--downloadId-
   */
  async getDownload(params: Downloads_getDownloadParams, options?: RequestOptions): Promise<Schemas.UrlResponse> {
    return this.http.request<Schemas.UrlResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/downloads/{downloadId}",
      pathParams: { downloadId: params.downloadId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
