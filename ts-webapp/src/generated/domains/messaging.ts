/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Messaging (messaging)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Messaging_getMessagingSettingsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Messaging_postMessagingSettingsParams {
  /** MessagingSetting */
  body: Schemas.MessagingSettingRequest;
}

export interface Messaging_putMessagingSettingsDefaultParams {
  /** Messaging Setting ID */
  body: Schemas.MessagingSettingDefaultRequest;
}

export interface Messaging_getMessagingSettingParams {
  /** Message Settings ID */
  messageSettingId: string;
}

export interface Messaging_patchMessagingSettingParams {
  /** Message Settings ID */
  messageSettingId: string;
  /** MessagingSetting */
  body: Schemas.MessagingSettingRequest;
}

export interface Messaging_deleteMessagingSettingParams {
  /** Message Settings ID */
  messageSettingId: string;
}

export interface Messaging_getMessagingSupportedcontentParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Messaging_postMessagingSupportedcontentParams {
  /** SupportedContent */
  body: Schemas.SupportedContent;
}

export interface Messaging_getMessagingSupportedcontentSupportedContentIdParams {
  /** Supported Content ID */
  supportedContentId: string;
}

export interface Messaging_patchMessagingSupportedcontentSupportedContentIdParams {
  /** Supported Content ID */
  supportedContentId: string;
  /** SupportedContent */
  body: Schemas.SupportedContent;
}

export interface Messaging_deleteMessagingSupportedcontentSupportedContentIdParams {
  /** Supported Content ID */
  supportedContentId: string;
}

/**
 * Messaging API (13 operations).
 * Messaging
 * @see https://developer.genesys.cloud/devapps/api-explorer
 */
