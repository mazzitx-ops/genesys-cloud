/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: AI Studio (ai-studio)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface AiStudio_getAgenticVirtualagentsParams {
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

export interface AiStudio_postAgenticVirtualagentsParams {
  body: Schemas.CreateAgenticVirtualAgent;
}

export interface AiStudio_getAgenticVirtualagentParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
}

export interface AiStudio_patchAgenticVirtualagentParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  body: Schemas.UpdateAgenticVirtualAgent;
}

export interface AiStudio_deleteAgenticVirtualagentJobsParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
}

export interface AiStudio_getAgenticVirtualagentJobParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  /** jobId */
  jobId: string;
}

export interface AiStudio_postAgenticVirtualagentVersionsParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  body: Schemas.CreateAgenticVirtualAgentVersion;
  query?: {
    /** Validate the request without creating the version. */
    validateOnly?: boolean;
  };
}

export interface AiStudio_getAgenticVirtualagentVersionParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  /** Version ID */
  versionId: string;
}

export interface AiStudio_patchAgenticVirtualagentVersionParams {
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

export interface AiStudio_postAgenticVirtualagentVersionJobsParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  /** Version ID */
  versionId: string;
  body: Schemas.AgenticVirtualAgentVersionPublishJobRequest;
}

export interface AiStudio_getAgenticVirtualagentVersionJobParams {
  /** Virtual Agent ID */
  virtualAgentId: string;
  /** Version ID */
  versionId: string;
  /** jobId */
  jobId: string;
}

export interface AiStudio_getConversationsAllSummariesSettingsParams {
  query?: {
    /** Page number. */
    pageNumber?: number;
    /** Page size. The maximum page size is 100. */
    pageSize?: number;
    /** Filter by partially matching name - case insensitive. */
    name?: string;
    /** Sort Order. Default value desc. */
    sortOrder?: "asc" | "desc";
    /** Sort by. Default value dateModified. */
    sortBy?: "dateModified" | "name" | "interactionType";
  };
}

export interface AiStudio_postConversationsEmailsSummariesPreviewParams {
  body: Schemas.EmailSummarySettingWithTranscript;
}

export interface AiStudio_getConversationsEmailsSummariesSettingsParams {
  query?: {
    /** Page number. */
    pageNumber?: number;
    /** Page size. The maximum page size is 100. */
    pageSize?: number;
    /** Filter by partially matching name - case insensitive. */
    name?: string;
    /** Sort Order. Default value desc. */
    sortOrder?: "asc" | "desc";
    /** Filter by matching language - case insensitive. */
    language?: string;
    /** Sort by. Default value dateModified. */
    sortBy?: "dateModified" | "name";
  };
}

export interface AiStudio_postConversationsEmailsSummariesSettingsParams {
  body: Schemas.EmailSummarySetting;
}

export interface AiStudio_getConversationsEmailsSummariesSettingParams {
  /** Summary setting id */
  summarySettingId: string;
}

export interface AiStudio_putConversationsEmailsSummariesSettingParams {
  /** Summary setting id */
  summarySettingId: string;
  body: Schemas.EmailSummarySetting;
}

export interface AiStudio_deleteConversationsEmailsSummariesSettingParams {
  /** Summary setting id */
  summarySettingId: string;
}

export interface AiStudio_postConversationsSummariesPreviewParams {
  body: Schemas.SummarySettingWithTranscript;
}

export interface AiStudio_getConversationsSummariesSettingsParams {
  query?: {
    /** Page number. */
    pageNumber?: number;
    /** Page size. The maximum page size is 100. */
    pageSize?: number;
    /** Filter by partially matching name - case insensitive. */
    name?: string;
    /** Sort Order. Default value desc. */
    sortOrder?: "asc" | "desc";
    /** Filter by matching language - case insensitive. */
    language?: string;
    /** Sort by. Default value dateModified. */
    sortBy?: "dateModified" | "name";
  };
}

export interface AiStudio_postConversationsSummariesSettingsParams {
  body: Schemas.SummarySetting;
}

export interface AiStudio_getConversationsSummariesSettingParams {
  /** Summary setting id */
  summarySettingId: string;
}

export interface AiStudio_putConversationsSummariesSettingParams {
  /** Summary setting id */
  summarySettingId: string;
  body: Schemas.SummarySetting;
}

