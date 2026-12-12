/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Uploads (uploads)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Uploads_postGamificationContestsUploadsPrizeimagesParams {
  /** query */
  body: Schemas.GamificationContestPrizeImageUploadUrlRequest;
}

export interface Uploads_postGuidesUploadsParams {
  /** query */
  body: Schemas.UploadUrlRequest;
}

export interface Uploads_postIntegrationsActionDraftFunctionUploadParams {
  /** actionId */
  actionId: string;
  /** Input used to request URL upload. */
  body: Schemas.FunctionUploadRequest;
}

export interface Uploads_postKnowledgeDocumentuploadsParams {
  /** query */
  body: Schemas.UploadUrlRequest;
}

export interface Uploads_postKnowledgeKnowledgebaseUploadsUrlsJobsParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** uploadRequest */
  body: Schemas.CreateUploadSourceUrlJobRequest;
}

export interface Uploads_getKnowledgeKnowledgebaseUploadsUrlsJobParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Upload job ID */
  jobId: string;
}

export interface Uploads_postLanguageunderstandingMinerUploadsParams {
  /** Miner ID */
  minerId: string;
  /** query */
  body: Schemas.Empty;
}

export interface Uploads_postUploadsLearningCoverartParams {
  /** query */
  body: Schemas.LearningCoverArtUploadUrlRequest;
}

export interface Uploads_postUploadsPublicassetsImagesParams {
  /** query */
  body: Schemas.UploadUrlRequest;
}

export interface Uploads_postUploadsRecordingsParams {
  /** query */
  body: Schemas.UploadUrlRequest;
}

export interface Uploads_postUploadsWorkforcemanagementHistoricaldataCsvParams {
  /** query */
  body: Schemas.UploadUrlRequest;
}

/**
 * Uploads API (11 operations).
 * Presigned url generator for uploading files
 * @see https://developer.genesys.cloud/analyticsdatamanagement/uploads/uploads-apis
 */
export class UploadsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Generates pre-signed URL to upload a prize image for gamification contests
   *
   * `POST /api/v2/gamification/contests/uploads/prizeimages`
   * OAuth Scopes: gamification
   * Permissions (ALL): gamification:contestPrizeImage:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-contests-uploads-prizeimages
   */
  async postGamificationContestsUploadsPrizeimages(params: Uploads_postGamificationContestsUploadsPrizeimagesParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/gamification/contests/uploads/prizeimages",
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
  async postGuidesUploads(params: Uploads_postGuidesUploadsParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/guides/uploads",
      body: params.body,
    });
  }

  /**
   * Create upload presigned URL for draft function package file.
   *
   * `POST /api/v2/integrations/actions/{actionId}/draft/function/upload`
   * OAuth Scopes: upload
   * Permissions (ANY): integrations:actionFunction:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft-function-upload
   */
  async postIntegrationsActionDraftFunctionUpload(params: Uploads_postIntegrationsActionDraftFunctionUploadParams, options?: RequestOptions): Promise<Schemas.FunctionUploadResponse> {
    return this.http.request<Schemas.FunctionUploadResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/integrations/actions/{actionId}/draft/function/upload",
      pathParams: { actionId: params.actionId },
      body: params.body,
    });
  }

  /**
   * Creates a presigned URL for uploading a knowledge import file with a set of documents
   *
   * `POST /api/v2/knowledge/documentuploads`
   * OAuth Scopes: upload
   * Permissions (ALL): knowledge:document:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-documentuploads
   */
  async postKnowledgeDocumentuploads(params: Uploads_postKnowledgeDocumentuploadsParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/documentuploads",
      body: params.body,
    });
  }

  /**
   * Create content upload from URL job
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:uploadSourceUrlJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--uploads-urls-jobs
   */
  async postKnowledgeKnowledgebaseUploadsUrlsJobs(params: Uploads_postKnowledgeKnowledgebaseUploadsUrlsJobsParams, options?: RequestOptions): Promise<Schemas.CreateUploadSourceUrlJobResponse> {
    return this.http.request<Schemas.CreateUploadSourceUrlJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Get content upload from URL job status
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs/{jobId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:uploadSourceUrlJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--uploads-urls-jobs--jobId-
   */
  async getKnowledgeKnowledgebaseUploadsUrlsJob(params: Uploads_getKnowledgeKnowledgebaseUploadsUrlsJobParams, options?: RequestOptions): Promise<Schemas.GetUploadSourceUrlJobStatusResponse> {
    return this.http.request<Schemas.GetUploadSourceUrlJobStatusResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs/{jobId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, jobId: params.jobId },
    });
  }

  /**
   * Creates a presigned URL for uploading a chat corpus which will be used for mining by intent miner
   *
   * `POST /api/v2/languageunderstanding/miners/{minerId}/uploads`
   * OAuth Scopes: upload
   * Permissions (ALL): languageUnderstanding:miner:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-miners--minerId--uploads
   */
  async postLanguageunderstandingMinerUploads(params: Uploads_postLanguageunderstandingMinerUploadsParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/miners/{minerId}/uploads",
      pathParams: { minerId: params.minerId },
      body: params.body,
    });
  }

  /**
   * Generates pre-signed URL to upload cover art for learning modules
   *
   * `POST /api/v2/uploads/learning/coverart`
   * OAuth Scopes: upload
   * Permissions (ALL): learning:coverart:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-uploads-learning-coverart
   */
  async postUploadsLearningCoverart(params: Uploads_postUploadsLearningCoverartParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/uploads/learning/coverart",
      body: params.body,
    });
  }

  /**
   * Creates presigned url for uploading a public asset image
   *
   * `POST /api/v2/uploads/publicassets/images`
   * OAuth Scopes: upload
   * Permissions (ALL): uploads:publicasset:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-uploads-publicassets-images
   */
  async postUploadsPublicassetsImages(params: Uploads_postUploadsPublicassetsImagesParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/uploads/publicassets/images",
      body: params.body,
    });
  }

  /**
   * Creates presigned url for uploading a recording file
   *
   * `POST /api/v2/uploads/recordings`
   * OAuth Scopes: upload
   * Permissions (ALL): recording:recording:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-uploads-recordings
   */
  async postUploadsRecordings(params: Uploads_postUploadsRecordingsParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/uploads/recordings",
      body: params.body,
    });
  }

  /**
   * Creates presigned url for uploading WFM historical data file. Requires data in csv format.
   *
   * `POST /api/v2/uploads/workforcemanagement/historicaldata/csv`
   * OAuth Scopes: upload
   * Permissions (ALL): wfm:historicalData:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-uploads-workforcemanagement-historicaldata-csv
   */
  async postUploadsWorkforcemanagementHistoricaldataCsv(params: Uploads_postUploadsWorkforcemanagementHistoricaldataCsvParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/uploads/workforcemanagement/historicaldata/csv",
      body: params.body,
    });
  }

}
