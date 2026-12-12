/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Background Assistant (background-assistant)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface BackgroundAssistant_postScreenrecordingTokenParams {
  body?: Schemas.BackgroundAssistantUserAuthenticatedInfo;
}

/**
 * Background Assistant API (1 operations).
 * Genesys Cloud Background Assistant
 */
export class BackgroundAssistantApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Sign identifying information for screen recording
   *
   * `POST /api/v2/screenrecording/token`
   * OAuth Scopes: authorization, authorization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-screenrecording-token
   */
  async postScreenrecordingToken(params: BackgroundAssistant_postScreenrecordingTokenParams = {}, options?: RequestOptions): Promise<Schemas.SignedData> {
    return this.http.request<Schemas.SignedData>({
      ...options,
      method: "POST",
      path: "/api/v2/screenrecording/token",
      body: params.body,
    });
  }

}
