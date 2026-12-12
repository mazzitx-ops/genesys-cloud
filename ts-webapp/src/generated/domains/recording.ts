/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Recording (recording)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Recording_getConversationRecordingmetadataParams {
  /** Conversation ID */
  conversationId: string;
}

export interface Recording_getConversationRecordingmetadataRecordingIdParams {
  /** Conversation ID */
  conversationId: string;
  /** Recording ID */
  recordingId: string;
}

export interface Recording_getConversationRecordingsParams {
  /** Conversation ID */
  conversationId: string;
  query?: {
    /** The maximum number of milliseconds to wait for the recording to be ready. Must be a positive value. */
    maxWaitMs?: number;
    /** The desired media format. Valid values:WAV,WEBM,WAV_ULAW,OGG_VORBIS,OGG_OPUS,MP3,NONE. */
    formatId?: "WAV" | "WEBM" | "WAV_ULAW" | "OGG_VORBIS" | "OGG_OPUS" | "MP3" | "NONE";
    /** All acceptable media formats. Overrides formatId. Valid values:WAV,WEBM,WAV_ULAW,OGG_VORBIS,OGG_OPUS,MP3. */
    mediaFormats?: string[];
    /** The locale used for redacting sensitive information in requested files, as an ISO 639-1 code */
    locale?: string;
    /** Include applicable Secure Pause annotations from all audio recordings to all screen recordings */
    includePauseAnnotationsForScreenRecordings?: boolean;
  };
}

export interface Recording_getConversationRecordingParams {
  /** Conversation ID */
  conversationId: string;
  /** Recording ID */
  recordingId: string;
  query?: {
    /** The desired media format. Valid values:WAV,WEBM,WAV_ULAW,OGG_VORBIS,OGG_OPUS,MP3,NONE */
    formatId?: "WAV" | "WEBM" | "WAV_ULAW" | "OGG_VORBIS" | "OGG_OPUS" | "MP3" | "NONE";
    /** The desired media format when downloading an email recording. Valid values:EML,NONE */
    emailFormatId?: "EML" | "NONE";
    /** The desired media format when downloading a chat recording. Valid values:ZIP,NONE */
    chatFormatId?: "ZIP" | "NONE";
    /** The desired media format when downloading a message recording. Valid values:ZIP,NONE */
    messageFormatId?: "ZIP" | "NONE";
    /** requesting a download format of the recording. Valid values:true,false */
    download?: "true" | "false";
    /** the name of the downloaded fileName */
    fileName?: string;
    /** The locale for the requested file when downloading or for redacting sensitive information in requested files, as an ISO 639-1 code */
    locale?: string;
    /** All acceptable media formats. Overrides formatId. Valid values:WAV,WEBM,WAV_ULAW,OGG_VORBIS,OGG_OPUS,MP3 */
    mediaFormats?: string[];
  };
}

export interface Recording_putConversationRecordingParams {
  /** Conversation ID */
  conversationId: string;
  /** Recording ID */
  recordingId: string;
  /** recording */
  body: Schemas.Recording;
  query?: {
    /** Whether to clear the pending export for the recording */
    clearExport?: boolean;
  };
}

export interface Recording_getConversationRecordingAnnotationsParams {
  /** Conversation ID */
  conversationId: string;
  /** Recording ID */
  recordingId: string;
}

export interface Recording_postConversationRecordingAnnotationsParams {
  /** Conversation ID */
  conversationId: string;
  /** Recording ID */
  recordingId: string;
  /** annotation */
  body: Schemas.Annotation;
}

export interface Recording_getConversationRecordingAnnotationParams {
  /** Conversation ID */
  conversationId: string;
  /** Recording ID */
  recordingId: string;
  /** Annotation ID */
  annotationId: string;
}

export interface Recording_putConversationRecordingAnnotationParams {
  /** Conversation ID */
  conversationId: string;
  /** Recording ID */
  recordingId: string;
  /** Annotation ID */
  annotationId: string;
  /** annotation */
  body: Schemas.Annotation;
}

export interface Recording_deleteConversationRecordingAnnotationParams {
  /** Conversation ID */
  conversationId: string;
  /** Recording ID */
  recordingId: string;
  /** Annotation ID */
  annotationId: string;
}

export interface Recording_getOrphanrecordingsParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** Filter resulting orphans by whether the conversation is known. False returns all orphans for the organization, capped at 500 results. */
    hasConversation?: boolean;
    /** Filter resulting orphans based on their media type */
    media?: "Call" | "Screen";
  };
}

export interface Recording_getOrphanrecordingParams {
  /** Orphan ID */
  orphanId: string;
}

export interface Recording_putOrphanrecordingParams {
  /** Orphan ID */
  orphanId: string;
  body?: Schemas.OrphanUpdateRequest;
}

export interface Recording_deleteOrphanrecordingParams {
  /** Orphan ID */
  orphanId: string;
}

export interface Recording_getOrphanrecordingMediaParams {
  /** Orphan ID */
  orphanId: string;
  query?: {
    /** The desired media format. */
    formatId?: "WAV" | "WEBM" | "WAV_ULAW" | "OGG_VORBIS" | "OGG_OPUS" | "MP3" | "NONE";
    /** The desired media format when downloading an email recording. */
    emailFormatId?: "EML" | "NONE";
    /** The desired media format when downloading a chat recording. */
    chatFormatId?: "ZIP" | "NONE";
    /** The desired media format when downloading a message recording. */
    messageFormatId?: "ZIP" | "NONE";
    /** requesting a download format of the recording */
    download?: "true" | "false";
    /** the name of the downloaded fileName */
    fileName?: string;
    /** The locale for the requested file when downloading, as an ISO 639-1 code */
    locale?: string;
    /** All acceptable media formats. Overrides formatId. Valid values:WAV,WEBM,WAV_ULAW,OGG_VORBIS,OGG_OPUS,MP3 */
    mediaFormats?: string[];
  };
}

