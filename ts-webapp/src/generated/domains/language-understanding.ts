/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Language Understanding (language-understanding)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface LanguageUnderstanding_getLanguageunderstandingDomainsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface LanguageUnderstanding_postLanguageunderstandingDomainsParams {
  /** The NLU Domain to create. */
  body: Schemas.NluDomain;
}

export interface LanguageUnderstanding_getLanguageunderstandingDomainParams {
  /** ID of the NLU domain. */
  domainId: string;
}

export interface LanguageUnderstanding_patchLanguageunderstandingDomainParams {
  /** ID of the NLU domain. */
  domainId: string;
  /** The updated NLU Domain. */
  body: Schemas.NluDomain;
}

export interface LanguageUnderstanding_deleteLanguageunderstandingDomainParams {
  /** ID of the NLU domain. */
  domainId: string;
}

export interface LanguageUnderstanding_getLanguageunderstandingDomainFeedbackParams {
  /** ID of the NLU domain. */
  domainId: string;
  query?: {
    /** The top intent name to retrieve feedback for. */
    intentName?: string;
    /** The top assessment to retrieve feedback for. */
    assessment?: "Incorrect" | "Correct" | "Unknown" | "Disabled";
    /** Begin of time window as ISO-8601 date. */
    dateStart?: string;
    /** End of time window as ISO-8601 date. */
    dateEnd?: string;
    /** Whether to include soft-deleted items in the result. */
    includeDeleted?: boolean;
    /** Whether to filter response based on the language, e.g. en-us, pt-br. */
    language?: string;
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Enable Cursor Pagination */
    enableCursorPagination?: boolean;
    /** Include Training Utterances. By default they're included. */
    includeTrainingUtterances?: boolean;
    /** The cursor that points to the end of the set of entities that has been returned. This is considered only when enableCursorPagination=true */
    after?: string;
    /** Fields and properties to get, comma-separated */
    fields?: ("version" | "dateCreated" | "text" | "intents")[];
  };
}

export interface LanguageUnderstanding_postLanguageunderstandingDomainFeedbackParams {
  /** ID of the NLU domain. */
  domainId: string;
  /** The Feedback to create. */
  body: Schemas.NluFeedbackRequest;
}

export interface LanguageUnderstanding_getLanguageunderstandingDomainFeedbackFeedbackIdParams {
  /** ID of the NLU domain. */
  domainId: string;
  /** ID of the Feedback */
  feedbackId: string;
  query?: {
    /** Fields and properties to get, comma-separated */
    fields?: ("version" | "dateCreated" | "text" | "intents")[];
  };
}

export interface LanguageUnderstanding_deleteLanguageunderstandingDomainFeedbackFeedbackIdParams {
  /** ID of the NLU domain. */
  domainId: string;
  /** ID of the Feedback */
  feedbackId: string;
}

export interface LanguageUnderstanding_getLanguageunderstandingDomainVersionsParams {
  /** ID of the NLU domain. */
  domainId: string;
  query?: {
    /** Whether utterances for intent definition should be included when marshalling response. */
    includeUtterances?: boolean;
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
  };
}

export interface LanguageUnderstanding_postLanguageunderstandingDomainVersionsParams {
  /** ID of the NLU domain. */
  domainId: string;
  /** The NLU Domain Version to create. */
  body: Schemas.NluDomainVersion;
  query?: {
    /** Whether utterances for intent definition should be included when marshalling response. */
    includeUtterances?: boolean;
  };
}

export interface LanguageUnderstanding_getLanguageunderstandingDomainVersionParams {
  /** ID of the NLU domain. */
  domainId: string;
  /** ID of the NLU domain version. */
  domainVersionId: string;
  query?: {
    /** Whether utterances for intent definition should be included when marshalling response. */
    includeUtterances?: boolean;
  };
}

export interface LanguageUnderstanding_putLanguageunderstandingDomainVersionParams {
  /** ID of the NLU domain. */
  domainId: string;
  /** ID of the NLU domain version. */
  domainVersionId: string;
  /** The updated NLU Domain Version. */
  body: Schemas.NluDomainVersion;
}

export interface LanguageUnderstanding_deleteLanguageunderstandingDomainVersionParams {
  /** ID of the NLU domain. */
  domainId: string;
  /** ID of the NLU domain version. */
  domainVersionId: string;
}

