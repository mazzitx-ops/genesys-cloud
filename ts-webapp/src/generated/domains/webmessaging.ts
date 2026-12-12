/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: WebMessaging (webmessaging)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Webmessaging_postWebmessagingDeploymentPushdeviceParams {
  /** WebMessaging deployment id */
  deploymentId: string;
  /** Device token id or cookie id */
  tokenId: string;
  /** Request body */
  body: Schemas.PushDeviceInsertRequest;
}

export interface Webmessaging_patchWebmessagingDeploymentPushdeviceParams {
  /** WebMessaging deployment id */
  deploymentId: string;
  /** Device token id or cookie id */
  tokenId: string;
  /** Request body */
  body: Schemas.PushDeviceUpdateRequest;
}

export interface Webmessaging_deleteWebmessagingDeploymentPushdeviceParams {
  /** WebMessaging deployment id */
  deploymentId: string;
  /** Device token id or cookie id */
  tokenId: string;
}

export interface Webmessaging_getWebmessagingMessagesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

/**
 * WebMessaging API (4 operations).
 * Web messaging
 * @see https://developer.genesys.cloud/commdigital/digital/webmessaging/webmessaging-apis
 */
export class WebmessagingApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Add a new device information
   *
   * `POST /api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webmessaging-deployments--deploymentId--pushdevices--tokenId-
   */
  async postWebmessagingDeploymentPushdevice(params: Webmessaging_postWebmessagingDeploymentPushdeviceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}",
      pathParams: { deploymentId: params.deploymentId, tokenId: params.tokenId },
      body: params.body,
    });
  }

  /**
   * Edit device information
   *
   * `PATCH /api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}`
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-webmessaging-deployments--deploymentId--pushdevices--tokenId-
   */
  async patchWebmessagingDeploymentPushdevice(params: Webmessaging_patchWebmessagingDeploymentPushdeviceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}",
      pathParams: { deploymentId: params.deploymentId, tokenId: params.tokenId },
      body: params.body,
    });
  }

  /**
   * Delete device information
   *
   * `DELETE /api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}`
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webmessaging-deployments--deploymentId--pushdevices--tokenId-
   */
  async deleteWebmessagingDeploymentPushdevice(params: Webmessaging_deleteWebmessagingDeploymentPushdeviceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/webmessaging/deployments/{deploymentId}/pushdevices/{tokenId}",
      pathParams: { deploymentId: params.deploymentId, tokenId: params.tokenId },
    });
  }

  /**
   * Get the messages for a web messaging session.
   *
   * `GET /api/v2/webmessaging/messages`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webmessaging-messages
   */
  async getWebmessagingMessages(params: Webmessaging_getWebmessagingMessagesParams = {}, options?: RequestOptions): Promise<Schemas.WebMessagingMessageEntityList> {
    return this.http.request<Schemas.WebMessagingMessageEntityList>({
      ...options,
      method: "GET",
      path: "/api/v2/webmessaging/messages",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
