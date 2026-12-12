/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Virtual Agents (virtual-agents)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface VirtualAgents_getAgenticVirtualagentsParams {
  query?: {
    /** Filter by matching name - case insensitive. */
    name?: string;
    /** Filter by name contains - case insensitive. */
    nameContains?: string;
    /** Filter by status. */
    status?: "Draft" | "Published";
    /** Sort by. Default value dateModified. */
    sortBy?: "dateModified" | "name" | "status";
    /** Sort Order. Default value desc. */
    sortOrder?: "asc" | "desc";
    /** Page number. */
    pageNumber?: number;
    /** Page size. The maximum page size is 100. */
    pageSize?: number;
  };
}

export interface VirtualAgents_postAgenticVirtualagentsParams {
  body: Schemas.CreateAgenticVirtualAgent;
}

export interface VirtualAgents_getAgenticVirtualagentParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
}

export interface VirtualAgents_patchAgenticVirtualagentParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  body: Schemas.UpdateAgenticVirtualAgent;
}

export interface VirtualAgents_deleteAgenticVirtualagentJobsParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
}

export interface VirtualAgents_getAgenticVirtualagentJobParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  /** jobId */
  jobId: string;
}

export interface VirtualAgents_postAgenticVirtualagentVersionsParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  body: Schemas.CreateAgenticVirtualAgentVersion;
  query?: {
    /** Validate the request without creating the version. */
    validateOnly?: boolean;
  };
}

export interface VirtualAgents_getAgenticVirtualagentVersionParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  /** Version ID */
  versionId: string;
}

export interface VirtualAgents_patchAgenticVirtualagentVersionParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  /** Version ID */
  versionId: string;
  body: Schemas.UpdateAgenticVirtualAgentVersion;
  query?: {
    /** Validate the update without saving the version. */
    validateOnly?: boolean;
  };
}

export interface VirtualAgents_postAgenticVirtualagentVersionJobsParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  /** Version ID */
  versionId: string;
  body: Schemas.AgenticVirtualAgentVersionPublishJobRequest;
}

export interface VirtualAgents_getAgenticVirtualagentVersionJobParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  /** Version ID */
  versionId: string;
  /** jobId */
  jobId: string;
}