export interface Recording_postRecordingBatchrequestsParams {
  /** Job submission criteria */
  body: Schemas.BatchDownloadJobSubmission;
}

export interface Recording_getRecordingBatchrequestParams {
  /** jobId */
  jobId: string;
}

export interface Recording_getRecordingCrossplatformMediaretentionpoliciesParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** the policy name - used for filtering results in searches. */
    name?: string;
    /** checks to see if policy is enabled - use enabled = true or enabled = false */
    enabled?: boolean;
    /** provides a less verbose response of policy lists. */
    summary?: boolean;
    /** provides a way to fetch all policies with errors or policies that do not have errors */
    hasErrors?: boolean;
    /** provides a way to fetch all policies with any actions having deleteDays exceeding the provided value */
    deleteDaysThreshold?: number;
  };
}

export interface Recording_postRecordingCrossplatformMediaretentionpoliciesParams {
  /** Policy */
  body: Schemas.CrossPlatformPolicyCreate;
}

export interface Recording_deleteRecordingCrossplatformMediaretentionpoliciesParams {
  query: {
    ids: string;
  };
}

export interface Recording_getRecordingCrossplatformMediaretentionpolicyParams {
  /** Policy ID */
  policyId: string;
}

export interface Recording_putRecordingCrossplatformMediaretentionpolicyParams {
  /** Policy ID */
  policyId: string;
  /** Policy */
  body: Schemas.CrossPlatformPolicy;
}

export interface Recording_patchRecordingCrossplatformMediaretentionpolicyParams {
  /** Policy ID */
  policyId: string;
  /** Policy */
  body: Schemas.CrossPlatformPolicyUpdate;
}

export interface Recording_deleteRecordingCrossplatformMediaretentionpolicyParams {
  /** Policy ID */
  policyId: string;
}

export interface Recording_getRecordingJobsParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** Sort by */
    sortBy?: "userId" | "dateCreated";
    /** Filter by state */
    state?: "FULFILLED" | "PENDING" | "READY" | "PROCESSING" | "CANCELLED" | "FAILED";
    /** Show only my jobs */
    showOnlyMyJobs?: boolean;
    /** Job Type (Can be left empty for both) */
    jobType?: "ARCHIVE" | "DELETE" | "EXPORT";
    /** If false, cursor will be used to locate the page instead of pageNumber. It is recommended to set it to false for improved performance. */
    includeTotal?: boolean;
    /** Indicates where to resume query results (not required for first page) */
    cursor?: string;
  };
}

export interface Recording_postRecordingJobsParams {
  /** query */
  body: Schemas.RecordingJobsQuery;
}

export interface Recording_getRecordingJobParams {
  /** jobId */
  jobId: string;
}

export interface Recording_putRecordingJobParams {
  /** jobId */
  jobId: string;
  /** query */
  body: Schemas.ExecuteRecordingJobsQuery;
}

export interface Recording_deleteRecordingJobParams {
  /** jobId */
  jobId: string;
}

export interface Recording_getRecordingJobFailedrecordingsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Page size. Maximum is 100. */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
    /** If false, cursor will be used to locate the page instead of pageNumber. It is recommended to set it to false for improved performance. */
    includeTotal?: boolean;
    /** Indicates where to resume query results (not required for first page) */
    cursor?: string;
  };
}

export interface Recording_postRecordingKeyconfigurationsParams {
  /** Encryption Configuration */
  body: Schemas.RecordingEncryptionConfiguration;
}

export interface Recording_postRecordingKeyconfigurationsValidateParams {
  /** Encryption Configuration */
  body: Schemas.RecordingEncryptionConfiguration;
}

export interface Recording_getRecordingKeyconfigurationParams {
  /** Key Configurations Id */
  keyConfigurationId: string;
}

export interface Recording_putRecordingKeyconfigurationParams {
  /** Key Configurations Id */
  keyConfigurationId: string;
  /** Encryption key configuration metadata */
  body: Schemas.RecordingEncryptionConfiguration;
}

export interface Recording_postRecordingLocalkeysParams {
  /** Local Encryption body */
  body: Schemas.LocalEncryptionKeyRequest;
}

export interface Recording_getRecordingMediaretentionpoliciesParams {
  query?: {
    /** The total page size requested */
    pageSize?: number;
    /** The page number requested */
    pageNumber?: number;
    /** variable name requested to sort by */
    sortBy?: string;
    /** variable name requested by expand list */
    expand?: string[];
    /** next page token */
    nextPage?: string;
    /** Previous page token */
    previousPage?: string;
    /** the policy name - used for filtering results in searches. */
    name?: string;
    /** checks to see if policy is enabled - use enabled = true or enabled = false */
    enabled?: boolean;
    /** provides a less verbose response of policy lists. */
    summary?: boolean;
    /** provides a way to fetch all policies with errors or policies that do not have errors */
    hasErrors?: boolean;
    /** provides a way to fetch all policies with any actions having deleteDays exceeding the provided value */
    deleteDaysThreshold?: number;
  };
}

export interface Recording_postRecordingMediaretentionpoliciesParams {
  /** Policy */
  body: Schemas.PolicyCreate;
}

export interface Recording_deleteRecordingMediaretentionpoliciesParams {
  query: {
    ids: string;
  };
}

export interface Recording_getRecordingMediaretentionpolicyParams {
  /** Policy ID */
  policyId: string;
}

export interface Recording_putRecordingMediaretentionpolicyParams {
  /** Policy ID */
  policyId: string;
  /** Policy */
  body: Schemas.Policy;
}

export interface Recording_patchRecordingMediaretentionpolicyParams {
  /** Policy ID */
  policyId: string;
  /** Policy */
  body: Schemas.PolicyUpdate;
}

export interface Recording_deleteRecordingMediaretentionpolicyParams {
  /** Policy ID */
  policyId: string;
}

export interface Recording_getRecordingRecordingkeysParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Recording_putRecordingRecordingkeysRotationscheduleParams {
  /** KeyRotationSchedule */
  body: Schemas.KeyRotationSchedule;
}

export interface Recording_getRecordingSettingsParams {
  query?: {
    /** If no settings are found, a new one is created with default values */
    createDefault?: boolean;
  };
}

export interface Recording_putRecordingSettingsParams {
  /** Recording settings */
  body: Schemas.RecordingSettings;
}

export interface Recording_putRecordingSnippetsSettingsParams {
  /** Snippet recording settings */
  body: Schemas.SnippetRecordingSettings;
}

export interface Recording_postRecordingUploadsReportsParams {
  /** Report parameters */
  body: Schemas.RecordingUploadReportRequest;
}

export interface Recording_getRecordingUploadsReportParams {
  /** reportId */
  reportId: string;
}

export interface Recording_postRecordingsDeletionprotectionParams {
  /** conversationIds */
  body: Schemas.ConversationDeletionProtectionQuery;
}

export interface Recording_putRecordingsDeletionprotectionParams {
  body?: Schemas.ConversationDeletionProtectionQuery;
  query?: {
    /** Check for apply, uncheck for revoke (each action requires the respective permission) */
    protect?: boolean;
  };
}

export interface Recording_getRecordingsRetentionQueryParams {
  query: {
    /** Fetch retention data for recordings retained for more days than the provided value. */
    retentionThresholdDays: number;
    /** Indicates where to resume query results (not required for first page) */
    cursor?: string;
    /** Page size. Maximum is 500. */
    pageSize?: number;
  };
}

export interface Recording_postRecordingsScreensessionsAcknowledgeParams {
  /** AcknowledgeScreenRecordingRequest */
  body: Schemas.AcknowledgeScreenRecordingRequest;
}

export interface Recording_postRecordingsScreensessionsMetadataParams {
  /** ScreenRecordingMetaDataRequest */
  body: Schemas.ScreenRecordingMetaDataRequest;
}

/**
 * Recording API (59 operations).
 * Recordings, policies, annotations, orphans
 * @see https://developer.genesys.cloud/analyticsdatamanagement/recording/
 */
