/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Agent UI (agent-ui)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface AgentUi_getUsersAgentuiAgentsAutoanswerAgentIdSettingsParams {
  /** The agent to apply the auto answer settings to */
  agentId: string;
}

export interface AgentUi_putUsersAgentuiAgentsAutoanswerAgentIdSettingsParams {
  /** The agent to apply the auto answer settings to */
  agentId: string;
  /** AutoAnswerSettings */
  body: Schemas.AutoAnswerSettings;
}

export interface AgentUi_patchUsersAgentuiAgentsAutoanswerAgentIdSettingsParams {
  /** The agent to apply the auto answer settings to */
  agentId: string;
  /** AutoAnswerSettings */
  body: Schemas.AutoAnswerSettings;
}

export interface AgentUi_deleteUsersAgentuiAgentsAutoanswerAgentIdSettingsParams {
  /** The agent to apply the auto answer settings to */
  agentId: string;
}

/**
 * Agent UI API (4 operations).
 * Agent UI settings and configuration
 */
export class AgentUiApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get agent auto answer settings
   *
   * `GET /api/v2/users/agentui/agents/autoanswer/{agentId}/settings`
   * OAuth Scopes: users, users:readonly
   * Permissions (ANY): agentUI:agents:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-agentui-agents-autoanswer--agentId--settings
   */
  async getUsersAgentuiAgentsAutoanswerAgentIdSettings(params: AgentUi_getUsersAgentuiAgentsAutoanswerAgentIdSettingsParams, options?: RequestOptions): Promise<Schemas.AutoAnswerSettings> {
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
  async putUsersAgentuiAgentsAutoanswerAgentIdSettings(params: AgentUi_putUsersAgentuiAgentsAutoanswerAgentIdSettingsParams, options?: RequestOptions): Promise<Schemas.AutoAnswerSettings> {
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
  async patchUsersAgentuiAgentsAutoanswerAgentIdSettings(params: AgentUi_patchUsersAgentuiAgentsAutoanswerAgentIdSettingsParams, options?: RequestOptions): Promise<Schemas.AutoAnswerSettings> {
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
  async deleteUsersAgentuiAgentsAutoanswerAgentIdSettings(params: AgentUi_deleteUsersAgentuiAgentsAutoanswerAgentIdSettingsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/agentui/agents/autoanswer/{agentId}/settings",
      pathParams: { agentId: params.agentId },
    });
  }

}