export interface LanguageUnderstanding_postLanguageunderstandingDomainVersionDetectParams {
  /** ID of the NLU domain. */
  domainId: string;
  /** ID of the NLU domain version. */
  domainVersionId: string;
  /** The input data to perform detection on. */
  body: Schemas.NluDetectionRequest;
}

export interface LanguageUnderstanding_postLanguageunderstandingDomainVersionPublishParams {
  /** ID of the NLU domain. */
  domainId: string;
  /** ID of the NLU domain version. */
  domainVersionId: string;
}

export interface LanguageUnderstanding_getLanguageunderstandingDomainVersionReportParams {
  /** ID of the NLU domain. */
  domainId: string;
  /** ID of the NLU domain version. */
  domainVersionId: string;
}

export interface LanguageUnderstanding_postLanguageunderstandingDomainVersionTrainParams {
  /** ID of the NLU domain. */
  domainId: string;
  /** ID of the NLU domain version. */
  domainVersionId: string;
}

export interface LanguageUnderstanding_getLanguageunderstandingIgnorephraseParams {
  /** Language Code */
  languageCode: string;
  query?: {
    /** The page size for the listing. The max that will be returned is 200. */
    pageSize?: number;
    /** The page number for the listing */
    pageNumber?: number;
    /** The phrase text filter applied to the listing */
    text?: string;
    /** The sort order for the listing */
    sortOrder?: "asc" | "desc";
    /** The field to sort by for the listing */
    sortBy?: "dateModified" | "text";
  };
}

export interface LanguageUnderstanding_postLanguageunderstandingIgnorephraseParams {
  /** Language Code */
  languageCode: string;
  /** Request body containing phrases to be ignored */
  body: Schemas.IgnorePhrasesRequest;
}

export interface LanguageUnderstanding_postLanguageunderstandingIgnorephraseRemoveParams {
  /** Language Code */
  languageCode: string;
  /** Request body containing entities to be removed */
  body: Schemas.RemoveEntitiesRequest;
}

export interface LanguageUnderstanding_getLanguageunderstandingIgnoretopicParams {
  /** Language Code */
  languageCode: string;
  query?: {
    /** The page size for the listing. The max that will be returned is 200. */
    pageSize?: number;
    /** The page number for the listing */
    pageNumber?: number;
    /** The topic text filter applied to the listing */
    text?: string;
    /** The sort order for the listing */
    sortOrder?: "asc" | "desc";
    /** The field to sort by for the listing */
    sortBy?: "dateModified" | "text";
  };
}

export interface LanguageUnderstanding_postLanguageunderstandingIgnoretopicParams {
  /** Language Code */
  languageCode: string;
  /** Request body containing topics to be ignored */
  body: Schemas.IgnoreTopicsRequest;
}

export interface LanguageUnderstanding_postLanguageunderstandingIgnoretopicRemoveParams {
  /** Language Code */
  languageCode: string;
  /** Request body containing entities to be removed */
  body: Schemas.RemoveEntitiesRequest;
}

export interface LanguageUnderstanding_getLanguageunderstandingMinersParams {
  query?: {
    /** Type of miner, either intent or topic */
    minerType?: string;
  };
}

export interface LanguageUnderstanding_postLanguageunderstandingMinersParams {
  /** Details for creating a new miner resource. */
  body: Schemas.Miner;
}

export interface LanguageUnderstanding_getLanguageunderstandingMinerParams {
  /** Miner ID */
  minerId: string;
}

export interface LanguageUnderstanding_deleteLanguageunderstandingMinerParams {
  /** Miner ID */
  minerId: string;
}

export interface LanguageUnderstanding_getLanguageunderstandingMinerDraftsParams {
  /** Miner ID */
  minerId: string;
}

export interface LanguageUnderstanding_postLanguageunderstandingMinerDraftsParams {
  /** Miner ID */
  minerId: string;
  /** Details for creating draft resource */
  body: Schemas.Draft;
}

export interface LanguageUnderstanding_getLanguageunderstandingMinerDraftParams {
  /** Miner ID */
  minerId: string;
  /** Draft ID */
  draftId: string;
  query?: {
    /** Parameter to filter a specific intent. */
    draftIntentId?: string;
    /** Parameter to filter a specific topic. */
    draftTopicId?: string;
  };
}

