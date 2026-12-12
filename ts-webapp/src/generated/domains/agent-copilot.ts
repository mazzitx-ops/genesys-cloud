/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Agent Copilot (agent-copilot)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface AgentCopilot_getAssistantsCopilotFeaturesupportParams {
  query?: {
    /** Which language are the features supported for */
    language?: string;
  };
}

export interface AgentCopilot_getAssistantCopilotParams {
  /** Assistant ID */
  assistantId: string;
}

export interface AgentCopilot_putAssistantCopilotParams {
  /** Assistant ID */
  assistantId: string;
  body: Schemas.Copilot;
}

/**
 * Agent Copilot API (3 operations).
 * Manage agent copilot configuration.
 */
export class AgentCopilotApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get information about the support of features for all the languages or only for a certain language.
   *
   * `GET /api/v2/assistants/copilot/featuresupport`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ANY): assistants:copilot:view, assistants:copilotFeatureSupport:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-copilot-featuresupport
   */
  async getAssistantsCopilotFeaturesupport(params: AgentCopilot_getAssistantsCopilotFeaturesupportParams = {}, options?: RequestOptions): Promise<Schemas.LanguageSupportResponse> {
    return this.http.request<Schemas.LanguageSupportResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants/copilot/featuresupport",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get copilot configuration of an assistant.
   *
   * `GET /api/v2/assistants/{assistantId}/copilot`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ALL): assistants:copilot:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--copilot
   */
  async getAssistantCopilot(params: AgentCopilot_getAssistantCopilotParams, options?: RequestOptions): Promise<Schemas.Copilot> {
    return this.http.request<Schemas.Copilot>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants/{assistantId}/copilot",
      pathParams: { assistantId: params.assistantId },
    });
  }

  /**
   * Update agent copilot configuration
   *
   * `PUT /api/v2/assistants/{assistantId}/copilot`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:copilot:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-assistants--assistantId--copilot
   */
  async putAssistantCopilot(params: AgentCopilot_putAssistantCopilotParams, options?: RequestOptions): Promise<Schemas.Copilot> {
    return this.http.request<Schemas.Copilot>({
      ...options,
      method: "PUT",
      path: "/api/v2/assistants/{assistantId}/copilot",
      pathParams: { assistantId: params.assistantId },
      body: params.body,
    });
  }

}