export interface AiStudio_deleteConversationsSummariesSettingParams {
  /** Summary setting id */
  summarySettingId: string;
}

export interface AiStudio_getGuidesParams {
  query?: {
    /** Filter by matching name - case insensitive. */
    name?: string;
    /** Filter by name contains - case insensitive. */
    nameContains?: string;
    /** Filter by status. */
    status?: "Published" | "Draft";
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

export interface AiStudio_postGuidesParams {
  body: Schemas.CreateGuide;
}

export interface AiStudio_postGuidesJobsParams {
  body: Schemas.GenerateGuideContentRequest;
}

export interface AiStudio_getGuidesJobParams {
  /** jobId */
  jobId: string;
}

export interface AiStudio_postGuidesTranscriptsDiscoveryParams {
  body: Schemas.DiscoveryRequest;
}

export interface AiStudio_getGuidesTranscriptsDiscoverySnapshotIdParams {
  /** Snapshot ID */
  snapshotId: string;
}

export interface AiStudio_getGuidesTranscriptsSnapshotGenerateParams {
  /** Snapshot ID */
  snapshotId: string;
  query: {
    /** RFC name */
    rfcName: string;
  };
}

export interface AiStudio_postGuidesTranscriptsSnapshotGenerateParams {
  /** Snapshot ID */
  snapshotId: string;
  body: Schemas.GenerateEntryRequest;
}

export interface AiStudio_postGuidesUploadsParams {
  /** query */
  body: Schemas.UploadUrlRequest;
}

export interface AiStudio_getGuideParams {
  /** Guide ID */
  guideId: string;
}

export interface AiStudio_patchGuideParams {
  /** Guide ID */
  guideId: string;
  body: Schemas.UpdateGuide;
}

export interface AiStudio_deleteGuideJobsParams {
  /** Guide ID */
  guideId: string;
}

export interface AiStudio_getGuideJobParams {
  /** Guide ID */
  guideId: string;
  /** jobId */
  jobId: string;
}

export interface AiStudio_postGuideSessionTurnsParams {
  /** Guide ID */
  guideId: string;
  /** Guide Session ID */
  guideSessionId: string;
  body: Schemas.GuideSessionTurnRequest;
}

export interface AiStudio_postGuideVersionsParams {
  /** Guide ID */
  guideId: string;
  body?: Schemas.CreateGuideVersion;
}

export interface AiStudio_getGuideVersionParams {
  /** Guide ID */
  guideId: string;
  /** Version ID */
  versionId: string;
}

export interface AiStudio_patchGuideVersionParams {
  /** Guide ID */
  guideId: string;
  /** Version ID */
  versionId: string;
  body: Schemas.UpdateGuideVersion;
}

export interface AiStudio_postGuideVersionJobsParams {
  /** Guide ID */
  guideId: string;
  /** Version ID */
  versionId: string;
  body: Schemas.GuideVersionPublishJobRequest;
}

export interface AiStudio_getGuideVersionJobParams {
  /** Guide ID */
  guideId: string;
  /** Version ID */
  versionId: string;
  /** jobId */
  jobId: string;
}

/**
 * AI Studio API (43 operations).
 * Manage AI Studio configuration
 */
export class AiStudioApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get all virtual agents.
   *
   * `GET /api/v2/agentic/virtualagents`
   * OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
   * Permissions (ALL): agentic:virtualAgent:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents
   */
  async getAgenticVirtualagents(params: AiStudio_getAgenticVirtualagentsParams = {}, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentEntityListing> {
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
  async postAgenticVirtualagents(params: AiStudio_postAgenticVirtualagentsParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgent> {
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
  async getAgenticVirtualagent(params: AiStudio_getAgenticVirtualagentParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgent> {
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
  async patchAgenticVirtualagent(params: AiStudio_patchAgenticVirtualagentParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgent> {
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
  async deleteAgenticVirtualagentJobs(params: AiStudio_deleteAgenticVirtualagentJobsParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentJob> {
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
  async getAgenticVirtualagentJob(params: AiStudio_getAgenticVirtualagentJobParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentJob> {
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
  async postAgenticVirtualagentVersions(params: AiStudio_postAgenticVirtualagentVersionsParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentVersion> {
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
  async getAgenticVirtualagentVersion(params: AiStudio_getAgenticVirtualagentVersionParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentVersion> {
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
  async patchAgenticVirtualagentVersion(params: AiStudio_patchAgenticVirtualagentVersionParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentVersion> {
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
  async postAgenticVirtualagentVersionJobs(params: AiStudio_postAgenticVirtualagentVersionJobsParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentVersionPublishJob> {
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
  async getAgenticVirtualagentVersionJob(params: AiStudio_getAgenticVirtualagentVersionJobParams, options?: RequestOptions): Promise<Schemas.AgenticVirtualAgentVersionJob> {
    return this.http.request<Schemas.AgenticVirtualAgentVersionJob>({
      ...options,
      method: "GET",
      path: "/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs/{jobId}",
      pathParams: { virtualAgentId: params.virtualAgentId, versionId: params.versionId, jobId: params.jobId },
    });
  }

  /**
   * Get all email and live summary settings.
   *
   * `GET /api/v2/conversations/all/summaries/settings`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:summaryConfig:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-all-summaries-settings
   */
  async getConversationsAllSummariesSettings(params: AiStudio_getConversationsAllSummariesSettingsParams = {}, options?: RequestOptions): Promise<Schemas.SummarySettingsList> {
    return this.http.request<Schemas.SummarySettingsList>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/all/summaries/settings",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Trigger summary preview event generation.
   *
   * `POST /api/v2/conversations/emails/summaries/preview`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:summaryPreview:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails-summaries-preview
   */
  async postConversationsEmailsSummariesPreview(params: AiStudio_postConversationsEmailsSummariesPreviewParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails/summaries/preview",
      body: params.body,
    });
  }

  /**
   * Get all email summary settings.
   *
   * `GET /api/v2/conversations/emails/summaries/settings`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:summaryConfig:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails-summaries-settings
   */
  async getConversationsEmailsSummariesSettings(params: AiStudio_getConversationsEmailsSummariesSettingsParams = {}, options?: RequestOptions): Promise<Schemas.EmailSummarySettingEntityListing> {
    return this.http.request<Schemas.EmailSummarySettingEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/emails/summaries/settings",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an email summary setting.
   *
   * `POST /api/v2/conversations/emails/summaries/settings`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:summaryConfig:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails-summaries-settings
   */
  async postConversationsEmailsSummariesSettings(params: AiStudio_postConversationsEmailsSummariesSettingsParams, options?: RequestOptions): Promise<Schemas.EmailSummarySetting> {
    return this.http.request<Schemas.EmailSummarySetting>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/emails/summaries/settings",
      body: params.body,
    });
  }

  /**
   * Retrieve an email summary setting.
   *
   * `GET /api/v2/conversations/emails/summaries/settings/{summarySettingId}`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:summaryConfig:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails-summaries-settings--summarySettingId-
   */
  async getConversationsEmailsSummariesSetting(params: AiStudio_getConversationsEmailsSummariesSettingParams, options?: RequestOptions): Promise<Schemas.EmailSummarySetting> {
    return this.http.request<Schemas.EmailSummarySetting>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/emails/summaries/settings/{summarySettingId}",
      pathParams: { summarySettingId: params.summarySettingId },
    });
  }

  /**
   * Update an email summary setting.
   *
   * `PUT /api/v2/conversations/emails/summaries/settings/{summarySettingId}`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:summaryConfig:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-emails-summaries-settings--summarySettingId-
   */
  async putConversationsEmailsSummariesSetting(params: AiStudio_putConversationsEmailsSummariesSettingParams, options?: RequestOptions): Promise<Schemas.EmailSummarySetting> {
    return this.http.request<Schemas.EmailSummarySetting>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/emails/summaries/settings/{summarySettingId}",
      pathParams: { summarySettingId: params.summarySettingId },
      body: params.body,
    });
  }

  /**
   * Delete an email summary setting.
   *
   * `DELETE /api/v2/conversations/emails/summaries/settings/{summarySettingId}`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:summaryConfig:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-emails-summaries-settings--summarySettingId-
   */
  async deleteConversationsEmailsSummariesSetting(params: AiStudio_deleteConversationsEmailsSummariesSettingParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/emails/summaries/settings/{summarySettingId}",
      pathParams: { summarySettingId: params.summarySettingId },
    });
  }

  /**
   * Trigger summary preview event generation.
   *
   * `POST /api/v2/conversations/summaries/preview`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:summaryPreview:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-summaries-preview
   */
  async postConversationsSummariesPreview(params: AiStudio_postConversationsSummariesPreviewParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/summaries/preview",
      body: params.body,
    });
  }

  /**
   * Get all summary settings.
   *
   * `GET /api/v2/conversations/summaries/settings`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:summaryConfig:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-summaries-settings
   */
  async getConversationsSummariesSettings(params: AiStudio_getConversationsSummariesSettingsParams = {}, options?: RequestOptions): Promise<Schemas.SummarySettingEntityListing> {
    return this.http.request<Schemas.SummarySettingEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/summaries/settings",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a summary setting.
   *
   * `POST /api/v2/conversations/summaries/settings`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:summaryConfig:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-summaries-settings
   */
  async postConversationsSummariesSettings(params: AiStudio_postConversationsSummariesSettingsParams, options?: RequestOptions): Promise<Schemas.SummarySetting> {
    return this.http.request<Schemas.SummarySetting>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/summaries/settings",
      body: params.body,
    });
  }

  /**
   * Receive a summary setting.
   *
   * `GET /api/v2/conversations/summaries/settings/{summarySettingId}`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:summaryConfig:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-summaries-settings--summarySettingId-
   */
  async getConversationsSummariesSetting(params: AiStudio_getConversationsSummariesSettingParams, options?: RequestOptions): Promise<Schemas.SummarySetting> {
    return this.http.request<Schemas.SummarySetting>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/summaries/settings/{summarySettingId}",
      pathParams: { summarySettingId: params.summarySettingId },
    });
  }

  /**
   * Update a summary setting.
   *
   * `PUT /api/v2/conversations/summaries/settings/{summarySettingId}`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:summaryConfig:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-summaries-settings--summarySettingId-
   */
  async putConversationsSummariesSetting(params: AiStudio_putConversationsSummariesSettingParams, options?: RequestOptions): Promise<Schemas.SummarySetting> {
    return this.http.request<Schemas.SummarySetting>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/summaries/settings/{summarySettingId}",
      pathParams: { summarySettingId: params.summarySettingId },
      body: params.body,
    });
  }

  /**
   * Delete a summary setting.
   *
   * `DELETE /api/v2/conversations/summaries/settings/{summarySettingId}`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:summaryConfig:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-summaries-settings--summarySettingId-
   */
  async deleteConversationsSummariesSetting(params: AiStudio_deleteConversationsSummariesSettingParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/summaries/settings/{summarySettingId}",
      pathParams: { summarySettingId: params.summarySettingId },
    });
  }

  /**
   * Get all guides.
   *
   * `GET /api/v2/guides`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:guide:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides
   */
  async getGuides(params: AiStudio_getGuidesParams = {}, options?: RequestOptions): Promise<Schemas.GuideEntityListing> {
    return this.http.request<Schemas.GuideEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/guides",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a guide.
   *
   * `POST /api/v2/guides`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:guide:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides
   */
  async postGuides(params: AiStudio_postGuidesParams, options?: RequestOptions): Promise<Schemas.Guide> {
    return this.http.request<Schemas.Guide>({
      ...options,
      method: "POST",
      path: "/api/v2/guides",
      body: params.body,
    });
  }

  /**
   * Start a guide content generation job.
   *
   * `POST /api/v2/guides/jobs`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:guideJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides-jobs
   */
  async postGuidesJobs(params: AiStudio_postGuidesJobsParams, options?: RequestOptions): Promise<Schemas.GuideContentGenerationJob> {
    return this.http.request<Schemas.GuideContentGenerationJob>({
      ...options,
      method: "POST",
      path: "/api/v2/guides/jobs",
      body: params.body,
    });
  }

  /**
   * Get the status of the guide content generation job.
   *
   * `GET /api/v2/guides/jobs/{jobId}`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:guideJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides-jobs--jobId-
   */
  async getGuidesJob(params: AiStudio_getGuidesJobParams, options?: RequestOptions): Promise<Schemas.GuideContentGenerationJob> {
    return this.http.request<Schemas.GuideContentGenerationJob>({
      ...options,
      method: "GET",
      path: "/api/v2/guides/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Create a discovery job.
   *
   * `POST /api/v2/guides/transcripts/discovery`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:guideJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides-transcripts-discovery
   */
  async postGuidesTranscriptsDiscovery(params: AiStudio_postGuidesTranscriptsDiscoveryParams, options?: RequestOptions): Promise<Schemas.DiscoveryResponse> {
    return this.http.request<Schemas.DiscoveryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/guides/transcripts/discovery",
      body: params.body,
    });
  }

  /**
   * Get the status of a discovery snapshot.
   *
   * `GET /api/v2/guides/transcripts/discovery/{snapshotId}`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:guideJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides-transcripts-discovery--snapshotId-
   */
  async getGuidesTranscriptsDiscoverySnapshotId(params: AiStudio_getGuidesTranscriptsDiscoverySnapshotIdParams, options?: RequestOptions): Promise<Schemas.GetDiscoveryResponse> {
    return this.http.request<Schemas.GetDiscoveryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/guides/transcripts/discovery/{snapshotId}",
      pathParams: { snapshotId: params.snapshotId },
    });
  }

  /**
   * Get the status of a guide generation job.
   *
   * `GET /api/v2/guides/transcripts/snapshots/{snapshotId}/generate`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:guideJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides-transcripts-snapshots--snapshotId--generate
   */
  async getGuidesTranscriptsSnapshotGenerate(params: AiStudio_getGuidesTranscriptsSnapshotGenerateParams, options?: RequestOptions): Promise<Schemas.GetGenerationResponse> {
    return this.http.request<Schemas.GetGenerationResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/guides/transcripts/snapshots/{snapshotId}/generate",
      pathParams: { snapshotId: params.snapshotId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a guide generation job.
   *
   * `POST /api/v2/guides/transcripts/snapshots/{snapshotId}/generate`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:guideJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides-transcripts-snapshots--snapshotId--generate
   */
  async postGuidesTranscriptsSnapshotGenerate(params: AiStudio_postGuidesTranscriptsSnapshotGenerateParams, options?: RequestOptions): Promise<Schemas.GenerateEntryResponse> {
    return this.http.request<Schemas.GenerateEntryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/guides/transcripts/snapshots/{snapshotId}/generate",
      pathParams: { snapshotId: params.snapshotId },
      body: params.body,
    });
  }

  /**
   * Generate presigned URL for uploading a file content to generate guide
   *
   * `POST /api/v2/guides/uploads`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:guide:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides-uploads
   */
  async postGuidesUploads(params: AiStudio_postGuidesUploadsParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/guides/uploads",
      body: params.body,
    });
  }

  /**
   * Get guide.
   *
   * `GET /api/v2/guides/{guideId}`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:guide:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides--guideId-
   */
  async getGuide(params: AiStudio_getGuideParams, options?: RequestOptions): Promise<Schemas.Guide> {
    return this.http.request<Schemas.Guide>({
      ...options,
      method: "GET",
      path: "/api/v2/guides/{guideId}",
      pathParams: { guideId: params.guideId },
    });
  }

  /**
   * Update a guide.
   *
   * `PATCH /api/v2/guides/{guideId}`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:guide:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-guides--guideId-
   */
  async patchGuide(params: AiStudio_patchGuideParams, options?: RequestOptions): Promise<Schemas.Guide> {
    return this.http.request<Schemas.Guide>({
      ...options,
      method: "PATCH",
      path: "/api/v2/guides/{guideId}",
      pathParams: { guideId: params.guideId },
      body: params.body,
    });
  }

  /**
   * Start the deletion of a guide.
   *
   * `DELETE /api/v2/guides/{guideId}/jobs`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:guideJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-guides--guideId--jobs
   */
  async deleteGuideJobs(params: AiStudio_deleteGuideJobsParams, options?: RequestOptions): Promise<Schemas.GuideJob> {
    return this.http.request<Schemas.GuideJob>({
      ...options,
      method: "DELETE",
      path: "/api/v2/guides/{guideId}/jobs",
      pathParams: { guideId: params.guideId },
    });
  }

  /**
   * Get the specified guide deletion job.
   *
   * `GET /api/v2/guides/{guideId}/jobs/{jobId}`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:guideJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides--guideId--jobs--jobId-
   */
  async getGuideJob(params: AiStudio_getGuideJobParams, options?: RequestOptions): Promise<Schemas.GuideJob> {
    return this.http.request<Schemas.GuideJob>({
      ...options,
      method: "GET",
      path: "/api/v2/guides/{guideId}/jobs/{jobId}",
      pathParams: { guideId: params.guideId, jobId: params.jobId },
    });
  }

  /**
   * Add a turn to a guide session.
   *
   * Creates a new turn in the specified guide session with the provided request data. If the session ID doesn't exist, a new session will be created automatically.
   *
   * `POST /api/v2/guides/{guideId}/sessions/{guideSessionId}/turns`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:guideSessionTurn:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides--guideId--sessions--guideSessionId--turns
   */
  async postGuideSessionTurns(params: AiStudio_postGuideSessionTurnsParams, options?: RequestOptions): Promise<Schemas.GuideSessionTurnResponse> {
    return this.http.request<Schemas.GuideSessionTurnResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/guides/{guideId}/sessions/{guideSessionId}/turns",
      pathParams: { guideId: params.guideId, guideSessionId: params.guideSessionId },
      body: params.body,
    });
  }

