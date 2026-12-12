/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Agent Assistants (agent-assistants)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface AgentAssistants_getAssistantsParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. Deprecated in favour of pageSize */
    limit?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Return the assistant by the given name. */
    name?: string;
    /** Which fields, if any, to expand */
    expand?: "copilot";
  };
}

export interface AgentAssistants_postAssistantsParams {
  body: Schemas.Assistant;
}

export interface AgentAssistants_getAssistantsAgentchecklistsParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** The page size for the listing. The max that will be returned is 100. */
    pageSize?: string;
    /** The agent checklist name prefix filter applied to the listing. */
    namePrefix?: string;
    /** The agent checklist language filter applied to the listing. */
    language?: string;
    /** The sort order for the listing */
    sortOrder?: "asc" | "desc";
    /** The field to sort by for the listing. */
    sortBy?: "dateModified" | "language" | "name";
    /** Agent checklist IDs (repeat param or comma-separated). Do not use with other optional filters. */
    agentChecklistIds?: string[];
  };
}

export interface AgentAssistants_postAssistantsAgentchecklistsParams {
  /** Request body containing details of checklist to be added */
  body: Schemas.AgentChecklist;
}

export interface AgentAssistants_getAssistantsAgentchecklistParams {
  /** Agent Checklist ID */
  agentChecklistId: string;
}

export interface AgentAssistants_putAssistantsAgentchecklistParams {
  /** Agent Checklist ID */
  agentChecklistId: string;
  /** Request body containing details of checklist to be updated */
  body: Schemas.AgentChecklist;
}

export interface AgentAssistants_deleteAssistantsAgentchecklistParams {
  /** Agent Checklist ID */
  agentChecklistId: string;
}

export interface AgentAssistants_getAssistantsQueuesParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Comma-separated identifiers of the queues that need to be retrieved. */
    queueIds?: string;
    /** Which fields, if any, to expand. */
    expand?: "assistant";
  };
}

export interface AgentAssistants_getAssistantParams {
  /** Assistant ID */
  assistantId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: "copilot";
    /** Language variation */
    languageVariation?: string;
    /** Fall back to primary assistant if specified variation is not found */
    fallbackToPrimaryAssistant?: boolean;
  };
}

export interface AgentAssistants_patchAssistantParams {
  /** Assistant ID */
  assistantId: string;
  body: Schemas.Assistant;
}

export interface AgentAssistants_deleteAssistantParams {
  /** Assistant ID */
  assistantId: string;
}

export interface AgentAssistants_getAssistantQueuesParams {
  /** Assistant ID */
  assistantId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Which fields, if any, to expand. */
    expand?: "assistant";
  };
}

export interface AgentAssistants_patchAssistantQueuesParams {
  /** Assistant ID */
  assistantId: string;
  body: Schemas.AssistantQueue[];
}

export interface AgentAssistants_deleteAssistantQueuesParams {
  /** Assistant ID */
  assistantId: string;
  query?: {
    /** Comma-separated identifiers of the queues that need to be deleted. */
    queueIds?: string;
  };
}

export interface AgentAssistants_getAssistantQueueParams {
  /** Assistant ID */
  assistantId: string;
  /** Queue ID */
  queueId: string;
  query?: {
    /** Which fields, if any, to expand. */
    expand?: "assistant";
  };
}

export interface AgentAssistants_putAssistantQueueParams {
  /** Assistant ID */
  assistantId: string;
  /** Queue ID */
  queueId: string;
  body: Schemas.AssistantQueue;
}

export interface AgentAssistants_deleteAssistantQueueParams {
  /** Assistant ID */
  assistantId: string;
  /** Queue ID */
  queueId: string;
}

export interface AgentAssistants_postAssistantQueueUsersBulkAddParams {
  /** Assistant ID */
  assistantId: string;
  /** Queue ID */
  queueId: string;
  body: Schemas.AssistantQueueUsersBulkAddRequest;
}

export interface AgentAssistants_postAssistantQueueUsersBulkRemoveParams {
  /** Assistant ID */
  assistantId: string;
  /** Queue ID */
  queueId: string;
  body: Schemas.AssistantQueueUsersBulkRemoveRequest;
}

export interface AgentAssistants_postAssistantQueueUsersJobsParams {
  /** Assistant ID */
  assistantId: string;
  /** Queue ID */
  queueId: string;
  body: Schemas.AssistantQueueUsersJobsRequest;
}

