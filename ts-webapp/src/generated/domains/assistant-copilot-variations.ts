/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Assistant Copilot Variations (assistant-copilot-variations)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface AssistantCopilotVariations_getAssistantVariationsParams {
  /** Assistant ID */
  assistantId: string;
}

export interface AssistantCopilotVariations_postAssistantVariationsParams {
  /** Assistant ID */
  assistantId: string;
  body: Schemas.AssistantCopilotVariation;
}

export interface AssistantCopilotVariations_getAssistantVariationParams {
  /** Assistant ID */
  assistantId: string;
  /** Variation ID */
  variationId: string;
}

export interface AssistantCopilotVariations_putAssistantVariationParams {
  /** Assistant ID */
  assistantId: string;
  /** Variation ID */
  variationId: string;
  body: Schemas.AssistantCopilotVariation;
}

export interface AssistantCopilotVariations_deleteAssistantVariationParams {
  /** Assistant ID */
  assistantId: string;
  /** Variation ID */
  variationId: string;
}

/**
 * Assistant Copilot Variations API (5 operations).
 * Manage assistant copilot variations.
 */
export class AssistantCopilotVariationsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get variations of an assistant copilot
   *
   * `GET /api/v2/assistants/{assistantId}/variations`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ALL): assistants:copilot:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--variations
   */
  async getAssistantVariations(params: AssistantCopilotVariations_getAssistantVariationsParams, options?: RequestOptions): Promise<Schemas.AssistantCopilotVariationListing> {
    return this.http.request<Schemas.AssistantCopilotVariationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants/{assistantId}/variations",
      pathParams: { assistantId: params.assistantId },
    });
  }

  /**
   * Create assistant copilot variation
   *
   * `POST /api/v2/assistants/{assistantId}/variations`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:copilot:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--variations
   */
  async postAssistantVariations(params: AssistantCopilotVariations_postAssistantVariationsParams, options?: RequestOptions): Promise<Schemas.AssistantCopilotVariation> {
    return this.http.request<Schemas.AssistantCopilotVariation>({
      ...options,
      method: "POST",
      path: "/api/v2/assistants/{assistantId}/variations",
      pathParams: { assistantId: params.assistantId },
      body: params.body,
    });
  }

  /**
   * Get assistant copilot variation by id
   *
   * `GET /api/v2/assistants/{assistantId}/variations/{variationId}`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ALL): assistants:copilot:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--variations--variationId-
   */
  async getAssistantVariation(params: AssistantCopilotVariations_getAssistantVariationParams, options?: RequestOptions): Promise<Schemas.AssistantCopilotVariation> {
    return this.http.request<Schemas.AssistantCopilotVariation>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants/{assistantId}/variations/{variationId}",
      pathParams: { assistantId: params.assistantId, variationId: params.variationId },
    });
  }

  /**
   * Update assistant copilot variation by id
   *
   * `PUT /api/v2/assistants/{assistantId}/variations/{variationId}`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:copilot:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-assistants--assistantId--variations--variationId-
   */
  async putAssistantVariation(params: AssistantCopilotVariations_putAssistantVariationParams, options?: RequestOptions): Promise<Schemas.AssistantCopilotVariation> {
    return this.http.request<Schemas.AssistantCopilotVariation>({
      ...options,
      method: "PUT",
      path: "/api/v2/assistants/{assistantId}/variations/{variationId}",
      pathParams: { assistantId: params.assistantId, variationId: params.variationId },
      body: params.body,
    });
  }

  /**
   * Delete assistant copilot variation by id
   *
   * `DELETE /api/v2/assistants/{assistantId}/variations/{variationId}`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:copilot:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants--assistantId--variations--variationId-
   */
  async deleteAssistantVariation(params: AssistantCopilotVariations_deleteAssistantVariationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/assistants/{assistantId}/variations/{variationId}",
      pathParams: { assistantId: params.assistantId, variationId: params.variationId },
    });
  }

}