  /**
   * Create a guide version.
   *
   * `POST /api/v2/guides/{guideId}/versions`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:guideVersion:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides--guideId--versions
   */
  async postGuideVersions(params: AiStudio_postGuideVersionsParams, options?: RequestOptions): Promise<Schemas.GuideVersion> {
    return this.http.request<Schemas.GuideVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/guides/{guideId}/versions",
      pathParams: { guideId: params.guideId },
      body: params.body,
    });
  }

  /**
   * Get a guide version.
   *
   * `GET /api/v2/guides/{guideId}/versions/{versionId}`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:guideVersion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides--guideId--versions--versionId-
   */
  async getGuideVersion(params: AiStudio_getGuideVersionParams, options?: RequestOptions): Promise<Schemas.GuideVersion> {
    return this.http.request<Schemas.GuideVersion>({
      ...options,
      method: "GET",
      path: "/api/v2/guides/{guideId}/versions/{versionId}",
      pathParams: { guideId: params.guideId, versionId: params.versionId },
    });
  }

  /**
   * Update a guide version.
   *
   * `PATCH /api/v2/guides/{guideId}/versions/{versionId}`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:guideVersion:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-guides--guideId--versions--versionId-
   */
  async patchGuideVersion(params: AiStudio_patchGuideVersionParams, options?: RequestOptions): Promise<Schemas.GuideVersion> {
    return this.http.request<Schemas.GuideVersion>({
      ...options,
      method: "PATCH",
      path: "/api/v2/guides/{guideId}/versions/{versionId}",
      pathParams: { guideId: params.guideId, versionId: params.versionId },
      body: params.body,
    });
  }

  /**
   * Start the publishing of a guide version.
   *
   * `POST /api/v2/guides/{guideId}/versions/{versionId}/jobs`
   * OAuth Scopes: ai-studio
   * Permissions (ALL): aiStudio:guideVersionJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides--guideId--versions--versionId--jobs
   */
  async postGuideVersionJobs(params: AiStudio_postGuideVersionJobsParams, options?: RequestOptions): Promise<Schemas.GuideVersionPublishJob> {
    return this.http.request<Schemas.GuideVersionPublishJob>({
      ...options,
      method: "POST",
      path: "/api/v2/guides/{guideId}/versions/{versionId}/jobs",
      pathParams: { guideId: params.guideId, versionId: params.versionId },
      body: params.body,
    });
  }

  /**
   * Get the status of the publishing job for this guide version.
   *
   * `GET /api/v2/guides/{guideId}/versions/{versionId}/jobs/{jobId}`
   * OAuth Scopes: ai-studio, ai-studio:readonly
   * Permissions (ALL): aiStudio:guideVersionJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides--guideId--versions--versionId--jobs--jobId-
   */
  async getGuideVersionJob(params: AiStudio_getGuideVersionJobParams, options?: RequestOptions): Promise<Schemas.GuideVersionPublishJob> {
    return this.http.request<Schemas.GuideVersionPublishJob>({
      ...options,
      method: "GET",
      path: "/api/v2/guides/{guideId}/versions/{versionId}/jobs/{jobId}",
      pathParams: { guideId: params.guideId, versionId: params.versionId, jobId: params.jobId },
    });
  }

}
