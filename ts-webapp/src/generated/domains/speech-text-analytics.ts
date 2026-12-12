/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Speech & Text Analytics (speech-text-analytics)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface SpeechTextAnalytics_getSpeechandtextanalyticsCategoriesParams {
  query?: {
    /** The page size for the listing. The max that will be returned is 25. */
    pageSize?: number;
    /** The page number for the listing */
    pageNumber?: number;
    /** The category name filter applied to the listing */
    name?: string;
    /** The sort order for the listing */
    sortOrder?: "asc" | "desc";
    /** The field to sort by for the listing */
    sortBy?: "name" | "description";
    /** Comma separated Category IDs to filter by. Cannot be used with other filters. Maximum of 25 IDs allowed. */
    ids?: string[];
  };
}

export interface SpeechTextAnalytics_postSpeechandtextanalyticsCategoriesParams {
  /** The category to create */
  body: Schemas.CategoryRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsCategoryParams {
  /** The id of the category */
  categoryId: string;
}

export interface SpeechTextAnalytics_putSpeechandtextanalyticsCategoryParams {
  /** The id of the category */
  categoryId: string;
  /** The updated category */
  body: Schemas.CategoryRequest;
}

export interface SpeechTextAnalytics_deleteSpeechandtextanalyticsCategoryParams {
  /** The id of the category */
  categoryId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsConversationParams {
  /** Conversation Id */
  conversationId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsConversationCategoriesParams {
  /** The id of the conversation */
  conversationId: string;
  query?: {
    /** The page size for the listing. The max that will be returned is 50. */
    pageSize?: number;
    /** The page number for the listing */
    pageNumber?: number;
  };
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsConversationCommunicationTranscriptoutlineParams {
  /** The ID of the conversation */
  conversationId: string;
  /** The ID of the communication */
  communicationId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsConversationCommunicationTranscripturlParams {
  /** Conversation ID */
  conversationId: string;
  /** Communication ID */
  communicationId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsConversationCommunicationTranscripturlsParams {
  /** Conversation ID */
  conversationId: string;
  /** Communication ID */
  communicationId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsConversationSentimentsParams {
  /** The conversation ID of the sentiment data */
  conversationId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsConversationSummariesParams {
  /** The conversation ID of the summaries */
  conversationId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsDictionaryfeedbackParams {
  query?: {
    /** The key for filter the listing by dialect, dialect format is {language}-{country} where language follows ISO 639-1 standard and country follows ISO 3166-1 alpha 2 standard */
    dialect?: string;
    /** Filter by transcription engine, If not provided, all transcription engines will be considered */
    transcriptionEngine?: "Genesys" | "GenesysExtended";
    /** The key for listing the next page */
    nextPage?: string;
    /** The page size for the listing. Default is 500 per page. Note: organizations may store up to 1000 dictionary terms per dialect; use nextPage to paginate beyond the first page when listing a full dialect vocabulary. */
    pageSize?: number;
  };
}

export interface SpeechTextAnalytics_postSpeechandtextanalyticsDictionaryfeedbackParams {
  /** The DictionaryFeedback to create */
  body: Schemas.DictionaryFeedback;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsDictionaryfeedbackDictionaryFeedbackIdParams {
  /** The Id of the Dictionary Feedback */
  dictionaryFeedbackId: string;
}

export interface SpeechTextAnalytics_putSpeechandtextanalyticsDictionaryfeedbackDictionaryFeedbackIdParams {
  /** The Id of the Dictionary Feedback */
  dictionaryFeedbackId: string;
  body?: Schemas.DictionaryFeedback;
}

export interface SpeechTextAnalytics_deleteSpeechandtextanalyticsDictionaryfeedbackDictionaryFeedbackIdParams {
  /** The Id of the Dictionary Feedback */
  dictionaryFeedbackId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramsParams {
  query?: {
    /** The key for listing the next page */
    nextPage?: string;
    /** The page size for the listing */
    pageSize?: number;
    /** Program state. Defaults to Latest */
    state?: "Latest" | "Published";
    /** Case insensitive partial name to filter by */
    name?: string;
    /** Comma separated Program IDs to filter by. Cannot be used with pagination params. Maximum of 50 IDs allowed. */
    ids?: string[];
    /** Sort results by. Defaults to name */
    sortBy?: "name";
    /** Sort order. Defaults to asc */
    sortOrder?: "asc" | "desc";
  };
}

export interface SpeechTextAnalytics_postSpeechandtextanalyticsProgramsParams {
  /** The program to create */
  body: Schemas.ProgramRequest;
}

export interface SpeechTextAnalytics_postSpeechandtextanalyticsProgramsGeneralJobsParams {
  /** The general programs job to create */
  body: Schemas.GeneralProgramJobRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramsGeneralJobParams {
  /** The id of the publish programs job */
  jobId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramsMappingsParams {
  query?: {
    /** The key for listing the next page */
    nextPage?: string;
    /** The page size for the listing */
    pageSize?: number;
  };
}

export interface SpeechTextAnalytics_postSpeechandtextanalyticsProgramsPublishjobsParams {
  /** The publish programs job to create */
  body: Schemas.ProgramJobRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramsPublishjobParams {
  /** The id of the publish programs job */
  jobId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramsSettingsInsightsParams {
  query?: {
    /** The page size for the listing. The max that will be returned is 100. */
    pageSize?: number;
    /** The page number for the listing */
    pageNumber?: number;
    /** Comma separated Program IDs to filter by. Maximum of 50 IDs allowed. */
    programIds?: string[];
  };
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramsSettingsProcessingParams {
  query?: {
    /** The page size for the listing. The max that will be returned is 100. */
    pageSize?: number;
    /** The page number for the listing */
    pageNumber?: number;
    /** Comma separated Program IDs to filter by. Maximum of 50 IDs allowed. */
    programIds?: string[];
  };
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramsTopiclinksJobParams {
  /** The id of the program-topic links job */
  jobId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramsUnpublishedParams {
  query?: {
    /** The key for listing the next page */
    nextPage?: string;
    /** The page size for the listing */
    pageSize?: number;
  };
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramParams {
  /** The id of the program */
  programId: string;
}

export interface SpeechTextAnalytics_putSpeechandtextanalyticsProgramParams {
  /** The id of the program */
  programId: string;
  /** The program to update */
  body: Schemas.ProgramRequest;
}

export interface SpeechTextAnalytics_deleteSpeechandtextanalyticsProgramParams {
  /** The id of the program */
  programId: string;
  query?: {
    /** Indicates whether the program is forced to be deleted or not. Required when the program to delete is the default program. */
    forceDelete?: "true" | "false";
  };
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramMappingsParams {
  /** The id of the program */
  programId: string;
}

export interface SpeechTextAnalytics_putSpeechandtextanalyticsProgramMappingsParams {
  /** The id of the program */
  programId: string;
  /** The program to set mappings for */
  body: Schemas.ProgramMappingsRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramSettingsInsightsParams {
  /** The id of the program */
  programId: string;
}

export interface SpeechTextAnalytics_putSpeechandtextanalyticsProgramSettingsInsightsParams {
  /** The id of the program */
  programId: string;
  /** Program AI Insights setting */
  body: Schemas.InsightsSettingsRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramSettingsProcessingParams {
  /** The id of the program */
  programId: string;
}

export interface SpeechTextAnalytics_patchSpeechandtextanalyticsProgramSettingsProcessingParams {
  /** The id of the program */
  programId: string;
  /** Program processing settings */
  body: Schemas.ProcessingSettingsRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsProgramTranscriptionenginesParams {
  /** The id of the program */
  programId: string;
}

export interface SpeechTextAnalytics_putSpeechandtextanalyticsProgramTranscriptionenginesParams {
  /** The id of the program */
  programId: string;
  /** Program transcription engine setting */
  body: Schemas.TranscriptionEnginesRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsReprocessingJobsParams {
  query?: {
    /** The page size for the listing. The max that will be returned is 100. Default is 25. */
    pageSize?: number;
    /** The page number for the listing. Defaults to 1. */
    pageNumber?: number;
    /** Results are sorted by dateCreated. Please choose the sort order. The default is descending (desc). */
    sortOrder?: "asc" | "desc";
    /** Case insensitive partial name to filter by. */
    name?: string;
  };
}

export interface SpeechTextAnalytics_postSpeechandtextanalyticsReprocessingJobsParams {
  /** The ReprocessJob to create */
  body: Schemas.CreateReprocessJobRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsReprocessingJobParams {
  /** The Id of the Reprocessing job */
  jobId: string;
}

export interface SpeechTextAnalytics_deleteSpeechandtextanalyticsReprocessingJobParams {
  /** The Id of the Reprocessing job */
  jobId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsReprocessingJobInteractionsParams {
  /** The Id of the Reprocessing job */
  jobId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsSentimentfeedbackParams {
  query?: {
    /** The key for filter the listing by dialect, dialect format is {language}-{country} where language follows ISO 639-1 standard and country follows ISO 3166-1 alpha 2 standard */
    dialect?: string;
  };
}

export interface SpeechTextAnalytics_postSpeechandtextanalyticsSentimentfeedbackParams {
  /** The SentimentFeedback to create */
  body: Schemas.SentimentFeedback;
}

export interface SpeechTextAnalytics_deleteSpeechandtextanalyticsSentimentfeedbackSentimentFeedbackIdParams {
  /** The Id of the SentimentFeedback */
  sentimentFeedbackId: string;
}

export interface SpeechTextAnalytics_putSpeechandtextanalyticsSettingsParams {
  /** Speech And Text Analytics Settings */
  body: Schemas.SpeechTextAnalyticsSettingsRequest;
}

export interface SpeechTextAnalytics_patchSpeechandtextanalyticsSettingsParams {
  /** Speech And Text Analytics Settings */
  body: Schemas.SpeechTextAnalyticsSettingsRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsTopicsParams {
  query?: {
    /** The key for listing the next page */
    nextPage?: string;
    /** The page size for the listing. The max that will be returned is 500. */
    pageSize?: number;
    /** The page number for the listing */
    pageNumber?: number;
    /** Topic state. Defaults to latest */
    state?: "latest" | "published";
    /** Case insensitive partial name to filter by */
    name?: string;
    /** Comma separated Topic IDs to filter by. Cannot be used with other filters. Maximum of 50 IDs allowed. */
    ids?: string[];
    /** Comma separated dialect strings to filter by. Maximum of 15 dialects allowed. */
    dialects?: ("en-US" | "es-US" | "en-AU" | "en-GB" | "en-ZA" | "es-ES" | "en-IN" | "fr-FR" | "fr-CA" | "it-IT" | "de-DE" | "pt-BR" | "pl-PL" | "pt-PT" | "nl-NL" | "ko-KR")[];
    /** Sort results by. Defaults to name */
    sortBy?: "name" | "matchingType" | "realTime";
    /** Sort order. Defaults to asc */
    sortOrder?: "asc" | "desc";
  };
}

export interface SpeechTextAnalytics_postSpeechandtextanalyticsTopicsParams {
  /** The topic to create */
  body: Schemas.TopicRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsTopicsGeneralParams {
  query?: {
    /** The dialect of the general topics, dialect format is {language}-{country} where language follows ISO 639-1 standard and country follows ISO 3166-1 alpha 2 standard */
    dialect?: "ar-001" | "ar-AE" | "ar-BH" | "ar-EG" | "ar-IL" | "ar-SA" | "ar-TN" | "da-DK" | "de-CH" | "de-DE" | "en-AU" | "en-GB" | "en-HK" | "en-IE" | "en-IN" | "en-NZ" | "en-SG" | "en-US" | "en-ZA" | "es-ES" | "es-US" | "fi-FI" | "fr-CA" | "fr-FR" | "he-IL" | "hi-IN" | "it-IT" | "ja-JP" | "ko-KR" | "nb-NO" | "nl-NL" | "pl-PL" | "pt-BR" | "pt-PT" | "sv-SE" | "tr-TR" | "zh-CN" | "zh-HK" | "zh-TW" | "zu-ZA";
  };
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsTopicsGeneralStatusParams {
  query?: {
    /** The dialect of the general topics, dialect format is {language}-{country} where language follows ISO 639-1 standard and country follows ISO 3166-1 alpha 2 standard */
    dialect?: "ar-001" | "ar-AE" | "ar-BH" | "ar-EG" | "ar-IL" | "ar-SA" | "ar-TN" | "da-DK" | "de-CH" | "de-DE" | "en-AU" | "en-GB" | "en-HK" | "en-IE" | "en-IN" | "en-NZ" | "en-SG" | "en-US" | "en-ZA" | "es-ES" | "es-US" | "fi-FI" | "fr-CA" | "fr-FR" | "he-IL" | "hi-IN" | "it-IT" | "ja-JP" | "ko-KR" | "nb-NO" | "nl-NL" | "pl-PL" | "pt-BR" | "pt-PT" | "sv-SE" | "tr-TR" | "zh-CN" | "zh-HK" | "zh-TW" | "zu-ZA";
  };
}

export interface SpeechTextAnalytics_postSpeechandtextanalyticsTopicsGeneratedphrasesJobsParams {
  /** The GenAI topic phrases generation job to create */
  body: Schemas.GenAIPhrasesJobRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsTopicsGeneratedphrasesJobParams {
  /** the id of the GenAI phrases job */
  jobId: string;
}

export interface SpeechTextAnalytics_postSpeechandtextanalyticsTopicsPublishjobsParams {
  /** The publish topics job to create */
  body: Schemas.TopicJobRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsTopicsPublishjobParams {
  /** The id of the publish topics job */
  jobId: string;
}

export interface SpeechTextAnalytics_postSpeechandtextanalyticsTopicsTestphraseJobsParams {
  /** The publish test topic phrase job to create */
  body: Schemas.TestTopicPhraseJobRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsTopicsTestphraseJobParams {
  /** the id of the test topic phrase job */
  jobId: string;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsTopicParams {
  /** The id of the topic */
  topicId: string;
}

export interface SpeechTextAnalytics_putSpeechandtextanalyticsTopicParams {
  /** The id of the topic */
  topicId: string;
  /** The topic to update */
  body: Schemas.TopicRequest;
}

export interface SpeechTextAnalytics_deleteSpeechandtextanalyticsTopicParams {
  /** The id of the topic */
  topicId: string;
}

export interface SpeechTextAnalytics_postSpeechandtextanalyticsTranscriptsSearchParams {
  /** Search request options */
  body: Schemas.TranscriptSearchRequest;
}

export interface SpeechTextAnalytics_getSpeechandtextanalyticsTranslationsLanguageConversationParams {
  /** Target translation language */
  languageId: string;
  /** Conversation id */
  conversationId: string;
  query?: {
    /** Communication id associated with the conversation. Please provide a valid communicationId when requesting non-email interactions. */
    communicationId?: string;
    /** Recording id associated with the communication. Please provide a valid recordingId when requesting voice interactions. */
    recordingId?: string;
  };
}

/** Speech & Text Analytics API (70 operations). */
export class SpeechTextAnalyticsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get the list of Speech and Text Analytics categories
   *
   * `GET /api/v2/speechandtextanalytics/categories`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:category:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-categories
   */
  async getSpeechandtextanalyticsCategories(params: SpeechTextAnalytics_getSpeechandtextanalyticsCategoriesParams = {}, options?: RequestOptions): Promise<Schemas.CategoriesEntityListing> {
    return this.http.request<Schemas.CategoriesEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/categories",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { ids: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create new Speech & Text Analytics category
   *
   * `POST /api/v2/speechandtextanalytics/categories`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:category:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-categories
   */
  async postSpeechandtextanalyticsCategories(params: SpeechTextAnalytics_postSpeechandtextanalyticsCategoriesParams, options?: RequestOptions): Promise<Schemas.StaCategory | Schemas.CategoryRequest> {
    return this.http.request<Schemas.StaCategory | Schemas.CategoryRequest>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/categories",
      body: params.body,
    });
  }

  /**
   * Get a Speech & Text Analytics Category by ID
   *
   * `GET /api/v2/speechandtextanalytics/categories/{categoryId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:category:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-categories--categoryId-
   */
  async getSpeechandtextanalyticsCategory(params: SpeechTextAnalytics_getSpeechandtextanalyticsCategoryParams, options?: RequestOptions): Promise<Schemas.StaCategory> {
    return this.http.request<Schemas.StaCategory>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/categories/{categoryId}",
      pathParams: { categoryId: params.categoryId },
    });
  }

  /**
   * Update a Speech & Text Analytics category by ID
   *
   * `PUT /api/v2/speechandtextanalytics/categories/{categoryId}`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:category:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-categories--categoryId-
   */
  async putSpeechandtextanalyticsCategory(params: SpeechTextAnalytics_putSpeechandtextanalyticsCategoryParams, options?: RequestOptions): Promise<Schemas.StaCategory> {
    return this.http.request<Schemas.StaCategory>({
      ...options,
      method: "PUT",
      path: "/api/v2/speechandtextanalytics/categories/{categoryId}",
      pathParams: { categoryId: params.categoryId },
      body: params.body,
    });
  }

  /**
   * Delete a Speech & Text Analytics category by ID
   *
   * `DELETE /api/v2/speechandtextanalytics/categories/{categoryId}`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:category:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-categories--categoryId-
   */
  async deleteSpeechandtextanalyticsCategory(params: SpeechTextAnalytics_deleteSpeechandtextanalyticsCategoryParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/speechandtextanalytics/categories/{categoryId}",
      pathParams: { categoryId: params.categoryId },
    });
  }

  /**
   * Get Speech and Text Analytics for a specific conversation
   *
   * `GET /api/v2/speechandtextanalytics/conversations/{conversationId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): recording:recording:view, speechAndTextAnalytics:data:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId-
   */
  async getSpeechandtextanalyticsConversation(params: SpeechTextAnalytics_getSpeechandtextanalyticsConversationParams, options?: RequestOptions): Promise<Schemas.ConversationMetrics> {
    return this.http.request<Schemas.ConversationMetrics>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/conversations/{conversationId}",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Get the list of detected Speech and Text Analytics categories of conversation
   *
   * `GET /api/v2/speechandtextanalytics/conversations/{conversationId}/categories`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:data:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--categories
   */
  async getSpeechandtextanalyticsConversationCategories(params: SpeechTextAnalytics_getSpeechandtextanalyticsConversationCategoriesParams, options?: RequestOptions): Promise<Schemas.ConversationCategoriesEntityListing> {
    return this.http.request<Schemas.ConversationCategoriesEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/conversations/{conversationId}/categories",
      pathParams: { conversationId: params.conversationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the transcript outline for a specific conversation and communication.
   *
   * `GET /api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcriptoutline`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:aiOutline:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--communications--communicationId--transcriptoutline
   */
  async getSpeechandtextanalyticsConversationCommunicationTranscriptoutline(params: SpeechTextAnalytics_getSpeechandtextanalyticsConversationCommunicationTranscriptoutlineParams, options?: RequestOptions): Promise<Schemas.TranscriptOutlineResponse> {
    return this.http.request<Schemas.TranscriptOutlineResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcriptoutline",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId },
    });
  }

  /**
   * Get the pre-signed S3 URL for the transcript of a specific communication of a conversation
   *
   * `GET /api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcripturl`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): recording:recording:view, speechAndTextAnalytics:data:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--communications--communicationId--transcripturl
   */
  async getSpeechandtextanalyticsConversationCommunicationTranscripturl(params: SpeechTextAnalytics_getSpeechandtextanalyticsConversationCommunicationTranscripturlParams, options?: RequestOptions): Promise<Schemas.TranscriptUrl> {
    return this.http.request<Schemas.TranscriptUrl>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcripturl",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId },
    });
  }

  /**
   * Get the list of pre-signed S3 URL for the transcripts of a specific communication of a conversation
   *
   * `GET /api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcripturls`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ANY): recording:recording:view, recording:recordingSegment:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--communications--communicationId--transcripturls
   */
  async getSpeechandtextanalyticsConversationCommunicationTranscripturls(params: SpeechTextAnalytics_getSpeechandtextanalyticsConversationCommunicationTranscripturlsParams, options?: RequestOptions): Promise<Schemas.TranscriptUrls> {
    return this.http.request<Schemas.TranscriptUrls>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcripturls",
      pathParams: { conversationId: params.conversationId, communicationId: params.communicationId },
    });
  }

  /**
   * Get sentiment data
   *
   * `GET /api/v2/speechandtextanalytics/conversations/{conversationId}/sentiments`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:sentimentData:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--sentiments
   */
  async getSpeechandtextanalyticsConversationSentiments(params: SpeechTextAnalytics_getSpeechandtextanalyticsConversationSentimentsParams, options?: RequestOptions): Promise<Schemas.SentimentData> {
    return this.http.request<Schemas.SentimentData>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/conversations/{conversationId}/sentiments",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Get conversation summaries by conversation id.
   *
   * `GET /api/v2/speechandtextanalytics/conversations/{conversationId}/summaries`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:aiSummary:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--summaries
   */
  async getSpeechandtextanalyticsConversationSummaries(params: SpeechTextAnalytics_getSpeechandtextanalyticsConversationSummariesParams, options?: RequestOptions): Promise<Schemas.SpeechTextAnalyticsConversationSummaryListing> {
    return this.http.request<Schemas.SpeechTextAnalyticsConversationSummaryListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/conversations/{conversationId}/summaries",
      pathParams: { conversationId: params.conversationId },
    });
  }

  /**
   * Get the list of Speech & Text Analytics dictionary feedbacks
   *
   * `GET /api/v2/speechandtextanalytics/dictionaryfeedback`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:dictionaryterm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-dictionaryfeedback
   */
  async getSpeechandtextanalyticsDictionaryfeedback(params: SpeechTextAnalytics_getSpeechandtextanalyticsDictionaryfeedbackParams = {}, options?: RequestOptions): Promise<Schemas.DictionaryFeedbackEntityListing> {
    return this.http.request<Schemas.DictionaryFeedbackEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/dictionaryfeedback",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Speech & Text Analytics DictionaryFeedback
   *
   * `POST /api/v2/speechandtextanalytics/dictionaryfeedback`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:dictionaryterm:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-dictionaryfeedback
   */
  async postSpeechandtextanalyticsDictionaryfeedback(params: SpeechTextAnalytics_postSpeechandtextanalyticsDictionaryfeedbackParams, options?: RequestOptions): Promise<Schemas.DictionaryFeedback> {
    return this.http.request<Schemas.DictionaryFeedback>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/dictionaryfeedback",
      body: params.body,
    });
  }

  /**
   * Get a Speech & Text Analytics dictionary feedback by id
   *
   * `GET /api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:dictionaryterm:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-dictionaryfeedback--dictionaryFeedbackId-
   */
  async getSpeechandtextanalyticsDictionaryfeedbackDictionaryFeedbackId(params: SpeechTextAnalytics_getSpeechandtextanalyticsDictionaryfeedbackDictionaryFeedbackIdParams, options?: RequestOptions): Promise<Schemas.DictionaryFeedback> {
    return this.http.request<Schemas.DictionaryFeedback>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}",
      pathParams: { dictionaryFeedbackId: params.dictionaryFeedbackId },
    });
  }

  /**
   * Update existing Speech & Text Analytics dictionary feedback by id
   *
   * `PUT /api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:dictionaryterm:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-dictionaryfeedback--dictionaryFeedbackId-
   */
  async putSpeechandtextanalyticsDictionaryfeedbackDictionaryFeedbackId(params: SpeechTextAnalytics_putSpeechandtextanalyticsDictionaryfeedbackDictionaryFeedbackIdParams, options?: RequestOptions): Promise<Schemas.DictionaryFeedback> {
    return this.http.request<Schemas.DictionaryFeedback>({
      ...options,
      method: "PUT",
      path: "/api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}",
      pathParams: { dictionaryFeedbackId: params.dictionaryFeedbackId },
      body: params.body,
    });
  }

  /**
   * Delete a Speech & Text Analytics DictionaryFeedback by Id
   *
   * `DELETE /api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:dictionaryterm:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-dictionaryfeedback--dictionaryFeedbackId-
   */
  async deleteSpeechandtextanalyticsDictionaryfeedbackDictionaryFeedbackId(params: SpeechTextAnalytics_deleteSpeechandtextanalyticsDictionaryfeedbackDictionaryFeedbackIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}",
      pathParams: { dictionaryFeedbackId: params.dictionaryFeedbackId },
    });
  }

  /**
   * Get the list of Speech & Text Analytics programs
   *
   * `GET /api/v2/speechandtextanalytics/programs`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:program:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs
   */
  async getSpeechandtextanalyticsPrograms(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramsParams = {}, options?: RequestOptions): Promise<Schemas.ProgramsEntityListing> {
    return this.http.request<Schemas.ProgramsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { ids: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create new Speech & Text Analytics program
   *
   * `POST /api/v2/speechandtextanalytics/programs`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:program:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-programs
   */
  async postSpeechandtextanalyticsPrograms(params: SpeechTextAnalytics_postSpeechandtextanalyticsProgramsParams, options?: RequestOptions): Promise<Schemas.Program> {
    return this.http.request<Schemas.Program>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/programs",
      body: params.body,
    });
  }

  /**
   * Create new Speech & Text Analytics general program job
   *
   * `POST /api/v2/speechandtextanalytics/programs/general/jobs`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:program:add, speechAndTextAnalytics:program:edit, speechAndTextAnalytics:topic:add, speechAndTextAnalytics:topic:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-programs-general-jobs
   */
  async postSpeechandtextanalyticsProgramsGeneralJobs(params: SpeechTextAnalytics_postSpeechandtextanalyticsProgramsGeneralJobsParams, options?: RequestOptions): Promise<Schemas.GeneralProgramJob> {
    return this.http.request<Schemas.GeneralProgramJob>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/programs/general/jobs",
      body: params.body,
    });
  }

  /**
   * Get a Speech & Text Analytics general program job by id
   *
   * `GET /api/v2/speechandtextanalytics/programs/general/jobs/{jobId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:program:add, speechAndTextAnalytics:program:edit, speechAndTextAnalytics:topic:add, speechAndTextAnalytics:topic:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-general-jobs--jobId-
   */
  async getSpeechandtextanalyticsProgramsGeneralJob(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramsGeneralJobParams, options?: RequestOptions): Promise<Schemas.GeneralProgramJob> {
    return this.http.request<Schemas.GeneralProgramJob>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/general/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get the list of Speech & Text Analytics programs mappings to queues and flows
   *
   * `GET /api/v2/speechandtextanalytics/programs/mappings`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:program:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-mappings
   */
  async getSpeechandtextanalyticsProgramsMappings(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramsMappingsParams = {}, options?: RequestOptions): Promise<Schemas.TopicsDefinitionsProgramsMappingsEntityListing> {
    return this.http.request<Schemas.TopicsDefinitionsProgramsMappingsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/mappings",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create new Speech & Text Analytics publish programs job
   *
   * `POST /api/v2/speechandtextanalytics/programs/publishjobs`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:program:publish
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-programs-publishjobs
   */
  async postSpeechandtextanalyticsProgramsPublishjobs(params: SpeechTextAnalytics_postSpeechandtextanalyticsProgramsPublishjobsParams, options?: RequestOptions): Promise<Schemas.ProgramJob> {
    return this.http.request<Schemas.ProgramJob>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/programs/publishjobs",
      body: params.body,
    });
  }

  /**
   * Get a Speech & Text Analytics publish programs job by id
   *
   * `GET /api/v2/speechandtextanalytics/programs/publishjobs/{jobId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:program:publish
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-publishjobs--jobId-
   */
  async getSpeechandtextanalyticsProgramsPublishjob(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramsPublishjobParams, options?: RequestOptions): Promise<Schemas.ProgramJob> {
    return this.http.request<Schemas.ProgramJob>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/publishjobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get the list of program AI Insights settings for the organization
   *
   * `GET /api/v2/speechandtextanalytics/programs/settings/insights`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:insightsSettings:view, speechAndTextAnalytics:program:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-settings-insights
   */
  async getSpeechandtextanalyticsProgramsSettingsInsights(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramsSettingsInsightsParams = {}, options?: RequestOptions): Promise<Schemas.ProgramInsightsSettingsEntityListing> {
    return this.http.request<Schemas.ProgramInsightsSettingsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/settings/insights",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { programIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get the list of program processing settings for the organization
   *
   * `GET /api/v2/speechandtextanalytics/programs/settings/processing`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:processingSettings:view, speechAndTextAnalytics:program:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-settings-processing
   */
  async getSpeechandtextanalyticsProgramsSettingsProcessing(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramsSettingsProcessingParams = {}, options?: RequestOptions): Promise<Schemas.ProgramProcessingSettingsEntityListing> {
    return this.http.request<Schemas.ProgramProcessingSettingsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/settings/processing",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { programIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get a Speech & Text Analytics program-topic links job by id
   *
   * `GET /api/v2/speechandtextanalytics/programs/topiclinks/jobs/{jobId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:program:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-topiclinks-jobs--jobId-
   */
  async getSpeechandtextanalyticsProgramsTopiclinksJob(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramsTopiclinksJobParams, options?: RequestOptions): Promise<Schemas.ProgramTopicLinksJob> {
    return this.http.request<Schemas.ProgramTopicLinksJob>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/topiclinks/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get supported dialects for each transcription engine
   *
   * `GET /api/v2/speechandtextanalytics/programs/transcriptionengines/dialects`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-transcriptionengines-dialects
   */
  async getSpeechandtextanalyticsProgramsTranscriptionenginesDialects(options?: RequestOptions): Promise<Schemas.SupportedDialectsEntityListing> {
    return this.http.request<Schemas.SupportedDialectsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/transcriptionengines/dialects",
    });
  }

  /**
   * Get the list of Speech & Text Analytics unpublished programs
   *
   * `GET /api/v2/speechandtextanalytics/programs/unpublished`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:program:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-unpublished
   */
  async getSpeechandtextanalyticsProgramsUnpublished(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramsUnpublishedParams = {}, options?: RequestOptions): Promise<Schemas.UnpublishedProgramsEntityListing> {
    return this.http.request<Schemas.UnpublishedProgramsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/unpublished",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a Speech & Text Analytics program by id
   *
   * `GET /api/v2/speechandtextanalytics/programs/{programId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:program:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId-
   */
  async getSpeechandtextanalyticsProgram(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramParams, options?: RequestOptions): Promise<Schemas.Program> {
    return this.http.request<Schemas.Program>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/{programId}",
      pathParams: { programId: params.programId },
    });
  }

  /**
   * Update existing Speech & Text Analytics program
   *
   * `PUT /api/v2/speechandtextanalytics/programs/{programId}`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:program:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-programs--programId-
   */
  async putSpeechandtextanalyticsProgram(params: SpeechTextAnalytics_putSpeechandtextanalyticsProgramParams, options?: RequestOptions): Promise<Schemas.Program> {
    return this.http.request<Schemas.Program>({
      ...options,
      method: "PUT",
      path: "/api/v2/speechandtextanalytics/programs/{programId}",
      pathParams: { programId: params.programId },
      body: params.body,
    });
  }

  /**
   * Delete a Speech & Text Analytics program by id
   *
   * `DELETE /api/v2/speechandtextanalytics/programs/{programId}`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:program:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-programs--programId-
   */
  async deleteSpeechandtextanalyticsProgram(params: SpeechTextAnalytics_deleteSpeechandtextanalyticsProgramParams, options?: RequestOptions): Promise<Schemas.DeleteProgramResponse | void> {
    return this.http.request<Schemas.DeleteProgramResponse | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/speechandtextanalytics/programs/{programId}",
      pathParams: { programId: params.programId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get Speech & Text Analytics program mappings to queues and flows by id
   *
   * `GET /api/v2/speechandtextanalytics/programs/{programId}/mappings`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:program:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId--mappings
   */
  async getSpeechandtextanalyticsProgramMappings(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramMappingsParams, options?: RequestOptions): Promise<Schemas.TopicsDefinitionsProgramMappings> {
    return this.http.request<Schemas.TopicsDefinitionsProgramMappings>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/{programId}/mappings",
      pathParams: { programId: params.programId },
    });
  }

  /**
   * Set Speech & Text Analytics program mappings to queues and flows
   *
   * `PUT /api/v2/speechandtextanalytics/programs/{programId}/mappings`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:program:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-programs--programId--mappings
   */
  async putSpeechandtextanalyticsProgramMappings(params: SpeechTextAnalytics_putSpeechandtextanalyticsProgramMappingsParams, options?: RequestOptions): Promise<Schemas.TopicsDefinitionsProgramMappings> {
    return this.http.request<Schemas.TopicsDefinitionsProgramMappings>({
      ...options,
      method: "PUT",
      path: "/api/v2/speechandtextanalytics/programs/{programId}/mappings",
      pathParams: { programId: params.programId },
      body: params.body,
    });
  }

  /**
   * Get AI Insights settings of a program
   *
   * `GET /api/v2/speechandtextanalytics/programs/{programId}/settings/insights`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:insightsSettings:view, speechAndTextAnalytics:program:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId--settings-insights
   */
  async getSpeechandtextanalyticsProgramSettingsInsights(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramSettingsInsightsParams, options?: RequestOptions): Promise<Schemas.ProgramInsightsSettings> {
    return this.http.request<Schemas.ProgramInsightsSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/{programId}/settings/insights",
      pathParams: { programId: params.programId },
    });
  }

  /**
   * Update AI Insights settings of a program
   *
   * `PUT /api/v2/speechandtextanalytics/programs/{programId}/settings/insights`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:insightsSettings:edit, speechAndTextAnalytics:program:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-programs--programId--settings-insights
   */
  async putSpeechandtextanalyticsProgramSettingsInsights(params: SpeechTextAnalytics_putSpeechandtextanalyticsProgramSettingsInsightsParams, options?: RequestOptions): Promise<Schemas.ProgramInsightsSettings> {
    return this.http.request<Schemas.ProgramInsightsSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/speechandtextanalytics/programs/{programId}/settings/insights",
      pathParams: { programId: params.programId },
      body: params.body,
    });
  }

  /**
   * Get program processing settings
   *
   * `GET /api/v2/speechandtextanalytics/programs/{programId}/settings/processing`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:processingSettings:view, speechAndTextAnalytics:program:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId--settings-processing
   */
  async getSpeechandtextanalyticsProgramSettingsProcessing(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramSettingsProcessingParams, options?: RequestOptions): Promise<Schemas.ProgramProcessingSettings> {
    return this.http.request<Schemas.ProgramProcessingSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/{programId}/settings/processing",
      pathParams: { programId: params.programId },
    });
  }

  /**
   * Update program processing settings
   *
   * `PATCH /api/v2/speechandtextanalytics/programs/{programId}/settings/processing`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:processingSettings:edit, speechAndTextAnalytics:program:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-speechandtextanalytics-programs--programId--settings-processing
   */
  async patchSpeechandtextanalyticsProgramSettingsProcessing(params: SpeechTextAnalytics_patchSpeechandtextanalyticsProgramSettingsProcessingParams, options?: RequestOptions): Promise<Schemas.ProgramProcessingSettingsPatchResponse> {
    return this.http.request<Schemas.ProgramProcessingSettingsPatchResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/speechandtextanalytics/programs/{programId}/settings/processing",
      pathParams: { programId: params.programId },
      body: params.body,
    });
  }

  /**
   * Get transcription engine settings of a program
   *
   * `GET /api/v2/speechandtextanalytics/programs/{programId}/transcriptionengines`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:program:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId--transcriptionengines
   */
  async getSpeechandtextanalyticsProgramTranscriptionengines(params: SpeechTextAnalytics_getSpeechandtextanalyticsProgramTranscriptionenginesParams, options?: RequestOptions): Promise<Schemas.ProgramTranscriptionEngines> {
    return this.http.request<Schemas.ProgramTranscriptionEngines>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/programs/{programId}/transcriptionengines",
      pathParams: { programId: params.programId },
    });
  }

  /**
   * Update transcription engine settings of a program
   *
   * `PUT /api/v2/speechandtextanalytics/programs/{programId}/transcriptionengines`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:program:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-programs--programId--transcriptionengines
   */
  async putSpeechandtextanalyticsProgramTranscriptionengines(params: SpeechTextAnalytics_putSpeechandtextanalyticsProgramTranscriptionenginesParams, options?: RequestOptions): Promise<Schemas.ProgramTranscriptionEngines> {
    return this.http.request<Schemas.ProgramTranscriptionEngines>({
      ...options,
      method: "PUT",
      path: "/api/v2/speechandtextanalytics/programs/{programId}/transcriptionengines",
      pathParams: { programId: params.programId },
      body: params.body,
    });
  }

  /**
   * Get the list of Speech & Text Analytics reprocess jobs
   *
   * `GET /api/v2/speechandtextanalytics/reprocessing/jobs`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-reprocessing-jobs
   */
  async getSpeechandtextanalyticsReprocessingJobs(params: SpeechTextAnalytics_getSpeechandtextanalyticsReprocessingJobsParams = {}, options?: RequestOptions): Promise<Schemas.ReprocessJobEntityListingResponse> {
    return this.http.request<Schemas.ReprocessJobEntityListingResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/reprocessing/jobs",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Speech & Text Analytics reprocess job.
   *
   * `POST /api/v2/speechandtextanalytics/reprocessing/jobs`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-reprocessing-jobs
   */
  async postSpeechandtextanalyticsReprocessingJobs(params: SpeechTextAnalytics_postSpeechandtextanalyticsReprocessingJobsParams, options?: RequestOptions): Promise<Schemas.ReprocessJobResponse> {
    return this.http.request<Schemas.ReprocessJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/reprocessing/jobs",
      body: params.body,
    });
  }

  /**
   * Get a Speech & Text Analytics reprocess job by id
   *
   * `GET /api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-reprocessing-jobs--jobId-
   */
  async getSpeechandtextanalyticsReprocessingJob(params: SpeechTextAnalytics_getSpeechandtextanalyticsReprocessingJobParams, options?: RequestOptions): Promise<Schemas.ReprocessJobResponse> {
    return this.http.request<Schemas.ReprocessJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Delete a Speech & Text Analytics Reprocessing job by Id
   *
   * `DELETE /api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-reprocessing-jobs--jobId-
   */
  async deleteSpeechandtextanalyticsReprocessingJob(params: SpeechTextAnalytics_deleteSpeechandtextanalyticsReprocessingJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get a Speech & Text Analytics Reprocessing interactions statuses by job id
   *
   * `GET /api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}/interactions`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-reprocessing-jobs--jobId--interactions
   */
  async getSpeechandtextanalyticsReprocessingJobInteractions(params: SpeechTextAnalytics_getSpeechandtextanalyticsReprocessingJobInteractionsParams, options?: RequestOptions): Promise<Schemas.ReprocessInteractionsByJobIdResponse> {
    return this.http.request<Schemas.ReprocessInteractionsByJobIdResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}/interactions",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get the list of Speech & Text Analytics sentiment supported dialects
   *
   * `GET /api/v2/speechandtextanalytics/sentiment/dialects`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-sentiment-dialects
   */
  async getSpeechandtextanalyticsSentimentDialects(options?: RequestOptions): Promise<Schemas.EntityListing> {
    return this.http.request<Schemas.EntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/sentiment/dialects",
    });
  }

  /**
   * Get the list of Speech & Text Analytics SentimentFeedback
   *
   * `GET /api/v2/speechandtextanalytics/sentimentfeedback`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:feedback:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-sentimentfeedback
   */
  async getSpeechandtextanalyticsSentimentfeedback(params: SpeechTextAnalytics_getSpeechandtextanalyticsSentimentfeedbackParams = {}, options?: RequestOptions): Promise<Schemas.SentimentFeedbackEntityListing> {
    return this.http.request<Schemas.SentimentFeedbackEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/sentimentfeedback",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a Speech & Text Analytics SentimentFeedback
   *
   * `POST /api/v2/speechandtextanalytics/sentimentfeedback`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:feedback:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-sentimentfeedback
   */
  async postSpeechandtextanalyticsSentimentfeedback(params: SpeechTextAnalytics_postSpeechandtextanalyticsSentimentfeedbackParams, options?: RequestOptions): Promise<Schemas.SentimentFeedback> {
    return this.http.request<Schemas.SentimentFeedback>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/sentimentfeedback",
      body: params.body,
    });
  }

  /**
   * Delete All Speech & Text Analytics SentimentFeedback
   *
   * `DELETE /api/v2/speechandtextanalytics/sentimentfeedback`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:feedback:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-sentimentfeedback
   */
  async deleteSpeechandtextanalyticsSentimentfeedback(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/speechandtextanalytics/sentimentfeedback",
    });
  }

  /**
   * Delete a Speech & Text Analytics SentimentFeedback by Id
   *
   * `DELETE /api/v2/speechandtextanalytics/sentimentfeedback/{sentimentFeedbackId}`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:feedback:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-sentimentfeedback--sentimentFeedbackId-
   */
  async deleteSpeechandtextanalyticsSentimentfeedbackSentimentFeedbackId(params: SpeechTextAnalytics_deleteSpeechandtextanalyticsSentimentfeedbackSentimentFeedbackIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/speechandtextanalytics/sentimentfeedback/{sentimentFeedbackId}",
      pathParams: { sentimentFeedbackId: params.sentimentFeedbackId },
    });
  }

  /**
   * Get Speech And Text Analytics Settings
   *
   * `GET /api/v2/speechandtextanalytics/settings`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:settings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-settings
   */
  async getSpeechandtextanalyticsSettings(options?: RequestOptions): Promise<Schemas.SpeechTextAnalyticsSettingsResponse> {
    return this.http.request<Schemas.SpeechTextAnalyticsSettingsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/settings",
    });
  }

  /**
   * Update Speech And Text Analytics Settings
   *
   * `PUT /api/v2/speechandtextanalytics/settings`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-settings
   */
  async putSpeechandtextanalyticsSettings(params: SpeechTextAnalytics_putSpeechandtextanalyticsSettingsParams, options?: RequestOptions): Promise<Schemas.SpeechTextAnalyticsSettingsResponse> {
    return this.http.request<Schemas.SpeechTextAnalyticsSettingsResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/speechandtextanalytics/settings",
      body: params.body,
    });
  }

  /**
   * Patch Speech And Text Analytics Settings
   *
   * `PATCH /api/v2/speechandtextanalytics/settings`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-speechandtextanalytics-settings
   */
  async patchSpeechandtextanalyticsSettings(params: SpeechTextAnalytics_patchSpeechandtextanalyticsSettingsParams, options?: RequestOptions): Promise<Schemas.SpeechTextAnalyticsSettingsResponse> {
    return this.http.request<Schemas.SpeechTextAnalyticsSettingsResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/speechandtextanalytics/settings",
      body: params.body,
    });
  }

  /**
   * Get the list of Speech & Text Analytics topics
   *
   * `GET /api/v2/speechandtextanalytics/topics`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:topic:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics
   */
  async getSpeechandtextanalyticsTopics(params: SpeechTextAnalytics_getSpeechandtextanalyticsTopicsParams = {}, options?: RequestOptions): Promise<Schemas.TopicsEntityListing> {
    return this.http.request<Schemas.TopicsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/topics",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { ids: "multi", dialects: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create new Speech & Text Analytics topic
   *
   * `POST /api/v2/speechandtextanalytics/topics`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:topic:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-topics
   */
  async postSpeechandtextanalyticsTopics(params: SpeechTextAnalytics_postSpeechandtextanalyticsTopicsParams, options?: RequestOptions): Promise<Schemas.Topic> {
    return this.http.request<Schemas.Topic>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/topics",
      body: params.body,
    });
  }

  /**
   * Get list of supported Speech & Text Analytics topics dialects
   *
   * `GET /api/v2/speechandtextanalytics/topics/dialects`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-dialects
   */
  async getSpeechandtextanalyticsTopicsDialects(options?: RequestOptions): Promise<Schemas.EntityListing> {
    return this.http.request<Schemas.EntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/topics/dialects",
    });
  }

  /**
   * Get the Speech & Text Analytics general topics for a given dialect
   *
   * `GET /api/v2/speechandtextanalytics/topics/general`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:topic:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-general
   */
  async getSpeechandtextanalyticsTopicsGeneral(params: SpeechTextAnalytics_getSpeechandtextanalyticsTopicsGeneralParams = {}, options?: RequestOptions): Promise<Schemas.GeneralTopicsEntityListing> {
    return this.http.request<Schemas.GeneralTopicsEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/topics/general",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the list of general topics from the org and the system with their current status
   *
   * `GET /api/v2/speechandtextanalytics/topics/general/status`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:topic:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-general-status
   */
  async getSpeechandtextanalyticsTopicsGeneralStatus(params: SpeechTextAnalytics_getSpeechandtextanalyticsTopicsGeneralStatusParams = {}, options?: RequestOptions): Promise<Schemas.UnifiedGeneralTopicEntityListing> {
    return this.http.request<Schemas.UnifiedGeneralTopicEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/topics/general/status",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create new Speech & Text Analytics GenAI topic phrases generation job
   *
   * `POST /api/v2/speechandtextanalytics/topics/generatedphrases/jobs`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:topic:addAIPhrases
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-topics-generatedphrases-jobs
   */
  async postSpeechandtextanalyticsTopicsGeneratedphrasesJobs(params: SpeechTextAnalytics_postSpeechandtextanalyticsTopicsGeneratedphrasesJobsParams, options?: RequestOptions): Promise<Schemas.GenAIPhrasesJobs> {
    return this.http.request<Schemas.GenAIPhrasesJobs>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/topics/generatedphrases/jobs",
      body: params.body,
    });
  }

  /**
   * Get a Speech & Text Analytics GenAI phrases job by id
   *
   * `GET /api/v2/speechandtextanalytics/topics/generatedphrases/jobs/{jobId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:topic:addAIPhrases
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-generatedphrases-jobs--jobId-
   */
  async getSpeechandtextanalyticsTopicsGeneratedphrasesJob(params: SpeechTextAnalytics_getSpeechandtextanalyticsTopicsGeneratedphrasesJobParams, options?: RequestOptions): Promise<Schemas.GenAIPhrasesJob> {
    return this.http.request<Schemas.GenAIPhrasesJob>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/topics/generatedphrases/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Create new Speech & Text Analytics publish topics job
   *
   * `POST /api/v2/speechandtextanalytics/topics/publishjobs`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:topic:publish
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-topics-publishjobs
   */
  async postSpeechandtextanalyticsTopicsPublishjobs(params: SpeechTextAnalytics_postSpeechandtextanalyticsTopicsPublishjobsParams, options?: RequestOptions): Promise<Schemas.TopicJob> {
    return this.http.request<Schemas.TopicJob>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/topics/publishjobs",
      body: params.body,
    });
  }

  /**
   * Get a Speech & Text Analytics publish topics job by id
   *
   * `GET /api/v2/speechandtextanalytics/topics/publishjobs/{jobId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:topic:publish
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-publishjobs--jobId-
   */
  async getSpeechandtextanalyticsTopicsPublishjob(params: SpeechTextAnalytics_getSpeechandtextanalyticsTopicsPublishjobParams, options?: RequestOptions): Promise<Schemas.TopicJob> {
    return this.http.request<Schemas.TopicJob>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/topics/publishjobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Create new Speech & Text Analytics test topic phrase job
   *
   * `POST /api/v2/speechandtextanalytics/topics/testphrase/jobs`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:topic:testPhrase
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-topics-testphrase-jobs
   */
  async postSpeechandtextanalyticsTopicsTestphraseJobs(params: SpeechTextAnalytics_postSpeechandtextanalyticsTopicsTestphraseJobsParams, options?: RequestOptions): Promise<Schemas.TestTopicPhraseJobs> {
    return this.http.request<Schemas.TestTopicPhraseJobs>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/topics/testphrase/jobs",
      body: params.body,
    });
  }

  /**
   * Get a Speech & Text Analytics test topics phrase job by id
   *
   * `GET /api/v2/speechandtextanalytics/topics/testphrase/jobs/{jobId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:topic:testPhrase
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-testphrase-jobs--jobId-
   */
  async getSpeechandtextanalyticsTopicsTestphraseJob(params: SpeechTextAnalytics_getSpeechandtextanalyticsTopicsTestphraseJobParams, options?: RequestOptions): Promise<Schemas.TestTopicPhraseJob> {
    return this.http.request<Schemas.TestTopicPhraseJob>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/topics/testphrase/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Get a Speech & Text Analytics topic by id
   *
   * `GET /api/v2/speechandtextanalytics/topics/{topicId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:topic:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics--topicId-
   */
  async getSpeechandtextanalyticsTopic(params: SpeechTextAnalytics_getSpeechandtextanalyticsTopicParams, options?: RequestOptions): Promise<Schemas.Topic> {
    return this.http.request<Schemas.Topic>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/topics/{topicId}",
      pathParams: { topicId: params.topicId },
    });
  }

  /**
   * Update existing Speech & Text Analytics topic
   *
   * `PUT /api/v2/speechandtextanalytics/topics/{topicId}`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:topic:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-topics--topicId-
   */
  async putSpeechandtextanalyticsTopic(params: SpeechTextAnalytics_putSpeechandtextanalyticsTopicParams, options?: RequestOptions): Promise<Schemas.Topic> {
    return this.http.request<Schemas.Topic>({
      ...options,
      method: "PUT",
      path: "/api/v2/speechandtextanalytics/topics/{topicId}",
      pathParams: { topicId: params.topicId },
      body: params.body,
    });
  }

  /**
   * Delete a Speech & Text Analytics topic by id
   *
   * `DELETE /api/v2/speechandtextanalytics/topics/{topicId}`
   * OAuth Scopes: speech-and-text-analytics
   * Permissions (ALL): speechAndTextAnalytics:topic:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-topics--topicId-
   */
  async deleteSpeechandtextanalyticsTopic(params: SpeechTextAnalytics_deleteSpeechandtextanalyticsTopicParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/speechandtextanalytics/topics/{topicId}",
      pathParams: { topicId: params.topicId },
    });
  }

  /**
   * Search resources.
   *
   * `POST /api/v2/speechandtextanalytics/transcripts/search`
   * OAuth Scopes: analytics, analytics:readonly, speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ANY): analytics:conversationDetail:view, analytics:transcriptcontent:search, recording:recording:view, recording:recordingSegment:view, speechAndTextAnalytics:data:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-transcripts-search
   */
  async postSpeechandtextanalyticsTranscriptsSearch(params: SpeechTextAnalytics_postSpeechandtextanalyticsTranscriptsSearchParams, options?: RequestOptions): Promise<Schemas.JsonSearchResponse> {
    return this.http.request<Schemas.JsonSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/speechandtextanalytics/transcripts/search",
      body: params.body,
    });
  }

  /**
   * Get supported translation languages
   *
   * `GET /api/v2/speechandtextanalytics/translations/languages`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:translation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-translations-languages
   */
  async getSpeechandtextanalyticsTranslationsLanguages(options?: RequestOptions): Promise<Schemas.TranslateSupportedLanguageList> {
    return this.http.request<Schemas.TranslateSupportedLanguageList>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/translations/languages",
    });
  }

  /**
   * Translate a single interaction recording (or an email conversation)
   *
   * `GET /api/v2/speechandtextanalytics/translations/languages/{languageId}/conversations/{conversationId}`
   * OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
   * Permissions (ALL): speechAndTextAnalytics:translation:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-translations-languages--languageId--conversations--conversationId-
   */
  async getSpeechandtextanalyticsTranslationsLanguageConversation(params: SpeechTextAnalytics_getSpeechandtextanalyticsTranslationsLanguageConversationParams, options?: RequestOptions): Promise<Schemas.CommunicationTranslationList> {
    return this.http.request<Schemas.CommunicationTranslationList>({
      ...options,
      method: "GET",
      path: "/api/v2/speechandtextanalytics/translations/languages/{languageId}/conversations/{conversationId}",
      pathParams: { languageId: params.languageId, conversationId: params.conversationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
