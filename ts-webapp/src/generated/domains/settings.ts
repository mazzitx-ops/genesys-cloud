/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Settings (settings)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Settings_patchEmailsSettingsParams {
  body?: Schemas.EmailSettings;
}

export interface Settings_patchEmailsSettingsThreadingParams {
  body?: Schemas.EmailThreadingSettings;
}

export interface Settings_putExternalcontactsSettingsParams {
  body?: Schemas.ExternalContactsSettings;
}

export interface Settings_patchSettingsExecutiondataParams {
  /** New Execution Data Setting */
  body: Schemas.ExecutionDataSettingsRequest;
}

export interface Settings_getUsersAgentuiAgentsAutoanswerAgentIdSettingsParams {
  /** The agent to apply the auto answer settings to */
  agentId: string;
}

export interface Settings_putUsersAgentuiAgentsAutoanswerAgentIdSettingsParams {
  /** The agent to apply the auto answer settings to */
  agentId: string;
  /** AutoAnswerSettings */
  body: Schemas.AutoAnswerSettings;
}

export interface Settings_patchUsersAgentuiAgentsAutoanswerAgentIdSettingsParams {
  /** The agent to apply the auto answer settings to */
  agentId: string;
  /** AutoAnswerSettings */
  body: Schemas.AutoAnswerSettings;
}

export interface Settings_deleteUsersAgentuiAgentsAutoanswerAgentIdSettingsParams {
  /** The agent to apply the auto answer settings to */
  agentId: string;
}

/**
 * Settings API (14 operations).
 * Persist settings
 */
export class SettingsApi {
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
  async patchEmailsSettings(params: Settings_patchEmailsSettingsParams = {}, options?: RequestOptions): Promise<Schemas.EmailSettings> {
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
  async patchEmailsSettingsThreading(params: Settings_patchEmailsSettingsThreadingParams = {}, options?: RequestOptions): Promise<Schemas.EmailThreadingSettings> {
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

  /**
   * Get settings
   *
   * `GET /api/v2/externalcontacts/settings`
   * OAuth Scopes: external-contacts, external-contacts:readonly
   * Permissions (ANY): externalContacts:settings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-settings
   */
  async getExternalcontactsSettings(options?: RequestOptions): Promise<Schemas.ExternalContactsSettings> {
    return this.http.request<Schemas.ExternalContactsSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/externalcontacts/settings",
    });
  }

  /**
   * Set settings
   *
   * `PUT /api/v2/externalcontacts/settings`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-settings
   */
  async putExternalcontactsSettings(params: Settings_putExternalcontactsSettingsParams = {}, options?: RequestOptions): Promise<Schemas.UpdatedSettingsResponse> {
    return this.http.request<Schemas.UpdatedSettingsResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/externalcontacts/settings",
      body: params.body,
    });
  }

  /**
   * Delete settings
   *
   * `DELETE /api/v2/externalcontacts/settings`
   * OAuth Scopes: external-contacts
   * Permissions (ANY): externalContacts:settings:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-settings
   */
  async deleteExternalcontactsSettings(options?: RequestOptions): Promise<Schemas.UpdatedSettingsResponse | void> {
    return this.http.request<Schemas.UpdatedSettingsResponse | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/externalcontacts/settings",
    });
  }

  /**
   * Get the execution history enabled setting.
   *
   * `GET /api/v2/settings/executiondata`
   * OAuth Scopes: architect, architect:readonly
   * Permissions (ANY): settings:executiondata:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-settings-executiondata
   */
  async getSettingsExecutiondata(options?: RequestOptions): Promise<Schemas.ExecutionDataGlobalSettingsResponse> {
    return this.http.request<Schemas.ExecutionDataGlobalSettingsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/settings/executiondata",
    });
  }

  /**
   * Edit the execution history on off setting.
   *
   * `PATCH /api/v2/settings/executiondata`
   * OAuth Scopes: architect
   * Permissions (ANY): settings:executiondata:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-settings-executiondata
   */
  async patchSettingsExecutiondata(params: Settings_patchSettingsExecutiondataParams, options?: RequestOptions): Promise<Schemas.ExecutionDataGlobalSettingsResponse> {
    return this.http.request<Schemas.ExecutionDataGlobalSettingsResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/settings/executiondata",
      body: params.body,
    });
  }

  /**
   * Get agent auto answer settings
   *
   * `GET /api/v2/users/agentui/agents/autoanswer/{agentId}/settings`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): agentUI:agents:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-agentui-agents-autoanswer--agentId--settings
   */
  async getUsersAgentuiAgentsAutoanswerAgentIdSettings(params: Settings_getUsersAgentuiAgentsAutoanswerAgentIdSettingsParams, options?: RequestOptions): Promise<Schemas.AutoAnswerSettings> {
    return this.http.request<Schemas.AutoAnswerSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/users/agentui/agents/autoanswer/{agentId}/settings",
      pathParams: { agentId: params.agentId },
    });
  }

  /**
   * Set agent auto answer settings
   *
   * `PUT /api/v2/users/agentui/agents/autoanswer/{agentId}/settings`
   * OAuth Scopes: users
   * Permissions (ANY): agentUI:agents:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-agentui-agents-autoanswer--agentId--settings
   */
  async putUsersAgentuiAgentsAutoanswerAgentIdSettings(params: Settings_putUsersAgentuiAgentsAutoanswerAgentIdSettingsParams, options?: RequestOptions): Promise<Schemas.AutoAnswerSettings> {
    return this.http.request<Schemas.AutoAnswerSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/users/agentui/agents/autoanswer/{agentId}/settings",
      pathParams: { agentId: params.agentId },
      body: params.body,
    });
  }

  /**
   * Update agent auto answer settings
   *
   * `PATCH /api/v2/users/agentui/agents/autoanswer/{agentId}/settings`
   * OAuth Scopes: users
   * Permissions (ANY): agentUI:agents:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users-agentui-agents-autoanswer--agentId--settings
   */
  async patchUsersAgentuiAgentsAutoanswerAgentIdSettings(params: Settings_patchUsersAgentuiAgentsAutoanswerAgentIdSettingsParams, options?: RequestOptions): Promise<Schemas.AutoAnswerSettings> {
    return this.http.request<Schemas.AutoAnswerSettings>({
      ...options,
      method: "PATCH",
      path: "/api/v2/users/agentui/agents/autoanswer/{agentId}/settings",
      pathParams: { agentId: params.agentId },
      body: params.body,
    });
  }

  /**
   * Delete agent auto answer settings
   *
   * `DELETE /api/v2/users/agentui/agents/autoanswer/{agentId}/settings`
   * OAuth Scopes: users
   * Permissions (ANY): agentUI:agents:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-agentui-agents-autoanswer--agentId--settings
   */
  async deleteUsersAgentuiAgentsAutoanswerAgentIdSettings(params: Settings_deleteUsersAgentuiAgentsAutoanswerAgentIdSettingsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/agentui/agents/autoanswer/{agentId}/settings",
      pathParams: { agentId: params.agentId },
    });
  }

}