export class MessagingApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a list of messaging settings
   *
   * `GET /api/v2/messaging/settings`
   * OAuth Scopes: messaging-platform, messaging-platform:readonly
   * Permissions (ALL): messaging:setting:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-settings
   */
  async getMessagingSettings(params: Messaging_getMessagingSettingsParams = {}, options?: RequestOptions): Promise<Schemas.MessagingConfigListing> {
    return this.http.request<Schemas.MessagingConfigListing>({
      ...options,
      method: "GET",
      path: "/api/v2/messaging/settings",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a messaging setting
   *
   * `POST /api/v2/messaging/settings`
   * OAuth Scopes: messaging-platform
   * Permissions (ANY): messaging:setting:add
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-messaging-settings
   */
  async postMessagingSettings(params: Messaging_postMessagingSettingsParams, options?: RequestOptions): Promise<Schemas.MessagingSetting> {
    return this.http.request<Schemas.MessagingSetting>({
      ...options,
      method: "POST",
      path: "/api/v2/messaging/settings",
      body: params.body,
    });
  }

  /**
   * Get the organization's default settings that will be used as the default when creating an integration.
   *
   * When an integration is created a settings ID may be assigned to it. If the settings ID is not supplied, the default settings will be applied to it.
   *
   * `GET /api/v2/messaging/settings/default`
   * OAuth Scopes: messaging-platform, messaging-platform:readonly
   * Permissions (ALL): messaging:setting:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-settings-default
   */
  async getMessagingSettingsDefault(options?: RequestOptions): Promise<Schemas.MessagingSetting> {
    return this.http.request<Schemas.MessagingSetting>({
      ...options,
      method: "GET",
      path: "/api/v2/messaging/settings/default",
    });
  }

  /**
   * Set the organization's default settings that may be applied to an integration when it is created.
   *
   * When an integration is created a settings ID may be assigned to it. If the settings ID is not supplied, the default settings will be applied to it.
   *
   * `PUT /api/v2/messaging/settings/default`
   * OAuth Scopes: messaging-platform
   * Permissions (ALL): messaging:setting:edit
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-messaging-settings-default
   */
  async putMessagingSettingsDefault(params: Messaging_putMessagingSettingsDefaultParams, options?: RequestOptions): Promise<Schemas.MessagingSetting> {
    return this.http.request<Schemas.MessagingSetting>({
      ...options,
      method: "PUT",
      path: "/api/v2/messaging/settings/default",
      body: params.body,
    });
  }

  /**
   * Delete the organization's default setting, a global default will be applied to integrations without settings
   *
   * When an integration is created a settings ID may be assigned to it. If the settings ID is not supplied, the default settings will be applied to it.
   *
   * `DELETE /api/v2/messaging/settings/default`
   * OAuth Scopes: messaging-platform
   * Permissions (ALL): messaging:setting:delete
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-messaging-settings-default
   */
  async deleteMessagingSettingsDefault(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/messaging/settings/default",
    });
  }

  /**
   * Get a messaging setting
   *
   * `GET /api/v2/messaging/settings/{messageSettingId}`
   * OAuth Scopes: messaging-platform, messaging-platform:readonly
   * Permissions (ALL): messaging:setting:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-settings--messageSettingId-
   */
  async getMessagingSetting(params: Messaging_getMessagingSettingParams, options?: RequestOptions): Promise<Schemas.MessagingSetting> {
    return this.http.request<Schemas.MessagingSetting>({
      ...options,
      method: "GET",
      path: "/api/v2/messaging/settings/{messageSettingId}",
      pathParams: { messageSettingId: params.messageSettingId },
    });
  }

  /**
   * Update a messaging setting
   *
   * `PATCH /api/v2/messaging/settings/{messageSettingId}`
   * OAuth Scopes: messaging-platform
   * Permissions (ALL): messaging:setting:edit
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-messaging-settings--messageSettingId-
   */
  async patchMessagingSetting(params: Messaging_patchMessagingSettingParams, options?: RequestOptions): Promise<Schemas.MessagingSetting> {
    return this.http.request<Schemas.MessagingSetting>({
      ...options,
      method: "PATCH",
      path: "/api/v2/messaging/settings/{messageSettingId}",
      pathParams: { messageSettingId: params.messageSettingId },
      body: params.body,
    });
  }

  /**
   * Delete a messaging setting
   *
   * `DELETE /api/v2/messaging/settings/{messageSettingId}`
   * OAuth Scopes: messaging-platform
   * Permissions (ALL): messaging:setting:delete
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-messaging-settings--messageSettingId-
   */
  async deleteMessagingSetting(params: Messaging_deleteMessagingSettingParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/messaging/settings/{messageSettingId}",
      pathParams: { messageSettingId: params.messageSettingId },
    });
  }

  /**
   * Get a list of Supported Content profiles
   *
   * Deprecated - use GET /api/v2/conversations/messaging/supportedcontent as replacement
   *
   * `GET /api/v2/messaging/supportedcontent`
   * OAuth Scopes: messaging-platform, messaging-platform:readonly
   * Permissions (ALL): messaging:supportedContent:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-supportedcontent
   */
  async getMessagingSupportedcontent(params: Messaging_getMessagingSupportedcontentParams = {}, options?: RequestOptions): Promise<Schemas.SupportedContentListing> {
    return this.http.request<Schemas.SupportedContentListing>({
      ...options,
      method: "GET",
      path: "/api/v2/messaging/supportedcontent",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Supported Content profile
   *
   * Deprecated - use POST /api/v2/conversations/messaging/supportedcontent as replacement
   *
   * `POST /api/v2/messaging/supportedcontent`
   * OAuth Scopes: messaging-platform
   * Permissions (ANY): messaging:supportedContent:add
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-messaging-supportedcontent
   */
  async postMessagingSupportedcontent(params: Messaging_postMessagingSupportedcontentParams, options?: RequestOptions): Promise<Schemas.SupportedContent> {
    return this.http.request<Schemas.SupportedContent>({
      ...options,
      method: "POST",
      path: "/api/v2/messaging/supportedcontent",
      body: params.body,
    });
  }

  /**
   * Get a supported content profile
   *
   * Deprecated - use GET /api/v2/conversations/messaging/supportedcontent/{supportedContentId} as replacement
   *
   * `GET /api/v2/messaging/supportedcontent/{supportedContentId}`
   * OAuth Scopes: messaging-platform, messaging-platform:readonly
   * Permissions (ALL): messaging:supportedContent:view
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-supportedcontent--supportedContentId-
   */
  async getMessagingSupportedcontentSupportedContentId(params: Messaging_getMessagingSupportedcontentSupportedContentIdParams, options?: RequestOptions): Promise<Schemas.SupportedContent> {
    return this.http.request<Schemas.SupportedContent>({
      ...options,
      method: "GET",
      path: "/api/v2/messaging/supportedcontent/{supportedContentId}",
      pathParams: { supportedContentId: params.supportedContentId },
    });
  }

  /**
   * Update a supported content profile
   *
   * Deprecated - use PATCH /api/v2/conversations/messaging/supportedcontent/{supportedContentId} as replacement
   *
   * `PATCH /api/v2/messaging/supportedcontent/{supportedContentId}`
   * OAuth Scopes: messaging-platform
   * Permissions (ALL): messaging:supportedContent:edit
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-messaging-supportedcontent--supportedContentId-
   */
  async patchMessagingSupportedcontentSupportedContentId(params: Messaging_patchMessagingSupportedcontentSupportedContentIdParams, options?: RequestOptions): Promise<Schemas.SupportedContent> {
    return this.http.request<Schemas.SupportedContent>({
      ...options,
      method: "PATCH",
      path: "/api/v2/messaging/supportedcontent/{supportedContentId}",
      pathParams: { supportedContentId: params.supportedContentId },
      body: params.body,
    });
  }

  /**
   * Delete a supported content profile
   *
   * Deprecated - use DELETE /api/v2/conversations/messaging/supportedcontent/{supportedContentId} as replacement
   *
   * `DELETE /api/v2/messaging/supportedcontent/{supportedContentId}`
   * OAuth Scopes: messaging-platform
   * Permissions (ALL): messaging:supportedContent:delete
   * @deprecated
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-messaging-supportedcontent--supportedContentId-
   */
  async deleteMessagingSupportedcontentSupportedContentId(params: Messaging_deleteMessagingSupportedcontentSupportedContentIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/messaging/supportedcontent/{supportedContentId}",
      pathParams: { supportedContentId: params.supportedContentId },
    });
  }

}