export interface LanguageUnderstanding_patchLanguageunderstandingMinerDraftParams {
  /** Miner ID */
  minerId: string;
  /** Draft ID */
  draftId: string;
  body?: Schemas.DraftRequest;
}

export interface LanguageUnderstanding_deleteLanguageunderstandingMinerDraftParams {
  /** Miner ID */
  minerId: string;
  /** Draft ID */
  draftId: string;
}

export interface LanguageUnderstanding_postLanguageunderstandingMinerExecuteParams {
  /** Miner ID */
  minerId: string;
  body?: Schemas.MinerExecuteRequest;
}

export interface LanguageUnderstanding_getLanguageunderstandingMinerIntentsParams {
  /** Miner ID */
  minerId: string;
  query?: {
    /** Option to fetch utterances. */
    expand?: "phrases" | "utterances";
  };
}

export interface LanguageUnderstanding_getLanguageunderstandingMinerIntentParams {
  /** Miner ID */
  minerId: string;
  /** The ID of the intent to be retrieved. */
  intentId: string;
  query?: {
    /** Option to fetch utterances */
    expand?: "phrases" | "utterances";
  };
}

export interface LanguageUnderstanding_getLanguageunderstandingMinerTopicsParams {
  /** Miner ID */
  minerId: string;
}

export interface LanguageUnderstanding_getLanguageunderstandingMinerTopicParams {
  /** Miner ID */
  minerId: string;
  /** The ID of the topic to be retrieved. */
  topicId: string;
  query?: {
    /** Option to fetch phrases */
    expand?: "phrases" | "utterances";
  };
}

export interface LanguageUnderstanding_getLanguageunderstandingMinerTopicPhraseParams {
  /** Miner ID */
  minerId: string;
  /** The ID of the topic to be retrieved. */
  topicId: string;
  /** The ID of the phrase to be retrieved. */
  phraseId: string;
}

/**
 * Language Understanding API (40 operations).
 * Language Understanding
 * @see https://developer.genesys.cloud/organization/languageunderstanding/languageunderstanding-apis
 */
