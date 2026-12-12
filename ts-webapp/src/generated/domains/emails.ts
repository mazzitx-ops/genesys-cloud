/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Emails (emails)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Emails_patchEmailsSettingsParams {
  body?: Schemas.EmailSettings;
}

export interface Emails_patchEmailsSettingsThreadingParams {
  body?: Schemas.EmailThreadingSettings;
}

/** Emails API (5 operations). */
export class EmailsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get email Contact Center settings
   *
   * `GET /api/v2/emails/settings`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:settings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-emails-settings
   */
  async getEmailsSettings(options?: RequestOptions): Promise<Schemas.EmailSettings> {
    return this.http.request<Schemas.EmailSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/emails/settings",
    });
  }

  /**
   * Patch email Contact Center settings
   *
   * `PATCH /api/v2/emails/settings`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-emails-settings
   */
  async patchEmailsSettings(params: Emails_patchEmailsSettingsParams = {}, options?: RequestOptions): Promise<Schemas.EmailSettings> {
    return this.http.request<Schemas.EmailSettings>({
      ...options,
      method: "PATCH",
      path: "/api/v2/emails/settings",
      body: params.body,
    });
  }

  /**
   * Get email threading settings
   *
   * `GET /api/v2/emails/settings/threading`
   * OAuth Scopes: conversations, conversations:readonly
   * Permissions (ANY): conversation:emailThreadingSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-emails-settings-threading
   */
  async getEmailsSettingsThreading(options?: RequestOptions): Promise<Schemas.EmailThreadingSettings> {
    return this.http.request<Schemas.EmailThreadingSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/emails/settings/threading",
    });
  }

  /**
   * Patch email threading settings
   *
   * `PATCH /api/v2/emails/settings/threading`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:emailThreadingSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-emails-settings-threading
   */
  async patchEmailsSettingsThreading(params: Emails_patchEmailsSettingsThreadingParams = {}, options?: RequestOptions): Promise<Schemas.EmailThreadingSettings> {
    return this.http.request<Schemas.EmailThreadingSettings>({
      ...options,
      method: "PATCH",
      path: "/api/v2/emails/settings/threading",
      body: params.body,
    });
  }

  /**
   * Reset email threading settings to default
   *
   * `DELETE /api/v2/emails/settings/threading`
   * OAuth Scopes: conversations
   * Permissions (ANY): conversation:emailThreadingSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-emails-settings-threading
   */
  async deleteEmailsSettingsThreading(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/emails/settings/threading",
    });
  }

}