export interface AgentAssistants_getAssistantQueueUsersJobParams {
  /** Assistant ID */
  assistantId: string;
  /** Queue ID */
  queueId: string;
  /** Job ID */
  jobId: string;
}

export interface AgentAssistants_postAssistantQueueUsersQueryParams {
  /** Assistant ID */
  assistantId: string;
  /** Queue ID */
  queueId: string;
  body: Schemas.AssistantQueueUsersQueryRequest;
  query?: {
    /** Which fields, if any, to expand with. */
    expand?: ("assistant" | "copilot")[];
  };
}

/**
 * Agent Assistants API (23 operations).
 * Manage virtual agent assistants.
 */
export class AgentAssistantsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get all assistants.
   *
   * `GET /api/v2/assistants`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ALL): assistants:assistant:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants
   */
  async getAssistants(params: AgentAssistants_getAssistantsParams = {}, options?: RequestOptions): Promise<Schemas.AssistantListing> {
    return this.http.request<Schemas.AssistantListing>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an Assistant.
   *
   * `POST /api/v2/assistants`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:assistant:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants
   */
  async postAssistants(params: AgentAssistants_postAssistantsParams, options?: RequestOptions): Promise<Schemas.Assistant> {
    return this.http.request<Schemas.Assistant>({
      ...options,
      method: "POST",
      path: "/api/v2/assistants",
      body: params.body,
    });
  }

  /**
   * Get the list of agent checklists
   *
   * `GET /api/v2/assistants/agentchecklists`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ALL): assistants:agentchecklist:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-agentchecklists
   */
  async getAssistantsAgentchecklists(params: AgentAssistants_getAssistantsAgentchecklistsParams = {}, options?: RequestOptions): Promise<Schemas.AgentChecklistListing> {
    return this.http.request<Schemas.AgentChecklistListing>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants/agentchecklists",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { agentChecklistIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create an agent checklist
   *
   * `POST /api/v2/assistants/agentchecklists`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:agentchecklist:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants-agentchecklists
   */
  async postAssistantsAgentchecklists(params: AgentAssistants_postAssistantsAgentchecklistsParams, options?: RequestOptions): Promise<Schemas.AgentChecklist> {
    return this.http.request<Schemas.AgentChecklist>({
      ...options,
      method: "POST",
      path: "/api/v2/assistants/agentchecklists",
      body: params.body,
    });
  }

  /**
   * Get the list of supported languages
   *
   * `GET /api/v2/assistants/agentchecklists/languages`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ALL): assistants:agentchecklist:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-agentchecklists-languages
   */
  async getAssistantsAgentchecklistsLanguages(options?: RequestOptions): Promise<Schemas.EntityListing> {
    return this.http.request<Schemas.EntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants/agentchecklists/languages",
    });
  }

  /**
   * Get an agent checklist
   *
   * `GET /api/v2/assistants/agentchecklists/{agentChecklistId}`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ALL): assistants:agentchecklist:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-agentchecklists--agentChecklistId-
   */
  async getAssistantsAgentchecklist(params: AgentAssistants_getAssistantsAgentchecklistParams, options?: RequestOptions): Promise<Schemas.AgentChecklist> {
    return this.http.request<Schemas.AgentChecklist>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants/agentchecklists/{agentChecklistId}",
      pathParams: { agentChecklistId: params.agentChecklistId },
    });
  }

  /**
   * Update an agent checklist
   *
   * `PUT /api/v2/assistants/agentchecklists/{agentChecklistId}`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:agentchecklist:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-assistants-agentchecklists--agentChecklistId-
   */
  async putAssistantsAgentchecklist(params: AgentAssistants_putAssistantsAgentchecklistParams, options?: RequestOptions): Promise<Schemas.AgentChecklist> {
    return this.http.request<Schemas.AgentChecklist>({
      ...options,
      method: "PUT",
      path: "/api/v2/assistants/agentchecklists/{agentChecklistId}",
      pathParams: { agentChecklistId: params.agentChecklistId },
      body: params.body,
    });
  }

  /**
   * Delete an agent checklist
   *
   * `DELETE /api/v2/assistants/agentchecklists/{agentChecklistId}`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:agentchecklist:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants-agentchecklists--agentChecklistId-
   */
  async deleteAssistantsAgentchecklist(params: AgentAssistants_deleteAssistantsAgentchecklistParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/assistants/agentchecklists/{agentChecklistId}",
      pathParams: { agentChecklistId: params.agentChecklistId },
    });
  }

  /**
   * Get all queues assigned to any assistant.
   *
   * `GET /api/v2/assistants/queues`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ALL): assistants:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-queues
   */
  async getAssistantsQueues(params: AgentAssistants_getAssistantsQueuesParams = {}, options?: RequestOptions): Promise<Schemas.AssistantQueueListing> {
    return this.http.request<Schemas.AssistantQueueListing>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants/queues",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get an assistant.
   *
   * `GET /api/v2/assistants/{assistantId}`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ALL): assistants:assistant:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId-
   */
  async getAssistant(params: AgentAssistants_getAssistantParams, options?: RequestOptions): Promise<Schemas.Assistant> {
    return this.http.request<Schemas.Assistant>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants/{assistantId}",
      pathParams: { assistantId: params.assistantId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update an assistant.
   *
   * `PATCH /api/v2/assistants/{assistantId}`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:assistant:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-assistants--assistantId-
   */
  async patchAssistant(params: AgentAssistants_patchAssistantParams, options?: RequestOptions): Promise<Schemas.Assistant> {
    return this.http.request<Schemas.Assistant>({
      ...options,
      method: "PATCH",
      path: "/api/v2/assistants/{assistantId}",
      pathParams: { assistantId: params.assistantId },
      body: params.body,
    });
  }

  /**
   * Delete an assistant.
   *
   * `DELETE /api/v2/assistants/{assistantId}`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:assistant:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants--assistantId-
   */
  async deleteAssistant(params: AgentAssistants_deleteAssistantParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/assistants/{assistantId}",
      pathParams: { assistantId: params.assistantId },
    });
  }

  /**
   * Get all the queues associated with an assistant.
   *
   * `GET /api/v2/assistants/{assistantId}/queues`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ALL): assistants:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--queues
   */
  async getAssistantQueues(params: AgentAssistants_getAssistantQueuesParams, options?: RequestOptions): Promise<Schemas.AssistantQueueListing> {
    return this.http.request<Schemas.AssistantQueueListing>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants/{assistantId}/queues",
      pathParams: { assistantId: params.assistantId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update Queues for an Assistant.
   *
   * `PATCH /api/v2/assistants/{assistantId}/queues`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:queue:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-assistants--assistantId--queues
   */
  async patchAssistantQueues(params: AgentAssistants_patchAssistantQueuesParams, options?: RequestOptions): Promise<Schemas.AssistantQueueListing> {
    return this.http.request<Schemas.AssistantQueueListing>({
      ...options,
      method: "PATCH",
      path: "/api/v2/assistants/{assistantId}/queues",
      pathParams: { assistantId: params.assistantId },
      body: params.body,
    });
  }

  /**
   * Disassociate the queues from an assistant for the given assistant ID and queue IDs.
   *
   * `DELETE /api/v2/assistants/{assistantId}/queues`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:queue:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants--assistantId--queues
   */
  async deleteAssistantQueues(params: AgentAssistants_deleteAssistantQueuesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/assistants/{assistantId}/queues",
      pathParams: { assistantId: params.assistantId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get queue Information for an assistant.
   *
   * `GET /api/v2/assistants/{assistantId}/queues/{queueId}`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ALL): assistants:queue:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--queues--queueId-
   */
  async getAssistantQueue(params: AgentAssistants_getAssistantQueueParams, options?: RequestOptions): Promise<Schemas.AssistantQueue> {
    return this.http.request<Schemas.AssistantQueue>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants/{assistantId}/queues/{queueId}",
      pathParams: { assistantId: params.assistantId, queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a queue assistant association.
   *
   * `PUT /api/v2/assistants/{assistantId}/queues/{queueId}`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:queue:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-assistants--assistantId--queues--queueId-
   */
  async putAssistantQueue(params: AgentAssistants_putAssistantQueueParams, options?: RequestOptions): Promise<Schemas.AssistantQueue> {
    return this.http.request<Schemas.AssistantQueue>({
      ...options,
      method: "PUT",
      path: "/api/v2/assistants/{assistantId}/queues/{queueId}",
      pathParams: { assistantId: params.assistantId, queueId: params.queueId },
      body: params.body,
    });
  }

  /**
   * Disassociate a queue from an assistant.
   *
   * `DELETE /api/v2/assistants/{assistantId}/queues/{queueId}`
   * OAuth Scopes: assistants
   * Permissions (ALL): assistants:queue:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants--assistantId--queues--queueId-
   */
  async deleteAssistantQueue(params: AgentAssistants_deleteAssistantQueueParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/assistants/{assistantId}/queues/{queueId}",
      pathParams: { assistantId: params.assistantId, queueId: params.queueId },
    });
  }

  /**
   * Bulk add users to assistant-queue (requires manual assignment mode).
   *
   * `POST /api/v2/assistants/{assistantId}/queues/{queueId}/users/bulk/add`
   * OAuth Scopes: assistants
   * Permissions (ANY): assistants:queueUserAssignment:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--queues--queueId--users-bulk-add
   */
  async postAssistantQueueUsersBulkAdd(params: AgentAssistants_postAssistantQueueUsersBulkAddParams, options?: RequestOptions): Promise<Schemas.BulkResponse | void> {
    return this.http.request<Schemas.BulkResponse | void>({
      ...options,
      method: "POST",
      path: "/api/v2/assistants/{assistantId}/queues/{queueId}/users/bulk/add",
      pathParams: { assistantId: params.assistantId, queueId: params.queueId },
      body: params.body,
    });
  }

  /**
   * Bulk remove users from assistant-queue (requires manual assignment mode).
   *
   * `POST /api/v2/assistants/{assistantId}/queues/{queueId}/users/bulk/remove`
   * OAuth Scopes: assistants
   * Permissions (ANY): assistants:queueUserAssignment:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--queues--queueId--users-bulk-remove
   */
  async postAssistantQueueUsersBulkRemove(params: AgentAssistants_postAssistantQueueUsersBulkRemoveParams, options?: RequestOptions): Promise<Schemas.BulkResponse | void> {
    return this.http.request<Schemas.BulkResponse | void>({
      ...options,
      method: "POST",
      path: "/api/v2/assistants/{assistantId}/queues/{queueId}/users/bulk/remove",
      pathParams: { assistantId: params.assistantId, queueId: params.queueId },
      body: params.body,
    });
  }

  /**
   * Start a new job to assistant-queue.
   *
   * `POST /api/v2/assistants/{assistantId}/queues/{queueId}/users/jobs`
   * OAuth Scopes: assistants
   * Permissions (ANY): assistants:queueUserJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--queues--queueId--users-jobs
   */
  async postAssistantQueueUsersJobs(params: AgentAssistants_postAssistantQueueUsersJobsParams, options?: RequestOptions): Promise<Schemas.AssistantQueueUsersJobsResponse> {
    return this.http.request<Schemas.AssistantQueueUsersJobsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/assistants/{assistantId}/queues/{queueId}/users/jobs",
      pathParams: { assistantId: params.assistantId, queueId: params.queueId },
      body: params.body,
    });
  }

  /**
   * Get job details.
   *
   * `GET /api/v2/assistants/{assistantId}/queues/{queueId}/users/jobs/{jobId}`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ANY): assistants:queueUserJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--queues--queueId--users-jobs--jobId-
   */
  async getAssistantQueueUsersJob(params: AgentAssistants_getAssistantQueueUsersJobParams, options?: RequestOptions): Promise<Schemas.AssistantQueueUsersJobsResponse> {
    return this.http.request<Schemas.AssistantQueueUsersJobsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/assistants/{assistantId}/queues/{queueId}/users/jobs/{jobId}",
      pathParams: { assistantId: params.assistantId, queueId: params.queueId, jobId: params.jobId },
    });
  }

  /**
   * Query for users in the assistant-queue (requires manual assignment mode).
   *
   * `POST /api/v2/assistants/{assistantId}/queues/{queueId}/users/query`
   * OAuth Scopes: assistants, assistants:readonly
   * Permissions (ANY): assistants:queueUserAssignment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--queues--queueId--users-query
   */
  async postAssistantQueueUsersQuery(params: AgentAssistants_postAssistantQueueUsersQueryParams, options?: RequestOptions): Promise<Schemas.AssistantQueueUsersQueryResponse> {
    return this.http.request<Schemas.AssistantQueueUsersQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/assistants/{assistantId}/queues/{queueId}/users/query",
      pathParams: { assistantId: params.assistantId, queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

}