export class RecordingApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get recording metadata for a conversation. Does not return playable media nor system annotations. Bookmark annotations will be excluded if either recording:recording:view or recording:annotation:view permission is missing.
   *
   * `GET /api/v2/conversations/{conversationId}/recordingmetadata`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordingmetadata
   */
  async getConversationRecordingmetadata(params: Recording_getConversationRecordingmetadataParams, options?: RequestOptions): Promise<Schemas.RecordingMetadata[]> {
    return this.http.request<Schemas.RecordingMetadata[]>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/recordingmetadata",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Get metadata for a specific recording. Does not return playable media. Bookmark annotations will be excluded if either recording:recording:view or recording:annotation:view permission is missing.
   *
   * `GET /api/v2/conversations/{conversationId}/recordingmetadata/{recordingId}`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordingmetadata--recordingId-
   */
  async getConversationRecordingmetadataRecordingId(params: Recording_getConversationRecordingmetadataRecordingIdParams, options?: RequestOptions): Promise<Schemas.RecordingMetadata> {
    return this.http.request<Schemas.RecordingMetadata>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/recordingmetadata/{recordingId}",
      pathParams: { conversationId: params.conversationId, recordingId: params.recordingId },
    });
  }

  /**
   * Get all of a Conversation's Recordings.
   *
   * Bookmark annotations will be excluded if recording:annotation:view permission is missing. If the recording:recording:viewSensitiveData permission is missing and the organization has sensitive data redaction enabled, recordings with sensitive data will be redacted.
   *
   * `GET /api/v2/conversations/{conversationId}/recordings`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordings
   */
  async getConversationRecordings(params: Recording_getConversationRecordingsParams, options?: RequestOptions): Promise<Schemas.Recording[] | void> {
    return this.http.request<Schemas.Recording[] | void>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/recordings",
      pathParams: { conversationId: params.conversationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { mediaFormats: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Gets a specific recording.
   *
   * Bookmark annotations will be excluded if recording:annotation:view permission is missing. If the recording:recording:viewSensitiveData permission is missing and the organization has sensitive data redaction enabled, recordings with sensitive data will be redacted.
   *
   * `GET /api/v2/conversations/{conversationId}/recordings/{recordingId}`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordings--recordingId-
   */
  async getConversationRecording(params: Recording_getConversationRecordingParams, options?: RequestOptions): Promise<Schemas.Recording> {
    return this.http.request<Schemas.Recording>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/recordings/{recordingId}",
      pathParams: { conversationId: params.conversationId, recordingId: params.recordingId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { mediaFormats: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Updates the retention records on a recording.
   *
   * Currently supports updating and removing both archive and delete dates for eligible recordings. A request to change the archival date of an archived recording will result in a restoration of the recording until the new date set. Required permissions depend on the operation: view (recording, screenRecording, or snippetRecording) is always required; editRetention is required when updating retention dates except for restoration; restore is required when restoring an archived recording.
   *
   * `PUT /api/v2/conversations/{conversationId}/recordings/{recordingId}`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:recording:editRetention, recording:recording:restore, recording:recording:view, recording:screenRecording:editRetention, recording:screenRecording:restore, recording:screenRecording:view, recording:snippetRecording:editRetention, recording:snippetRecording:restore, recording:snippetRecording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--recordings--recordingId-
   */
  async putConversationRecording(params: Recording_putConversationRecordingParams, options?: RequestOptions): Promise<Schemas.Recording> {
    return this.http.request<Schemas.Recording>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/{conversationId}/recordings/{recordingId}",
      pathParams: { conversationId: params.conversationId, recordingId: params.recordingId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Get annotations for recording
   *
   * `GET /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:annotation:view, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordings--recordingId--annotations
   */
  async getConversationRecordingAnnotations(params: Recording_getConversationRecordingAnnotationsParams, options?: RequestOptions): Promise<Schemas.Annotation[]> {
    return this.http.request<Schemas.Annotation[]>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations",
      pathParams: { conversationId: params.conversationId, recordingId: params.recordingId },
    });
  }

  /**
   * Create annotation
   *
   * If the annotation does not exist on the recording, it is created. If it already exists, it is updated. The recording:annotation:add permission is required for creates, and recording:annotation:edit is required for updates.
   *
   * `POST /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:annotation:add, recording:annotation:edit, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--recordings--recordingId--annotations
   */
  async postConversationRecordingAnnotations(params: Recording_postConversationRecordingAnnotationsParams, options?: RequestOptions): Promise<Schemas.Annotation> {
    return this.http.request<Schemas.Annotation>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations",
      pathParams: { conversationId: params.conversationId, recordingId: params.recordingId },
      body: params.body,
    });
  }

  /**
   * Get annotation
   *
   * `GET /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:annotation:view, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordings--recordingId--annotations--annotationId-
   */
  async getConversationRecordingAnnotation(params: Recording_getConversationRecordingAnnotationParams, options?: RequestOptions): Promise<Schemas.Annotation> {
    return this.http.request<Schemas.Annotation>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}",
      pathParams: { conversationId: params.conversationId, recordingId: params.recordingId, annotationId: params.annotationId },
    });
  }

  /**
   * Update annotation
   *
   * If the annotation does not exist on the recording, it is created. If it already exists, it is updated. The recording:annotation:add permission is required for creates, and recording:annotation:edit is required for updates.
   *
   * `PUT /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:annotation:add, recording:annotation:edit, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--recordings--recordingId--annotations--annotationId-
   */
  async putConversationRecordingAnnotation(params: Recording_putConversationRecordingAnnotationParams, options?: RequestOptions): Promise<Schemas.Annotation> {
    return this.http.request<Schemas.Annotation>({
      ...options,
      method: "PUT",
      path: "/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}",
      pathParams: { conversationId: params.conversationId, recordingId: params.recordingId, annotationId: params.annotationId },
      body: params.body,
    });
  }

  /**
   * Delete annotation
   *
   * `DELETE /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:annotation:delete, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--recordings--recordingId--annotations--annotationId-
   */
  async deleteConversationRecordingAnnotation(params: Recording_deleteConversationRecordingAnnotationParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}",
      pathParams: { conversationId: params.conversationId, recordingId: params.recordingId, annotationId: params.annotationId },
    });
  }

  /**
   * Gets all orphan recordings. When querying without 'hasConversation = true', the results are capped at 500 orphan recordings
   *
   * `GET /api/v2/orphanrecordings`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): recording:orphan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orphanrecordings
   */
  async getOrphanrecordings(params: Recording_getOrphanrecordingsParams = {}, options?: RequestOptions): Promise<Schemas.OrphanRecordingListing> {
    return this.http.request<Schemas.OrphanRecordingListing>({
      ...options,
      method: "GET",
      path: "/api/v2/orphanrecordings",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Gets a single orphan recording
   *
   * `GET /api/v2/orphanrecordings/{orphanId}`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): recording:orphan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orphanrecordings--orphanId-
   */
  async getOrphanrecording(params: Recording_getOrphanrecordingParams, options?: RequestOptions): Promise<Schemas.OrphanRecording> {
    return this.http.request<Schemas.OrphanRecording>({
      ...options,
      method: "GET",
      path: "/api/v2/orphanrecordings/{orphanId}",
      pathParams: { orphanId: params.orphanId },
    });
  }

  /**
   * Updates an orphan recording to a regular recording with retention values
   *
   * If this operation is successful the orphan will no longer exist. It will be replaced by the resulting recording in the response. This replacement recording is accessible by the normal Recording api.
   *
   * `PUT /api/v2/orphanrecordings/{orphanId}`
   * OAuth Scopes: quality
   * Permissions (ANY): recording:orphan:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orphanrecordings--orphanId-
   */
  async putOrphanrecording(params: Recording_putOrphanrecordingParams, options?: RequestOptions): Promise<Schemas.Recording> {
    return this.http.request<Schemas.Recording>({
      ...options,
      method: "PUT",
      path: "/api/v2/orphanrecordings/{orphanId}",
      pathParams: { orphanId: params.orphanId },
      body: params.body,
    });
  }

  /**
   * Deletes a single orphan recording
   *
   * `DELETE /api/v2/orphanrecordings/{orphanId}`
   * OAuth Scopes: quality
   * Permissions (ANY): recording:orphan:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orphanrecordings--orphanId-
   */
  async deleteOrphanrecording(params: Recording_deleteOrphanrecordingParams, options?: RequestOptions): Promise<Schemas.OrphanRecording> {
    return this.http.request<Schemas.OrphanRecording>({
      ...options,
      method: "DELETE",
      path: "/api/v2/orphanrecordings/{orphanId}",
      pathParams: { orphanId: params.orphanId },
    });
  }

  /**
   * Gets the media of a single orphan recording
   *
   * A 202 response means the orphaned media is currently transcoding and will be available shortly.A 200 response denotes the transcoded orphan media is available now and is contained in the response body.
   *
   * `GET /api/v2/orphanrecordings/{orphanId}/media`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): recording:orphan:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orphanrecordings--orphanId--media
   */
  async getOrphanrecordingMedia(params: Recording_getOrphanrecordingMediaParams, options?: RequestOptions): Promise<Schemas.Recording | void> {
    return this.http.request<Schemas.Recording | void>({
      ...options,
      method: "GET",
      path: "/api/v2/orphanrecordings/{orphanId}/media",
      pathParams: { orphanId: params.orphanId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { mediaFormats: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Submit a batch download request for recordings. Recordings in response will be in their original format/codec - configured in the Trunk configuration. If the recording:recording:viewSensitiveData permission is missing and the organization has sensitive data redaction enabled, recordings with sensitive data will be excluded from the batch download.
   *
   * `POST /api/v2/recording/batchrequests`
   * OAuth Scopes: quality, quality:readonly
   * Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-batchrequests
   */
  async postRecordingBatchrequests(params: Recording_postRecordingBatchrequestsParams, options?: RequestOptions): Promise<Schemas.BatchDownloadJobSubmissionResult> {
    return this.http.request<Schemas.BatchDownloadJobSubmissionResult>({
      ...options,
      method: "POST",
      path: "/api/v2/recording/batchrequests",
      body: params.body,
    });
  }

  /**
   * Get the status and results for a batch request job, only the user that submitted the job may retrieve results. Each result may contain either a URL to a recording or an error; additionally, a recording could be associated with multiple results.
   *
   * `GET /api/v2/recording/batchrequests/{jobId}`
   * OAuth Scopes: quality, quality:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-batchrequests--jobId-
   */
  async getRecordingBatchrequest(params: Recording_getRecordingBatchrequestParams, options?: RequestOptions): Promise<Schemas.BatchDownloadJobStatusResult> {
    return this.http.request<Schemas.BatchDownloadJobStatusResult>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/batchrequests/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Gets media retention policy list with query options to filter on name and enabled.
   *
   * for a less verbose response, add summary=true to this endpoint
   *
   * `GET /api/v2/recording/crossplatform/mediaretentionpolicies`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:crossPlatformRetentionPolicy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-crossplatform-mediaretentionpolicies
   */
  async getRecordingCrossplatformMediaretentionpolicies(params: Recording_getRecordingCrossplatformMediaretentionpoliciesParams = {}, options?: RequestOptions): Promise<Schemas.PolicyEntityListing> {
    return this.http.request<Schemas.PolicyEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/crossplatform/mediaretentionpolicies",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create media retention policy
   *
   * Policy does not work retroactively
   *
   * `POST /api/v2/recording/crossplatform/mediaretentionpolicies`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:crossPlatformRetentionPolicy:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-crossplatform-mediaretentionpolicies
   */
  async postRecordingCrossplatformMediaretentionpolicies(params: Recording_postRecordingCrossplatformMediaretentionpoliciesParams, options?: RequestOptions): Promise<Schemas.CrossPlatformPolicy> {
    return this.http.request<Schemas.CrossPlatformPolicy>({
      ...options,
      method: "POST",
      path: "/api/v2/recording/crossplatform/mediaretentionpolicies",
      body: params.body,
    });
  }

  /**
   * Delete media retention policies
   *
   * Bulk delete of media retention policies, this will only delete the polices that match the ids specified in the query param.
   *
   * `DELETE /api/v2/recording/crossplatform/mediaretentionpolicies`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:crossPlatformRetentionPolicy:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-crossplatform-mediaretentionpolicies
   */
  async deleteRecordingCrossplatformMediaretentionpolicies(params: Recording_deleteRecordingCrossplatformMediaretentionpoliciesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/recording/crossplatform/mediaretentionpolicies",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a media retention policy
   *
   * `GET /api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:crossPlatformRetentionPolicy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-crossplatform-mediaretentionpolicies--policyId-
   */
  async getRecordingCrossplatformMediaretentionpolicy(params: Recording_getRecordingCrossplatformMediaretentionpolicyParams, options?: RequestOptions): Promise<Schemas.CrossPlatformPolicy> {
    return this.http.request<Schemas.CrossPlatformPolicy>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}",
      pathParams: { policyId: params.policyId },
    });
  }

  /**
   * Update a media retention policy
   *
   * Policy does not work retroactively
   *
   * `PUT /api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:crossPlatformRetentionPolicy:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-crossplatform-mediaretentionpolicies--policyId-
   */
  async putRecordingCrossplatformMediaretentionpolicy(params: Recording_putRecordingCrossplatformMediaretentionpolicyParams, options?: RequestOptions): Promise<Schemas.CrossPlatformPolicy> {
    return this.http.request<Schemas.CrossPlatformPolicy>({
      ...options,
      method: "PUT",
      path: "/api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}",
      pathParams: { policyId: params.policyId },
      body: params.body,
    });
  }

  /**
   * Patch a media retention policy
   *
   * `PATCH /api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:crossPlatformRetentionPolicy:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-recording-crossplatform-mediaretentionpolicies--policyId-
   */
  async patchRecordingCrossplatformMediaretentionpolicy(params: Recording_patchRecordingCrossplatformMediaretentionpolicyParams, options?: RequestOptions): Promise<Schemas.CrossPlatformPolicy> {
    return this.http.request<Schemas.CrossPlatformPolicy>({
      ...options,
      method: "PATCH",
      path: "/api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}",
      pathParams: { policyId: params.policyId },
      body: params.body,
    });
  }

  /**
   * Delete a media retention policy
   *
   * `DELETE /api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:crossPlatformRetentionPolicy:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-crossplatform-mediaretentionpolicies--policyId-
   */
  async deleteRecordingCrossplatformMediaretentionpolicy(params: Recording_deleteRecordingCrossplatformMediaretentionpolicyParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}",
      pathParams: { policyId: params.policyId },
    });
  }

  /**
   * Get the status of all jobs within the user's organization
   *
   * `GET /api/v2/recording/jobs`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ALL): recording:job:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-jobs
   */
  async getRecordingJobs(params: Recording_getRecordingJobsParams = {}, options?: RequestOptions): Promise<Schemas.RecordingJobEntityListing> {
    return this.http.request<Schemas.RecordingJobEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/jobs",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a recording bulk job.
   *
   * Each organization can run up to a maximum of two concurrent jobs that are either in pending or processing state. Furthermore, the recording:recording:viewSensitiveData permission is required to access recordings with PCI DSS and/or PII data when redaction is enabled for their organization. If the requester does not have that permission and includeRecordingsWithSensitiveData is set to true, then their request will be rejected. It is recommended to query over smaller time periods so your request does not time out.
   *
   * `POST /api/v2/recording/jobs`
   * OAuth Scopes: recordings
   * Permissions (ALL): recording:job:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-jobs
   */
  async postRecordingJobs(params: Recording_postRecordingJobsParams, options?: RequestOptions): Promise<Schemas.RecordingJob> {
    return this.http.request<Schemas.RecordingJob>({
      ...options,
      method: "POST",
      path: "/api/v2/recording/jobs",
      body: params.body,
    });
  }

  /**
   * Get the status of the job associated with the job id.
   *
   * `GET /api/v2/recording/jobs/{jobId}`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ALL): recording:job:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-jobs--jobId-
   */
  async getRecordingJob(params: Recording_getRecordingJobParams, options?: RequestOptions): Promise<Schemas.RecordingJob> {
    return this.http.request<Schemas.RecordingJob>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Execute the recording bulk job.
   *
   * Each organization can run up to a maximum of two concurrent jobs that are either in pending or processing state. A job must be executed by the same user whom originally created the job.  In addition, the user must have permission to update the recording's retention.
   *
   * `PUT /api/v2/recording/jobs/{jobId}`
   * OAuth Scopes: recordings
   * Permissions (ALL): recording:job:edit, recording:recording:editRetention, recording:screenRecording:editRetention, recording:snippetRecording:editRetention
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-jobs--jobId-
   */
  async putRecordingJob(params: Recording_putRecordingJobParams, options?: RequestOptions): Promise<Schemas.RecordingJob> {
    return this.http.request<Schemas.RecordingJob>({
      ...options,
      method: "PUT",
      path: "/api/v2/recording/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
      body: params.body,
    });
  }

  /**
   * Delete the recording bulk job
   *
   * `DELETE /api/v2/recording/jobs/{jobId}`
   * OAuth Scopes: recordings
   * Permissions (ALL): recording:job:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-jobs--jobId-
   */
  async deleteRecordingJob(params: Recording_deleteRecordingJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/recording/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get IDs of recordings that the bulk job failed for
   *
   * `GET /api/v2/recording/jobs/{jobId}/failedrecordings`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ALL): recording:job:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-jobs--jobId--failedrecordings
   */
  async getRecordingJobFailedrecordings(params: Recording_getRecordingJobFailedrecordingsParams, options?: RequestOptions): Promise<Schemas.FailedRecordingEntityListing> {
    return this.http.request<Schemas.FailedRecordingEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/jobs/{jobId}/failedrecordings",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a list of key configurations data
   *
   * `GET /api/v2/recording/keyconfigurations`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:encryptionKey:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-keyconfigurations
   */
  async getRecordingKeyconfigurations(options?: RequestOptions): Promise<Schemas.RecordingEncryptionConfigurationListing> {
    return this.http.request<Schemas.RecordingEncryptionConfigurationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/keyconfigurations",
    });
  }

  /**
   * Setup configurations for encryption key creation
   *
   * `POST /api/v2/recording/keyconfigurations`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:encryptionKey:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-keyconfigurations
   */
  async postRecordingKeyconfigurations(params: Recording_postRecordingKeyconfigurationsParams, options?: RequestOptions): Promise<Schemas.RecordingEncryptionConfiguration> {
    return this.http.request<Schemas.RecordingEncryptionConfiguration>({
      ...options,
      method: "POST",
      path: "/api/v2/recording/keyconfigurations",
      body: params.body,
    });
  }

  /**
   * Validate encryption key configurations without saving it
   *
   * `POST /api/v2/recording/keyconfigurations/validate`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:encryptionKey:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-keyconfigurations-validate
   */
  async postRecordingKeyconfigurationsValidate(params: Recording_postRecordingKeyconfigurationsValidateParams, options?: RequestOptions): Promise<Schemas.RecordingEncryptionConfiguration> {
    return this.http.request<Schemas.RecordingEncryptionConfiguration>({
      ...options,
      method: "POST",
      path: "/api/v2/recording/keyconfigurations/validate",
      body: params.body,
    });
  }

  /**
   * Get the encryption key configurations
   *
   * `GET /api/v2/recording/keyconfigurations/{keyConfigurationId}`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:encryptionKey:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-keyconfigurations--keyConfigurationId-
   */
  async getRecordingKeyconfiguration(params: Recording_getRecordingKeyconfigurationParams, options?: RequestOptions): Promise<Schemas.RecordingEncryptionConfiguration> {
    return this.http.request<Schemas.RecordingEncryptionConfiguration>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/keyconfigurations/{keyConfigurationId}",
      pathParams: { keyConfigurationId: params.keyConfigurationId },
    });
  }

  /**
   * Update the encryption key configurations
   *
   * `PUT /api/v2/recording/keyconfigurations/{keyConfigurationId}`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:encryptionKey:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-keyconfigurations--keyConfigurationId-
   */
  async putRecordingKeyconfiguration(params: Recording_putRecordingKeyconfigurationParams, options?: RequestOptions): Promise<Schemas.RecordingEncryptionConfiguration> {
    return this.http.request<Schemas.RecordingEncryptionConfiguration>({
      ...options,
      method: "PUT",
      path: "/api/v2/recording/keyconfigurations/{keyConfigurationId}",
      pathParams: { keyConfigurationId: params.keyConfigurationId },
      body: params.body,
    });
  }

  /**
   * create a local key management recording key
   *
   * `POST /api/v2/recording/localkeys`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:encryptionKey:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-localkeys
   */
  async postRecordingLocalkeys(params: Recording_postRecordingLocalkeysParams, options?: RequestOptions): Promise<Schemas.EncryptionKey> {
    return this.http.request<Schemas.EncryptionKey>({
      ...options,
      method: "POST",
      path: "/api/v2/recording/localkeys",
      body: params.body,
    });
  }

  /**
   * Gets media retention policy list with query options to filter on name and enabled.
   *
   * for a less verbose response, add summary=true to this endpoint
   *
   * `GET /api/v2/recording/mediaretentionpolicies`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:retentionPolicy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-mediaretentionpolicies
   */
  async getRecordingMediaretentionpolicies(params: Recording_getRecordingMediaretentionpoliciesParams = {}, options?: RequestOptions): Promise<Schemas.PolicyEntityListing> {
    return this.http.request<Schemas.PolicyEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/mediaretentionpolicies",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create media retention policy
   *
   * Policy does not work retroactively
   *
   * `POST /api/v2/recording/mediaretentionpolicies`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:retentionPolicy:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-mediaretentionpolicies
   */
  async postRecordingMediaretentionpolicies(params: Recording_postRecordingMediaretentionpoliciesParams, options?: RequestOptions): Promise<Schemas.Policy> {
    return this.http.request<Schemas.Policy>({
      ...options,
      method: "POST",
      path: "/api/v2/recording/mediaretentionpolicies",
      body: params.body,
    });
  }

  /**
   * Delete media retention policies
   *
   * Bulk delete of media retention policies, this will only delete the polices that match the ids specified in the query param.
   *
   * `DELETE /api/v2/recording/mediaretentionpolicies`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:retentionPolicy:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-mediaretentionpolicies
   */
  async deleteRecordingMediaretentionpolicies(params: Recording_deleteRecordingMediaretentionpoliciesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/recording/mediaretentionpolicies",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a media retention policy
   *
   * `GET /api/v2/recording/mediaretentionpolicies/{policyId}`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:retentionPolicy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-mediaretentionpolicies--policyId-
   */
  async getRecordingMediaretentionpolicy(params: Recording_getRecordingMediaretentionpolicyParams, options?: RequestOptions): Promise<Schemas.Policy> {
    return this.http.request<Schemas.Policy>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/mediaretentionpolicies/{policyId}",
      pathParams: { policyId: params.policyId },
    });
  }

  /**
   * Update a media retention policy
   *
   * Policy does not work retroactively. In the conditions.forUsers section, each user object can include the 'id' field containing the user's unique identifier. Example: [{"id":"<userId>"}].
   *
   * `PUT /api/v2/recording/mediaretentionpolicies/{policyId}`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:retentionPolicy:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-mediaretentionpolicies--policyId-
   */
  async putRecordingMediaretentionpolicy(params: Recording_putRecordingMediaretentionpolicyParams, options?: RequestOptions): Promise<Schemas.Policy> {
    return this.http.request<Schemas.Policy>({
      ...options,
      method: "PUT",
      path: "/api/v2/recording/mediaretentionpolicies/{policyId}",
      pathParams: { policyId: params.policyId },
      body: params.body,
    });
  }

  /**
   * Patch a media retention policy
   *
   * `PATCH /api/v2/recording/mediaretentionpolicies/{policyId}`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:retentionPolicy:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-recording-mediaretentionpolicies--policyId-
   */
  async patchRecordingMediaretentionpolicy(params: Recording_patchRecordingMediaretentionpolicyParams, options?: RequestOptions): Promise<Schemas.Policy> {
    return this.http.request<Schemas.Policy>({
      ...options,
      method: "PATCH",
      path: "/api/v2/recording/mediaretentionpolicies/{policyId}",
      pathParams: { policyId: params.policyId },
      body: params.body,
    });
  }

  /**
   * Delete a media retention policy
   *
   * `DELETE /api/v2/recording/mediaretentionpolicies/{policyId}`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:retentionPolicy:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-mediaretentionpolicies--policyId-
   */
  async deleteRecordingMediaretentionpolicy(params: Recording_deleteRecordingMediaretentionpolicyParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/recording/mediaretentionpolicies/{policyId}",
      pathParams: { policyId: params.policyId },
    });
  }

  /**
   * Get encryption key list
   *
   * `GET /api/v2/recording/recordingkeys`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:encryptionKey:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-recordingkeys
   */
  async getRecordingRecordingkeys(params: Recording_getRecordingRecordingkeysParams = {}, options?: RequestOptions): Promise<Schemas.EncryptionKeyEntityListing> {
    return this.http.request<Schemas.EncryptionKeyEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/recordingkeys",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create encryption key
   *
   * `POST /api/v2/recording/recordingkeys`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:encryptionKey:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-recordingkeys
   */
  async postRecordingRecordingkeys(options?: RequestOptions): Promise<Schemas.EncryptionKey> {
    return this.http.request<Schemas.EncryptionKey>({
      ...options,
      method: "POST",
      path: "/api/v2/recording/recordingkeys",
    });
  }

  /**
   * Get key rotation schedule
   *
   * `GET /api/v2/recording/recordingkeys/rotationschedule`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:encryptionKey:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-recordingkeys-rotationschedule
   */
  async getRecordingRecordingkeysRotationschedule(options?: RequestOptions): Promise<Schemas.KeyRotationSchedule> {
    return this.http.request<Schemas.KeyRotationSchedule>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/recordingkeys/rotationschedule",
    });
  }

  /**
   * Update key rotation schedule
   *
   * `PUT /api/v2/recording/recordingkeys/rotationschedule`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:encryptionKey:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-recordingkeys-rotationschedule
   */
  async putRecordingRecordingkeysRotationschedule(params: Recording_putRecordingRecordingkeysRotationscheduleParams, options?: RequestOptions): Promise<Schemas.KeyRotationSchedule> {
    return this.http.request<Schemas.KeyRotationSchedule>({
      ...options,
      method: "PUT",
      path: "/api/v2/recording/recordingkeys/rotationschedule",
      body: params.body,
    });
  }

  /**
   * Get the Recording Settings for the Organization
   *
   * `GET /api/v2/recording/settings`
   * OAuth Scopes: recordings, recordings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-settings
   */
  async getRecordingSettings(params: Recording_getRecordingSettingsParams = {}, options?: RequestOptions): Promise<Schemas.RecordingSettings> {
    return this.http.request<Schemas.RecordingSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/settings",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update the Recording Settings for the Organization
   *
   * `PUT /api/v2/recording/settings`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:settings:editConferenceRecording, recording:settings:editHierarchyAccessControl, recording:settings:editRegionalStorage, recording:settings:editScreenRecordings, recording:settings:editUrlExpiration
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-settings
   */
  async putRecordingSettings(params: Recording_putRecordingSettingsParams, options?: RequestOptions): Promise<Schemas.RecordingSettings> {
    return this.http.request<Schemas.RecordingSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/recording/settings",
      body: params.body,
    });
  }

  /**
   * Get the Snippet Recording Settings for the Organization
   *
   * `GET /api/v2/recording/snippets/settings`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ALL): recording:snippetRecordingSettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-snippets-settings
   */
  async getRecordingSnippetsSettings(options?: RequestOptions): Promise<Schemas.SnippetRecordingSettings> {
    return this.http.request<Schemas.SnippetRecordingSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/snippets/settings",
    });
  }

  /**
   * Update the Snippet Recording Settings for the Organization
   *
   * `PUT /api/v2/recording/snippets/settings`
   * OAuth Scopes: recordings
   * Permissions (ALL): recording:snippetRecordingSettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-snippets-settings
   */
  async putRecordingSnippetsSettings(params: Recording_putRecordingSnippetsSettingsParams, options?: RequestOptions): Promise<Schemas.SnippetRecordingSettings> {
    return this.http.request<Schemas.SnippetRecordingSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/recording/snippets/settings",
      body: params.body,
    });
  }

  /**
   * Creates a recording upload status report
   *
   * `POST /api/v2/recording/uploads/reports`
   * OAuth Scopes: recordings
   * Permissions (ALL): recording:uploadReport:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-uploads-reports
   */
  async postRecordingUploadsReports(params: Recording_postRecordingUploadsReportsParams, options?: RequestOptions): Promise<Schemas.RecordingUploadReport> {
    return this.http.request<Schemas.RecordingUploadReport>({
      ...options,
      method: "POST",
      path: "/api/v2/recording/uploads/reports",
      body: params.body,
    });
  }

  /**
   * Get the status of a recording upload status report
   *
   * `GET /api/v2/recording/uploads/reports/{reportId}`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ALL): recording:uploadReport:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-uploads-reports--reportId-
   */
  async getRecordingUploadsReport(params: Recording_getRecordingUploadsReportParams, options?: RequestOptions): Promise<Schemas.RecordingUploadReport> {
    return this.http.request<Schemas.RecordingUploadReport>({
      ...options,
      method: "GET",
      path: "/api/v2/recording/uploads/reports/{reportId}",
      pathParams: { reportId: params.reportId },
    });
  }

  /**
   * Get a list of conversations with protected recordings
   *
   * `POST /api/v2/recordings/deletionprotection`
   * OAuth Scopes: recordings, recordings:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recordings-deletionprotection
   */
  async postRecordingsDeletionprotection(params: Recording_postRecordingsDeletionprotectionParams, options?: RequestOptions): Promise<Schemas.AddressableEntityRef[]> {
    return this.http.request<Schemas.AddressableEntityRef[]>({
      ...options,
      method: "POST",
      path: "/api/v2/recordings/deletionprotection",
      body: params.body,
    });
  }

  /**
   * Apply or revoke recording protection for conversations
   *
   * `PUT /api/v2/recordings/deletionprotection`
   * OAuth Scopes: recordings
   * Permissions (ANY): recording:deletionProtection:apply, recording:deletionProtection:revoke
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recordings-deletionprotection
   */
  async putRecordingsDeletionprotection(params: Recording_putRecordingsDeletionprotectionParams = {}, options?: RequestOptions): Promise<Schemas.ManageDeleteProtectionResult | void> {
    return this.http.request<Schemas.ManageDeleteProtectionResult | void>({
      ...options,
      method: "PUT",
      path: "/api/v2/recordings/deletionprotection",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Query for recording retention data
   *
   * `GET /api/v2/recordings/retention/query`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:recording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recordings-retention-query
   */
  async getRecordingsRetentionQuery(params: Recording_getRecordingsRetentionQueryParams, options?: RequestOptions): Promise<Schemas.RecordingRetentionCursorEntityListing> {
    return this.http.request<Schemas.RecordingRetentionCursorEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/recordings/retention/query",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Acknowledge a screen recording.
   *
   * `POST /api/v2/recordings/screensessions/acknowledge`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recordings-screensessions-acknowledge
   */
  async postRecordingsScreensessionsAcknowledge(params: Recording_postRecordingsScreensessionsAcknowledgeParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/recordings/screensessions/acknowledge",
      body: params.body,
    });
  }

  /**
   * Retrieves an object containing the total number of concurrent active screen recordings
   *
   * `GET /api/v2/recordings/screensessions/details`
   * OAuth Scopes: recordings, recordings:readonly
   * Permissions (ANY): recording:screenRecording:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recordings-screensessions-details
   */
  async getRecordingsScreensessionsDetails(options?: RequestOptions): Promise<Schemas.ScreenRecordingActiveSessions> {
    return this.http.request<Schemas.ScreenRecordingActiveSessions>({
      ...options,
      method: "GET",
      path: "/api/v2/recordings/screensessions/details",
    });
  }

  /**
   * Provide meta-data a screen recording.
   *
   * `POST /api/v2/recordings/screensessions/metadata`
   * OAuth Scopes: conversations
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recordings-screensessions-metadata
   */
  async postRecordingsScreensessionsMetadata(params: Recording_postRecordingsScreensessionsMetadataParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/recordings/screensessions/metadata",
      body: params.body,
    });
  }

}