/** Virtual Agents API (11 operations). */
export class VirtualAgentsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get all virtual agents.
   *
   * `GET /api/v2/agentic/virtualagents`
   * OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
   * Permissions (ALL): agentic:virtualAgent:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents
   */
  async getAgenticVirtualagents(params: VirtualAgents_getAgenticVirtualagentsParams = {}, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentEntityListing> {
    return this.http.request<Schemas.AgenticVirtualAgentEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/agentic/virtualagents",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a virtual agent.
   *
   * `POST /api/v2/agentic/virtualagents`
   * OAuth Scopes: agentic-virtualagents
   * Permissions (ALL): agentic:virtualAgent:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents
   */
  async postAgenticVirtualagents(params: VirtualAgents_postAgenticVirtualagentsParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgent> {
    return this.http.request<Schemas.AgenticVirtualAgent>({
      ...options,
      method: "POST",
      path: "/api/v2/agentic/virtualagents",
      body: params.body,
    });
  }

  /**
   * Get virtual agent.
   *
   * `GET /api/v2/agentic/virtualagents/{virtualAgentId}`
   * OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
   * Permissions (ALL): agentic:virtualAgent:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId-
   */
  async getAgenticVirtualagent(params: VirtualAgents_getAgenticVirtualagentParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgent> {
    return this.http.request<Schemas.AgenticVirtualAgent>({
      ...options,
      method: "GET",
      path: "/api/v2/agentic/virtualagents/{virtualAgentId}",
      pathParams: { virtualAgentId: params.virtualAgentId },
    });
  }

  /**
   * Update a virtual agent.
   *
   * `PATCH /api/v2/agentic/virtualagents/{virtualAgentId}`
   * OAuth Scopes: agentic-virtualagents
   * Permissions (ALL): agentic:virtualAgent:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-agentic-virtualagents--virtualAgentId-
   */
  async patchAgenticVirtualagent(params: VirtualAgents_patchAgenticVirtualagentParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgent> {
    return this.http.request<Schemas.AgenticVirtualAgent>({
      ...options,
      method: "PATCH",
      path: "/api/v2/agentic/virtualagents/{virtualAgentId}",
      pathParams: { virtualAgentId: params.virtualAgentId },
      body: params.body,
    });
  }

  /**
   * Start the deletion of a virtualAgent.
   *
   * `DELETE /api/v2/agentic/virtualagents/{virtualAgentId}/jobs`
   * OAuth Scopes: agentic-virtualagents
   * Permissions (ALL): agentic:virtualAgentJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-agentic-virtualagents--virtualAgentId--jobs
   */
  async deleteAgenticVirtualagentJobs(params: VirtualAgents_deleteAgenticVirtualagentJobsParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentJob> {
    return this.http.request<Schemas.AgenticVirtualAgentJob>({
      ...options,
      method: "DELETE",
      path: "/api/v2/agentic/virtualagents/{virtualAgentId}/jobs",
      pathParams: { virtualAgentId: params.virtualAgentId },
    });
  }

  /**
   * Get a virtualAgent job.
   *
   * `GET /api/v2/agentic/virtualagents/{virtualAgentId}/jobs/{jobId}`
   * OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
   * Permissions (ALL): agentic:virtualAgentJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--jobs--jobId-
   */
  async getAgenticVirtualagentJob(params: VirtualAgents_getAgenticVirtualagentJobParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentJob> {
    return this.http.request<Schemas.AgenticVirtualAgentJob>({
      ...options,
      method: "GET",
      path: "/api/v2/agentic/virtualagents/{virtualAgentId}/jobs/{jobId}",
      pathParams: { virtualAgentId: params.virtualAgentId, jobId: params.jobId },
    });
  }

  /**
   * Create a virtual agent version.
   *
   * When validateOnly is true, the request is validated without creating a version.
   *
   * `POST /api/v2/agentic/virtualagents/{virtualAgentId}/versions`
   * OAuth Scopes: agentic-virtualagents
   * Permissions (ALL): agentic:virtualAgentVersion:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents--virtualAgentId--versions
   */
  async postAgenticVirtualagentVersions(params: VirtualAgents_postAgenticVirtualagentVersionsParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentVersion> {
    return this.http.request<Schemas.AgenticVirtualAgentVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/agentic/virtualagents/{virtualAgentId}/versions",
      pathParams: { virtualAgentId: params.virtualAgentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get a virtual agent version.
   *
   * `GET /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}`
   * OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
   * Permissions (ALL): agentic:virtualAgentVersion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId-
   */
  async getAgenticVirtualagentVersion(params: VirtualAgents_getAgenticVirtualagentVersionParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentVersion> {
    return this.http.request<Schemas.AgenticVirtualAgentVersion>({
      ...options,
      method: "GET",
      path: "/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}",
      pathParams: { virtualAgentId: params.virtualAgentId, versionId: params.versionId },
    });
  }

  /**
   * Update a virtual agent version.
   *
   * When validateOnly is true, the update is validated without saving the version.
   *
   * `PATCH /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}`
   * OAuth Scopes: agentic-virtualagents
   * Permissions (ALL): agentic:virtualAgentVersion:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId-
   */
  async patchAgenticVirtualagentVersion(params: VirtualAgents_patchAgenticVirtualagentVersionParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentVersion> {
    return this.http.request<Schemas.AgenticVirtualAgentVersion>({
      ...options,
      method: "PATCH",
      path: "/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}",
      pathParams: { virtualAgentId: params.virtualAgentId, versionId: params.versionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Start the publishing of a virtual agent version.
   *
   * `POST /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs`
   * OAuth Scopes: agentic-virtualagents
   * Permissions (ALL): agentic:virtualAgentVersionJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId--jobs
   */
  async postAgenticVirtualagentVersionJobs(params: VirtualAgents_postAgenticVirtualagentVersionJobsParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentVersionPublishJob> {
    return this.http.request<Schemas.AgenticVirtualAgentVersionPublishJob>({
      ...options,
      method: "POST",
      path: "/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs",
      pathParams: { virtualAgentId: params.virtualAgentId, versionId: params.versionId },
      body: params.body,
    });
  }

  /**
   * Get the status of the publishing job for this virtual agent version.
   *
   * `GET /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs/{jobId}`
   * OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
   * Permissions (ALL): agentic:virtualAgentVersionJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId--jobs--jobId-
   */
  async getAgenticVirtualagentVersionJob(params: VirtualAgents_getAgenticVirtualagentVersionJobParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentVersionJob> {
    return this.http.request<Schemas.AgenticVirtualAgentVersionJob>({
      ...options,
      method: "GET",
      path: "/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs/{jobId}",
      pathParams: { virtualAgentId: params.virtualAgentId, versionId: params.versionId, jobId: params.jobId },
    });
  }

}