export class LanguageUnderstandingApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get all NLU Domains.
   *
   * `GET /api/v2/languageunderstanding/domains`
   * OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
   * Permissions (ANY): dialog:bot:view, languageUnderstanding:nluDomain:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains
   */
  async getLanguageunderstandingDomains(params: LanguageUnderstanding_getLanguageunderstandingDomainsParams = {}, options?: RequestOptions): Promise<Schemas.NluDomainListing> {
    return this.http.request<Schemas.NluDomainListing>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/domains",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an NLU Domain.
   *
   * `POST /api/v2/languageunderstanding/domains`
   * OAuth Scopes: dialog, language-understanding
   * Permissions (ANY): dialog:bot:add, languageUnderstanding:nluDomain:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains
   */
  async postLanguageunderstandingDomains(params: LanguageUnderstanding_postLanguageunderstandingDomainsParams, options?: RequestOptions): Promise<Schemas.NluDomain> {
    return this.http.request<Schemas.NluDomain>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/domains",
      body: params.body,
    });
  }

  /**
   * Find an NLU Domain.
   *
   * `GET /api/v2/languageunderstanding/domains/{domainId}`
   * OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
   * Permissions (ANY): dialog:bot:view, languageUnderstanding:nluDomain:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId-
   */
  async getLanguageunderstandingDomain(params: LanguageUnderstanding_getLanguageunderstandingDomainParams, options?: RequestOptions): Promise<Schemas.NluDomain> {
    return this.http.request<Schemas.NluDomain>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/domains/{domainId}",
      pathParams: { domainId: params.domainId },
    });
  }

  /**
   * Update an NLU Domain.
   *
   * `PATCH /api/v2/languageunderstanding/domains/{domainId}`
   * OAuth Scopes: dialog, language-understanding
   * Permissions (ANY): dialog:bot:edit, languageUnderstanding:nluDomain:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-languageunderstanding-domains--domainId-
   */
  async patchLanguageunderstandingDomain(params: LanguageUnderstanding_patchLanguageunderstandingDomainParams, options?: RequestOptions): Promise<Schemas.NluDomain> {
    return this.http.request<Schemas.NluDomain>({
      ...options,
      method: "PATCH",
      path: "/api/v2/languageunderstanding/domains/{domainId}",
      pathParams: { domainId: params.domainId },
      body: params.body,
    });
  }

  /**
   * Delete an NLU Domain.
   *
   * `DELETE /api/v2/languageunderstanding/domains/{domainId}`
   * OAuth Scopes: dialog, language-understanding
   * Permissions (ANY): dialog:bot:delete, languageUnderstanding:nluDomain:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-domains--domainId-
   */
  async deleteLanguageunderstandingDomain(params: LanguageUnderstanding_deleteLanguageunderstandingDomainParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/languageunderstanding/domains/{domainId}",
      pathParams: { domainId: params.domainId },
    });
  }

  /**
   * Get all feedback in the given NLU Domain Version.
   *
   * `GET /api/v2/languageunderstanding/domains/{domainId}/feedback`
   * OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
   * Permissions (ANY): dialog:bot:view, languageUnderstanding:feedback:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--feedback
   */
  async getLanguageunderstandingDomainFeedback(params: LanguageUnderstanding_getLanguageunderstandingDomainFeedbackParams, options?: RequestOptions): Promise<Schemas.NluFeedbackListing> {
    return this.http.request<Schemas.NluFeedbackListing>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/domains/{domainId}/feedback",
      pathParams: { domainId: params.domainId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { fields: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create feedback for the NLU Domain Version.
   *
   * `POST /api/v2/languageunderstanding/domains/{domainId}/feedback`
   * OAuth Scopes: dialog, language-understanding
   * Permissions (ANY): dialog:bot:add, languageUnderstanding:feedback:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--feedback
   */
  async postLanguageunderstandingDomainFeedback(params: LanguageUnderstanding_postLanguageunderstandingDomainFeedbackParams, options?: RequestOptions): Promise<Schemas.NluFeedbackResponse> {
    return this.http.request<Schemas.NluFeedbackResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/domains/{domainId}/feedback",
      pathParams: { domainId: params.domainId },
      body: params.body,
    });
  }

  /**
   * Find a Feedback
   *
   * `GET /api/v2/languageunderstanding/domains/{domainId}/feedback/{feedbackId}`
   * OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
   * Permissions (ANY): dialog:bot:view, languageUnderstanding:feedback:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--feedback--feedbackId-
   */
  async getLanguageunderstandingDomainFeedbackFeedbackId(params: LanguageUnderstanding_getLanguageunderstandingDomainFeedbackFeedbackIdParams, options?: RequestOptions): Promise<Schemas.NluFeedbackResponse> {
    return this.http.request<Schemas.NluFeedbackResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/domains/{domainId}/feedback/{feedbackId}",
      pathParams: { domainId: params.domainId, feedbackId: params.feedbackId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { fields: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Delete the feedback on the NLU Domain Version.
   *
   * `DELETE /api/v2/languageunderstanding/domains/{domainId}/feedback/{feedbackId}`
   * OAuth Scopes: dialog, language-understanding
   * Permissions (ANY): dialog:bot:delete, languageUnderstanding:feedback:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-domains--domainId--feedback--feedbackId-
   */
  async deleteLanguageunderstandingDomainFeedbackFeedbackId(params: LanguageUnderstanding_deleteLanguageunderstandingDomainFeedbackFeedbackIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/languageunderstanding/domains/{domainId}/feedback/{feedbackId}",
      pathParams: { domainId: params.domainId, feedbackId: params.feedbackId },
    });
  }

  /**
   * Get all NLU Domain Versions for a given Domain.
   *
   * `GET /api/v2/languageunderstanding/domains/{domainId}/versions`
   * OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
   * Permissions (ANY): dialog:botVersion:view, languageUnderstanding:nluDomainVersion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--versions
   */
  async getLanguageunderstandingDomainVersions(params: LanguageUnderstanding_getLanguageunderstandingDomainVersionsParams, options?: RequestOptions): Promise<Schemas.NluDomainVersionListing> {
    return this.http.request<Schemas.NluDomainVersionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/domains/{domainId}/versions",
      pathParams: { domainId: params.domainId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an NLU Domain Version.
   *
   * `POST /api/v2/languageunderstanding/domains/{domainId}/versions`
   * OAuth Scopes: dialog, language-understanding
   * Permissions (ANY): dialog:botVersion:add, languageUnderstanding:nluDomainVersion:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--versions
   */
  async postLanguageunderstandingDomainVersions(params: LanguageUnderstanding_postLanguageunderstandingDomainVersionsParams, options?: RequestOptions): Promise<Schemas.NluDomainVersion> {
    return this.http.request<Schemas.NluDomainVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/domains/{domainId}/versions",
      pathParams: { domainId: params.domainId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Find an NLU Domain Version.
   *
   * `GET /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}`
   * OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
   * Permissions (ANY): dialog:botVersion:view, languageUnderstanding:nluDomainVersion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId-
   */
  async getLanguageunderstandingDomainVersion(params: LanguageUnderstanding_getLanguageunderstandingDomainVersionParams, options?: RequestOptions): Promise<Schemas.NluDomainVersion> {
    return this.http.request<Schemas.NluDomainVersion>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}",
      pathParams: { domainId: params.domainId, domainVersionId: params.domainVersionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update an NLU Domain Version.
   *
   * `PUT /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}`
   * OAuth Scopes: dialog, language-understanding
   * Permissions (ANY): dialog:botVersion:edit, languageUnderstanding:nluDomainVersion:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId-
   */
  async putLanguageunderstandingDomainVersion(params: LanguageUnderstanding_putLanguageunderstandingDomainVersionParams, options?: RequestOptions): Promise<Schemas.NluDomainVersion> {
    return this.http.request<Schemas.NluDomainVersion>({
      ...options,
      method: "PUT",
      path: "/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}",
      pathParams: { domainId: params.domainId, domainVersionId: params.domainVersionId },
      body: params.body,
    });
  }

  /**
   * Delete an NLU Domain Version
   *
   * `DELETE /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}`
   * OAuth Scopes: dialog, language-understanding
   * Permissions (ANY): dialog:botVersion:delete, languageUnderstanding:nluDomainVersion:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId-
   */
  async deleteLanguageunderstandingDomainVersion(params: LanguageUnderstanding_deleteLanguageunderstandingDomainVersionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}",
      pathParams: { domainId: params.domainId, domainVersionId: params.domainVersionId },
    });
  }

  /**
   * Detect intent, entities, etc. in the submitted text using the specified NLU domain version.
   *
   * `POST /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/detect`
   * OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
   * Permissions (ANY): dialog:botVersion:view, languageUnderstanding:nluDomainVersion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId--detect
   */
  async postLanguageunderstandingDomainVersionDetect(params: LanguageUnderstanding_postLanguageunderstandingDomainVersionDetectParams, options?: RequestOptions): Promise<Schemas.NluDetectionResponse> {
    return this.http.request<Schemas.NluDetectionResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/detect",
      pathParams: { domainId: params.domainId, domainVersionId: params.domainVersionId },
      body: params.body,
    });
  }

  /**
   * Publish the draft NLU Domain Version.
   *
   * `POST /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/publish`
   * OAuth Scopes: dialog, language-understanding
   * Permissions (ANY): dialog:botVersion:add, languageUnderstanding:nluDomainVersion:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId--publish
   */
  async postLanguageunderstandingDomainVersionPublish(params: LanguageUnderstanding_postLanguageunderstandingDomainVersionPublishParams, options?: RequestOptions): Promise<Schemas.NluDomainVersion> {
    return this.http.request<Schemas.NluDomainVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/publish",
      pathParams: { domainId: params.domainId, domainVersionId: params.domainVersionId },
    });
  }

  /**
   * Retrieved quality report for the specified NLU Domain Version
   *
   * `GET /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/report`
   * OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
   * Permissions (ANY): dialog:botVersion:view, languageUnderstanding:nluDomainVersion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId--report
   */
  async getLanguageunderstandingDomainVersionReport(params: LanguageUnderstanding_getLanguageunderstandingDomainVersionReportParams, options?: RequestOptions): Promise<Schemas.NluDomainVersionQualityReport> {
    return this.http.request<Schemas.NluDomainVersionQualityReport>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/report",
      pathParams: { domainId: params.domainId, domainVersionId: params.domainVersionId },
    });
  }

  /**
   * Train the draft NLU Domain Version.
   *
   * `POST /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/train`
   * OAuth Scopes: dialog, language-understanding
   * Permissions (ANY): dialog:botVersion:edit, languageUnderstanding:nluDomainVersion:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId--train
   */
  async postLanguageunderstandingDomainVersionTrain(params: LanguageUnderstanding_postLanguageunderstandingDomainVersionTrainParams, options?: RequestOptions): Promise<Schemas.NluDomainVersionTrainingResponse> {
    return this.http.request<Schemas.NluDomainVersionTrainingResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/train",
      pathParams: { domainId: params.domainId, domainVersionId: params.domainVersionId },
    });
  }

  /**
   * Get list of all ignored phrases of the specified language code
   *
   * `GET /api/v2/languageunderstanding/ignorephrases/{languageCode}`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:ignoredPhrase:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-ignorephrases--languageCode-
   */
  async getLanguageunderstandingIgnorephrase(params: LanguageUnderstanding_getLanguageunderstandingIgnorephraseParams, options?: RequestOptions): Promise<Schemas.IgnoredMinedPhraseListing> {
    return this.http.request<Schemas.IgnoredMinedPhraseListing>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/ignorephrases/{languageCode}",
      pathParams: { languageCode: params.languageCode },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add phrases to the ignored phrases list
   *
   * `POST /api/v2/languageunderstanding/ignorephrases/{languageCode}`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:ignoredPhrase:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-ignorephrases--languageCode-
   */
  async postLanguageunderstandingIgnorephrase(params: LanguageUnderstanding_postLanguageunderstandingIgnorephraseParams, options?: RequestOptions): Promise<Schemas.IgnorePhrasesResponse> {
    return this.http.request<Schemas.IgnorePhrasesResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/ignorephrases/{languageCode}",
      pathParams: { languageCode: params.languageCode },
      body: params.body,
    });
  }

  /**
   * Delete ignored phrases
   *
   * `POST /api/v2/languageunderstanding/ignorephrases/{languageCode}/remove`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:ignoredPhrase:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-ignorephrases--languageCode--remove
   */
  async postLanguageunderstandingIgnorephraseRemove(params: LanguageUnderstanding_postLanguageunderstandingIgnorephraseRemoveParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/ignorephrases/{languageCode}/remove",
      pathParams: { languageCode: params.languageCode },
      body: params.body,
    });
  }

  /**
   * Get list of all ignored topics of the specified language code
   *
   * `GET /api/v2/languageunderstanding/ignoretopics/{languageCode}`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:ignoredTopic:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-ignoretopics--languageCode-
   */
  async getLanguageunderstandingIgnoretopic(params: LanguageUnderstanding_getLanguageunderstandingIgnoretopicParams, options?: RequestOptions): Promise<Schemas.IgnoredMinedTopicListing> {
    return this.http.request<Schemas.IgnoredMinedTopicListing>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/ignoretopics/{languageCode}",
      pathParams: { languageCode: params.languageCode },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Add topics to the ignored topics list
   *
   * `POST /api/v2/languageunderstanding/ignoretopics/{languageCode}`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:ignoredTopic:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-ignoretopics--languageCode-
   */
  async postLanguageunderstandingIgnoretopic(params: LanguageUnderstanding_postLanguageunderstandingIgnoretopicParams, options?: RequestOptions): Promise<Schemas.IgnoreTopicsResponse> {
    return this.http.request<Schemas.IgnoreTopicsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/ignoretopics/{languageCode}",
      pathParams: { languageCode: params.languageCode },
      body: params.body,
    });
  }

  /**
   * Delete ignored topics
   *
   * `POST /api/v2/languageunderstanding/ignoretopics/{languageCode}/remove`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:ignoredTopic:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-ignoretopics--languageCode--remove
   */
  async postLanguageunderstandingIgnoretopicRemove(params: LanguageUnderstanding_postLanguageunderstandingIgnoretopicRemoveParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/ignoretopics/{languageCode}/remove",
      pathParams: { languageCode: params.languageCode },
      body: params.body,
    });
  }

  /**
   * Retrieve the list of miners created.
   *
   * `GET /api/v2/languageunderstanding/miners`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:miner:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners
   */
  async getLanguageunderstandingMiners(params: LanguageUnderstanding_getLanguageunderstandingMinersParams = {}, options?: RequestOptions): Promise<Schemas.MinerListing> {
    return this.http.request<Schemas.MinerListing>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/miners",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a unique miner.
   *
   * `POST /api/v2/languageunderstanding/miners`
   * OAuth Scopes: language-understanding
   * Permissions (ALL): languageUnderstanding:miner:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-miners
   */
  async postLanguageunderstandingMiners(params: LanguageUnderstanding_postLanguageunderstandingMinersParams, options?: RequestOptions): Promise<Schemas.Miner> {
    return this.http.request<Schemas.Miner>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/miners",
      body: params.body,
    });
  }

  /**
   * Get information about a miner.
   *
   * `GET /api/v2/languageunderstanding/miners/{minerId}`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:miner:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId-
   */
  async getLanguageunderstandingMiner(params: LanguageUnderstanding_getLanguageunderstandingMinerParams, options?: RequestOptions): Promise<Schemas.Miner> {
    return this.http.request<Schemas.Miner>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/miners/{minerId}",
      pathParams: { minerId: params.minerId },
    });
  }

  /**
   * Delete a miner.
   *
   * `DELETE /api/v2/languageunderstanding/miners/{minerId}`
   * OAuth Scopes: language-understanding
   * Permissions (ALL): languageUnderstanding:miner:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-miners--minerId-
   */
  async deleteLanguageunderstandingMiner(params: LanguageUnderstanding_deleteLanguageunderstandingMinerParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/languageunderstanding/miners/{minerId}",
      pathParams: { minerId: params.minerId },
    });
  }

  /**
   * Retrieve the list of drafts created.
   *
   * `GET /api/v2/languageunderstanding/miners/{minerId}/drafts`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:draft:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--drafts
   */
  async getLanguageunderstandingMinerDrafts(params: LanguageUnderstanding_getLanguageunderstandingMinerDraftsParams, options?: RequestOptions): Promise<Schemas.DraftListing> {
    return this.http.request<Schemas.DraftListing>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/miners/{minerId}/drafts",
      pathParams: { minerId: params.minerId },
    });
  }

  /**
   * Create a new draft resource.
   *
   * `POST /api/v2/languageunderstanding/miners/{minerId}/drafts`
   * OAuth Scopes: language-understanding
   * Permissions (ALL): languageUnderstanding:draft:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-miners--minerId--drafts
   */
  async postLanguageunderstandingMinerDrafts(params: LanguageUnderstanding_postLanguageunderstandingMinerDraftsParams, options?: RequestOptions): Promise<Schemas.Draft> {
    return this.http.request<Schemas.Draft>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/miners/{minerId}/drafts",
      pathParams: { minerId: params.minerId },
      body: params.body,
    });
  }

  /**
   * Get information about a draft.
   *
   * `GET /api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:draft:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--drafts--draftId-
   */
  async getLanguageunderstandingMinerDraft(params: LanguageUnderstanding_getLanguageunderstandingMinerDraftParams, options?: RequestOptions): Promise<Schemas.Draft> {
    return this.http.request<Schemas.Draft>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}",
      pathParams: { minerId: params.minerId, draftId: params.draftId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Save information for the draft. Either topic draft or intent draft should be sent.
   *
   * `PATCH /api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}`
   * OAuth Scopes: language-understanding
   * Permissions (ALL): languageUnderstanding:draft:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-languageunderstanding-miners--minerId--drafts--draftId-
   */
  async patchLanguageunderstandingMinerDraft(params: LanguageUnderstanding_patchLanguageunderstandingMinerDraftParams, options?: RequestOptions): Promise<Schemas.Draft> {
    return this.http.request<Schemas.Draft>({
      ...options,
      method: "PATCH",
      path: "/api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}",
      pathParams: { minerId: params.minerId, draftId: params.draftId },
      body: params.body,
    });
  }

  /**
   * Delete a draft
   *
   * `DELETE /api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}`
   * OAuth Scopes: language-understanding
   * Permissions (ALL): languageUnderstanding:draft:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-miners--minerId--drafts--draftId-
   */
  async deleteLanguageunderstandingMinerDraft(params: LanguageUnderstanding_deleteLanguageunderstandingMinerDraftParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}",
      pathParams: { minerId: params.minerId, draftId: params.draftId },
    });
  }

  /**
   * Start the mining process. Specify date range pair with mediaType, queueIds, participantType for mining data from Genesys Cloud. Specify only uploadKey for mining through an external file.
   *
   * `POST /api/v2/languageunderstanding/miners/{minerId}/execute`
   * OAuth Scopes: language-understanding
   * Permissions (ALL): languageUnderstanding:miner:execute
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-miners--minerId--execute
   */
  async postLanguageunderstandingMinerExecute(params: LanguageUnderstanding_postLanguageunderstandingMinerExecuteParams, options?: RequestOptions): Promise<Schemas.Miner> {
    return this.http.request<Schemas.Miner>({
      ...options,
      method: "POST",
      path: "/api/v2/languageunderstanding/miners/{minerId}/execute",
      pathParams: { minerId: params.minerId },
      body: params.body,
    });
  }

  /**
   * Retrieve a list of mined intents.
   *
   * `GET /api/v2/languageunderstanding/miners/{minerId}/intents`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:minerIntent:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--intents
   */
  async getLanguageunderstandingMinerIntents(params: LanguageUnderstanding_getLanguageunderstandingMinerIntentsParams, options?: RequestOptions): Promise<Schemas.MinedIntentsListing> {
    return this.http.request<Schemas.MinedIntentsListing>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/miners/{minerId}/intents",
      pathParams: { minerId: params.minerId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get information about a mined intent
   *
   * `GET /api/v2/languageunderstanding/miners/{minerId}/intents/{intentId}`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:minerIntent:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--intents--intentId-
   */
  async getLanguageunderstandingMinerIntent(params: LanguageUnderstanding_getLanguageunderstandingMinerIntentParams, options?: RequestOptions): Promise<Schemas.MinerIntent> {
    return this.http.request<Schemas.MinerIntent>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/miners/{minerId}/intents/{intentId}",
      pathParams: { minerId: params.minerId, intentId: params.intentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieve a list of mined topics.
   *
   * `GET /api/v2/languageunderstanding/miners/{minerId}/topics`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:miner:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--topics
   */
  async getLanguageunderstandingMinerTopics(params: LanguageUnderstanding_getLanguageunderstandingMinerTopicsParams, options?: RequestOptions): Promise<Schemas.MinerTopicsListing> {
    return this.http.request<Schemas.MinerTopicsListing>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/miners/{minerId}/topics",
      pathParams: { minerId: params.minerId },
    });
  }

  /**
   * Retrieves details of a particular topic.
   *
   * `GET /api/v2/languageunderstanding/miners/{minerId}/topics/{topicId}`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:miner:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--topics--topicId-
   */
  async getLanguageunderstandingMinerTopic(params: LanguageUnderstanding_getLanguageunderstandingMinerTopicParams, options?: RequestOptions): Promise<Schemas.MinerTopic> {
    return this.http.request<Schemas.MinerTopic>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/miners/{minerId}/topics/{topicId}",
      pathParams: { minerId: params.minerId, topicId: params.topicId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieves utterances related to a phrase in a topic.
   *
   * `GET /api/v2/languageunderstanding/miners/{minerId}/topics/{topicId}/phrases/{phraseId}`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ALL): languageUnderstanding:miner:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--topics--topicId--phrases--phraseId-
   */
  async getLanguageunderstandingMinerTopicPhrase(params: LanguageUnderstanding_getLanguageunderstandingMinerTopicPhraseParams, options?: RequestOptions): Promise<Schemas.MinerTopicPhrase> {
    return this.http.request<Schemas.MinerTopicPhrase>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/miners/{minerId}/topics/{topicId}/phrases/{phraseId}",
      pathParams: { minerId: params.minerId, topicId: params.topicId, phraseId: params.phraseId },
    });
  }

  /**
   * Get Organization Configuration
   *
   * `GET /api/v2/languageunderstanding/settings`
   * OAuth Scopes: language-understanding, language-understanding:readonly
   * Permissions (ANY): languageUnderstanding:settings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-settings
   */
  async getLanguageunderstandingSettings(options?: RequestOptions): Promise<Schemas.NluOrganization> {
    return this.http.request<Schemas.NluOrganization>({
      ...options,
      method: "GET",
      path: "/api/v2/languageunderstanding/settings",
    });
  }

}
