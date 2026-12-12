/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Knowledge (knowledge)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Knowledge_postKnowledgeConnectionsParams {
  body: Schemas.ConnectionCreateRequest;
}

export interface Knowledge_getKnowledgeConnectionParams {
  /** Connection ID */
  connectionId: string;
  query?: {
    /** The specified entity attributes will be filled. Comma separated values expected. */
    expand?: "authenticationProperties"[];
  };
}

export interface Knowledge_patchKnowledgeConnectionParams {
  /** Connection ID */
  connectionId: string;
  body?: Schemas.ConnectionUpdateRequest;
}

export interface Knowledge_deleteKnowledgeConnectionParams {
  /** Connection ID */
  connectionId: string;
}

export interface Knowledge_getKnowledgeConnectionOptionsParams {
  /** Connection ID */
  connectionId: string;
  query?: {
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of results per page. Minimum: 25, Maximum: 500. */
    pageSize?: string;
    /** The id of the parent option whose children to be listed. */
    parentId?: string;
  };
}

export interface Knowledge_postKnowledgeDocumentuploadsParams {
  /** query */
  body: Schemas.UploadUrlRequest;
}

export interface Knowledge_postKnowledgeGuestSessionsParams {
  body: Schemas.KnowledgeGuestSession;
}

export interface Knowledge_getKnowledgeGuestSessionCategoriesParams {
  /** Knowledge guest session ID. */
  sessionId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** If specified, retrieves the children categories by parent category ID. */
    parentId?: string;
    /** If specified, retrieves only the root categories. */
    isRoot?: boolean;
    /** Filter to return the categories that starts with the given category name. */
    name?: string;
    /** Name: sort by category names alphabetically; Hierarchy: sort by the full path of hierarchical category names alphabetically */
    sortBy?: "Name" | "Hierarchy";
    /** The specified entity attribute will be filled. Supported value:"Ancestors": every ancestors will be filled via the parent attribute recursively,but only the id, name, parentId will be present for the ancestors. */
    expand?: string;
    /** If specified, retrieves the number of documents related to category. */
    includeDocumentCount?: boolean;
  };
}

export interface Knowledge_getKnowledgeGuestSessionDocumentsParams {
  /** Knowledge guest session ID. */
  sessionId: string;
  query?: {
    /** If specified, retrieves documents associated with category ids, comma separated values expected. */
    categoryId?: string[];
    /** Number of entities to return. Maximum of 200. */
    pageSize?: number;
  };
}

export interface Knowledge_postKnowledgeGuestSessionDocumentsAnswersParams {
  /** Knowledge guest session ID. */
  sessionId: string;
  body: Schemas.KnowledgeDocumentsAnswerFilter;
}

export interface Knowledge_postKnowledgeGuestSessionDocumentsPresentationsParams {
  /** Knowledge guest session ID. */
  sessionId: string;
  body?: Schemas.KnowledgeGuestDocumentPresentation;
}

export interface Knowledge_postKnowledgeGuestSessionDocumentsSearchParams {
  /** Knowledge guest session ID. */
  sessionId: string;
  body?: Schemas.KnowledgeDocumentGuestSearchRequest;
  query?: {
    /** Fields, if any, to expand for each document in the search result matching the query. */
    expand?: ("documentVariations" | "documentAlternatives" | "knowledgeBaseLanguageCode")[];
  };
}

export interface Knowledge_postKnowledgeGuestSessionDocumentsSearchSuggestionsParams {
  /** Knowledge guest session ID. */
  sessionId: string;
  body?: Schemas.KnowledgeGuestDocumentSuggestionRequest;
}

export interface Knowledge_patchKnowledgeGuestSessionDocumentsSearchSearchIdParams {
  /** Knowledge guest session ID. */
  sessionId: string;
  /** Search Result ID */
  searchId: string;
  body: Schemas.SearchUpdateRequest;
}

export interface Knowledge_getKnowledgeGuestSessionDocumentParams {
  /** Knowledge guest session ID. */
  sessionId: string;
  /** Document ID */
  documentId: string;
}

export interface Knowledge_postKnowledgeGuestSessionDocumentCopiesParams {
  /** Knowledge guest session ID. */
  sessionId: string;
  /** Document ID */
  documentId: string;
  body?: Schemas.KnowledgeGuestDocumentCopy;
}

export interface Knowledge_postKnowledgeGuestSessionDocumentFeedbackParams {
  /** Knowledge guest session ID. */
  sessionId: string;
  /** Document ID. */
  documentId: string;
  body?: Schemas.KnowledgeGuestDocumentFeedback;
}

export interface Knowledge_postKnowledgeGuestSessionDocumentViewsParams {
  /** Knowledge guest session ID. */
  sessionId: string;
  /** Document ID */
  documentId: string;
  body?: Schemas.KnowledgeGuestDocumentView;
}

export interface Knowledge_getKnowledgeIntegrationOptionsParams {
  /** Integration ID */
  integrationId: string;
  query?: {
    /** Narrowing down filtering option results by knowledge base. */
    knowledgeBaseIds?: string[];
  };
}

export interface Knowledge_getKnowledgeKnowledgebasesParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 100. Deprecated in favour of pageSize */
    limit?: string;
    /** Number of entities to return. Maximum of 100. */
    pageSize?: string;
    /** Filter by Name. */
    name?: string;
    /** Filter by core language. */
    coreLanguage?: "en-US" | "en-UK" | "en-AU" | "en-CA" | "en-HK" | "en-IN" | "en-IE" | "en-NZ" | "en-PH" | "en-SG" | "en-ZA" | "de-DE" | "de-AT" | "de-CH" | "es-AR" | "es-CO" | "es-MX" | "es-US" | "es-ES" | "fr-FR" | "fr-BE" | "fr-CA" | "fr-CH" | "pt-BR" | "pt-PT" | "nl-NL" | "nl-BE" | "it-IT" | "ca-ES" | "tr-TR" | "sv-SE" | "fi-FI" | "nb-NO" | "da-DK" | "ja-JP" | "ar-AE" | "zh-CN" | "zh-TW" | "zh-HK" | "ko-KR" | "pl-PL" | "hi-IN" | "th-TH" | "hu-HU" | "vi-VN" | "uk-UA" | "cs-CZ" | "fil-PH" | "ms-MY" | "he-IL" | "el-GR" | "ar-SA";
    /** Filter by published status. */
    published?: boolean;
    /** Sort by. */
    sortBy?: "Name" | "Date";
    /** Sort Order. */
    sortOrder?: "ASC" | "ascending" | "DESC" | "descending";
  };
}

export interface Knowledge_postKnowledgeKnowledgebasesParams {
  body: Schemas.KnowledgeBaseCreateRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
}

export interface Knowledge_patchKnowledgeKnowledgebaseParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.KnowledgeBaseUpdateRequest;
}

export interface Knowledge_deleteKnowledgeKnowledgebaseParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
}

export interface Knowledge_getKnowledgeKnowledgebaseCategoriesParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** If specified, retrieves the children categories by parent category ID. */
    parentId?: string;
    /** If specified, retrieves only the root categories. */
    isRoot?: boolean;
    /** Filter to return the categories that starts with the given category name. */
    name?: string;
    /** Name: sort by category names alphabetically; Hierarchy: sort by the full path of hierarchical category names alphabetically */
    sortBy?: "Name" | "Hierarchy";
    /** The specified entity attribute will be filled. Supported value:"Ancestors": every ancestors will be filled via the parent attribute recursively,but only the id, name, parentId will be present for the ancestors. */
    expand?: string;
    /** If specified, retrieves the number of documents related to category. */
    includeDocumentCount?: boolean;
  };
}

export interface Knowledge_postKnowledgeKnowledgebaseCategoriesParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.CategoryCreateRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseCategoryParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Category ID */
  categoryId: string;
}

export interface Knowledge_patchKnowledgeKnowledgebaseCategoryParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Category ID */
  categoryId: string;
  body: Schemas.CategoryUpdateRequest;
}

export interface Knowledge_deleteKnowledgeKnowledgebaseCategoryParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Category ID */
  categoryId: string;
}

export interface Knowledge_postKnowledgeKnowledgebaseChunksSearchParams {
  /** Knowledge Base ID */
  knowledgeBaseId: string;
  body?: Schemas.KnowledgeDocumentChunkRequest;
}

export interface Knowledge_patchKnowledgeKnowledgebaseChunksSearchSearchIdParams {
  /** Knowledge Base ID */
  knowledgeBaseId: string;
  /** Unique identifier of search request */
  searchId: string;
  body?: Schemas.ChunkSearchRegisterRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseDocumentsParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Retrieves the documents modified in specified date and time range. If the after and before cursor parameters are within this interval, it would return valid data, otherwise it throws an error.The dates in the interval are represented in ISO-8601 format: YYYY-MM-DDThh:mm:ssZ/YYYY-MM-DDThh:mm:ssZ */
    interval?: string;
    /** Retrieves the specified documents, comma separated values expected. */
    documentId?: string[];
    /** If specified, retrieves documents associated with category ids, comma separated values expected. */
    categoryId?: string[];
    /** Works along with 'categoryId' query parameter. If specified, retrieves documents associated with category ids and its children categories. */
    includeSubcategories?: boolean;
    /** If includeDrafts is true, Documents in the draft state are also returned in the response. */
    includeDrafts?: boolean;
    /** If specified, retrieves documents associated with label ids, comma separated values expected. */
    labelIds?: string[];
    /** The specified entity attributes will be filled. Comma separated values expected. */
    expand?: ("category" | "labels")[];
    /** If specified, retrieves documents associated with external ids, comma separated values expected. */
    externalIds?: string[];
  };
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentsParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.KnowledgeDocumentReq;
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentsAnswersParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.KnowledgeDocumentsAnswerFilter;
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentsBulkRemoveParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.KnowledgeDocumentBulkRemoveRequest;
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentsBulkUpdateParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.KnowledgeDocumentBulkUpdateRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseDocumentsFeedbackParams {
  /** Knowledge base ID. */
  knowledgeBaseId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** If true, only feedback records that have comment are returned. If false, feedback records with and without comment are returned. Default: false. */
    onlyCommented?: boolean;
    /** Document version ID to filter by. Supported only if onlyCommented=true is set. */
    documentVersionId?: string;
    /** Document variation ID to filter by. Supported only if onlyCommented=true is set. */
    documentVariationId?: string;
    /** Application type to filter by. Supported only if onlyCommented=true is set. */
    appType?: "Assistant" | "BotFlow" | "MessengerKnowledgeApp" | "SmartAdvisor" | "SupportCenter";
    /** Query type to filter by. Supported only if onlyCommented=true is set. */
    queryType?: "Unknown" | "Article" | "AutoSearch" | "Category" | "ManualSearch" | "Recommendation" | "Suggestion" | "ExpandedArticle";
    /** The ID of the user, who created the feedback, to filter by. Supported only if onlyCommented=true is set. */
    userId?: string;
    /** Queue ID to filter by. Supported only if onlyCommented=true is set. */
    queueId?: string;
    /** State to filter by. Supported only if onlyCommented=true is set. Default: Final */
    state?: "All" | "Draft" | "Final";
  };
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentsPresentationsParams {
  /** Knowledge base ID. */
  knowledgeBaseId: string;
  body?: Schemas.KnowledgeDocumentPresentation;
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentsQueryParams {
  /** Knowledge Base ID */
  knowledgeBaseId: string;
  body?: Schemas.KnowledgeDocumentQuery;
  query?: {
    /** Fields, if any, to expand for each document in the search result matching the query. */
    expand?: ("documentVariations" | "documentAlternatives" | "knowledgeBaseLanguageCode" | "variationChunks")[];
  };
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentsSearchParams {
  /** The ID of knowledge base containing the documents to query. */
  knowledgeBaseId: string;
  body?: Schemas.KnowledgeDocumentSearchRequest;
  query?: {
    /** Fields, if any, to expand for each document in the search result matching the query. */
    expand?: ("documentVariations" | "documentAlternatives" | "knowledgeBaseLanguageCode" | "variationChunks")[];
  };
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentsSearchSuggestionsParams {
  /** The ID of knowledge base containing the documents to query. */
  knowledgeBaseId: string;
  body?: Schemas.KnowledgeDocumentSuggestionRequest;
}

export interface Knowledge_patchKnowledgeKnowledgebaseDocumentsSearchSearchIdParams {
  /** The ID of knowledge base containing the documents to query. */
  knowledgeBaseId: string;
  /** Search Result ID */
  searchId: string;
  body?: Schemas.SearchUpdateRequest;
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentsVersionsBulkAddParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.KnowledgeDocumentBulkVersionAddRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseDocumentParams {
  /** Knowledge base ID. */
  knowledgeBaseId: string;
  /** Document ID. */
  documentId: string;
  query?: {
    /** The specified entity attributes will be filled. Comma separated values expected. Max No. of variations that can be returned on expand is 20. */
    expand?: ("category" | "labels" | "variations")[];
    /** "when state is "Draft", draft version of the document is returned,otherwise by default published version is returned in the response. */
    state?: "Draft" | "Published";
  };
}

export interface Knowledge_patchKnowledgeKnowledgebaseDocumentParams {
  /** Knowledge base ID. */
  knowledgeBaseId: string;
  /** Document ID. */
  documentId: string;
  body: Schemas.KnowledgeDocumentReq;
}

export interface Knowledge_deleteKnowledgeKnowledgebaseDocumentParams {
  /** Knowledge base ID. */
  knowledgeBaseId: string;
  /** Document ID. */
  documentId: string;
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentCopiesParams {
  /** Knowledge base ID. */
  knowledgeBaseId: string;
  /** Document ID. */
  documentId: string;
  body?: Schemas.KnowledgeDocumentCopy;
}

export interface Knowledge_getKnowledgeKnowledgebaseDocumentFeedbackParams {
  /** Knowledge base ID. */
  knowledgeBaseId: string;
  /** Document ID. */
  documentId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** If true, only feedback records that have comment are returned. If false, feedback records with and without comment are returned. Default: false. */
    onlyCommented?: boolean;
    /** Document version ID to filter by. Supported only if onlyCommented=true is set. */
    documentVersionId?: string;
    /** Document variation ID to filter by. Supported only if onlyCommented=true is set. */
    documentVariationId?: string;
    /** Application type to filter by. Supported only if onlyCommented=true is set. */
    appType?: "Assistant" | "BotFlow" | "MessengerKnowledgeApp" | "SmartAdvisor" | "SupportCenter";
    /** Query type to filter by. Supported only if onlyCommented=true is set. */
    queryType?: "Unknown" | "Article" | "AutoSearch" | "Category" | "ManualSearch" | "Recommendation" | "Suggestion" | "ExpandedArticle";
    /** The ID of the user, who created the feedback, to filter by. Supported only if onlyCommented=true is set. */
    userId?: string;
    /** Queue ID to filter by. Supported only if onlyCommented=true is set. */
    queueId?: string;
    /** State to filter by. Supported only if onlyCommented=true is set. Default: Final */
    state?: "All" | "Draft" | "Final";
  };
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentFeedbackParams {
  /** Knowledge base ID. */
  knowledgeBaseId: string;
  /** Document ID. */
  documentId: string;
  body?: Schemas.KnowledgeDocumentFeedback;
}

export interface Knowledge_getKnowledgeKnowledgebaseDocumentFeedbackFeedbackIdParams {
  /** Knowledge base ID. */
  knowledgeBaseId: string;
  /** Document ID. */
  documentId: string;
  /** Feedback ID. */
  feedbackId: string;
}

export interface Knowledge_patchKnowledgeKnowledgebaseDocumentFeedbackFeedbackIdParams {
  /** Knowledge base ID. */
  knowledgeBaseId: string;
  /** Document ID. */
  documentId: string;
  /** Feedback ID. */
  feedbackId: string;
  body?: Schemas.KnowledgeDocumentFeedbackUpdateRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseDocumentVariationsParams {
  /** Globally unique identifier for the knowledge base. */
  knowledgeBaseId: string;
  /** Globally unique identifier for the document. */
  documentId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** The state of the document. */
    documentState?: "Draft" | "Published";
    /** The specified entity attributes will be filled. Comma separated values expected. */
    expand?: "contentUrl"[];
  };
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentVariationsParams {
  /** Globally unique identifier for the knowledge base. */
  knowledgeBaseId: string;
  /** Globally unique identifier for the document. */
  documentId: string;
  body: Schemas.DocumentVariationRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseDocumentVariationParams {
  /** Globally unique identifier for a document variation. */
  documentVariationId: string;
  /** Globally unique identifier for a document. */
  documentId: string;
  /** Globally unique identifier for a knowledge base. */
  knowledgeBaseId: string;
  query?: {
    /** The state of the document. */
    documentState?: "Draft" | "Published";
    /** The specified entity attributes will be filled. Comma separated values expected. */
    expand?: "contentUrl"[];
  };
}

export interface Knowledge_patchKnowledgeKnowledgebaseDocumentVariationParams {
  /** Globally unique identifier for a document variation. */
  documentVariationId: string;
  /** Globally unique identifier for a document. */
  documentId: string;
  /** Globally unique identifier for a knowledge base. */
  knowledgeBaseId: string;
  body: Schemas.DocumentVariationRequest;
}

export interface Knowledge_deleteKnowledgeKnowledgebaseDocumentVariationParams {
  /** Globally unique identifier for a document variation. */
  documentVariationId: string;
  /** Globally unique identifier for a document. */
  documentId: string;
  /** Globally unique identifier for a knowledge base. */
  knowledgeBaseId: string;
}

export interface Knowledge_getKnowledgeKnowledgebaseDocumentVersionsParams {
  /** Globally unique identifier for the knowledge base. */
  knowledgeBaseId: string;
  /** Globally unique identifier for the document. */
  documentId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** The specified entity attributes will be filled. Comma separated values expected. */
    expand?: ("category" | "labels")[];
  };
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentVersionsParams {
  /** Globally unique identifier for the knowledge base. */
  knowledgeBaseId: string;
  /** Globally unique identifier for the document. */
  documentId: string;
  body: Schemas.KnowledgeDocumentVersion;
}

export interface Knowledge_getKnowledgeKnowledgebaseDocumentVersionParams {
  /** Globally unique identifier for the knowledge base. */
  knowledgeBaseId: string;
  /** Globally unique identifier for the document. */
  documentId: string;
  /** Globally unique identifier for the document version. */
  versionId: string;
  query?: {
    /** The specified entity attributes will be filled. Comma separated values expected. */
    expand?: ("category" | "labels")[];
  };
}

export interface Knowledge_getKnowledgeKnowledgebaseDocumentVersionVariationsParams {
  /** Globally unique identifier for the knowledge base. */
  knowledgeBaseId: string;
  /** Globally unique identifier for the document. */
  documentId: string;
  /** Globally unique identifier for the document version. */
  versionId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
  };
}

export interface Knowledge_getKnowledgeKnowledgebaseDocumentVersionVariationParams {
  /** Globally unique identifier for the knowledge base. */
  knowledgeBaseId: string;
  /** Globally unique identifier for the document. */
  documentId: string;
  /** Globally unique identifier for the document version. */
  versionId: string;
  /** Globally unique identifier for the document version variation. */
  variationId: string;
}

export interface Knowledge_postKnowledgeKnowledgebaseDocumentViewsParams {
  /** Knowledge base ID. */
  knowledgeBaseId: string;
  /** Document ID. */
  documentId: string;
  body?: Schemas.KnowledgeDocumentView;
}

export interface Knowledge_postKnowledgeKnowledgebaseExportJobsParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.KnowledgeExportJobRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseExportJobParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Export job ID */
  exportJobId: string;
}

export interface Knowledge_deleteKnowledgeKnowledgebaseExportJobParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Export job ID */
  exportJobId: string;
}

export interface Knowledge_postKnowledgeKnowledgebaseImportJobsParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.KnowledgeImportJobRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseImportJobParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Import job ID */
  importJobId: string;
  query?: {
    /** If expand contains 'urls' downloadURL and failedEntitiesURL will be filled. */
    expand?: "urls"[];
  };
}

export interface Knowledge_patchKnowledgeKnowledgebaseImportJobParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Import job ID */
  importJobId: string;
  body: Schemas.ImportStatusRequest;
}

export interface Knowledge_deleteKnowledgeKnowledgebaseImportJobParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Import job ID */
  importJobId: string;
}

export interface Knowledge_getKnowledgeKnowledgebaseLabelsParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Filter to return the labels that contains the given phrase in the name. */
    name?: string;
    /** If specified, retrieves the number of documents related to label. */
    includeDocumentCount?: boolean;
  };
}

export interface Knowledge_postKnowledgeKnowledgebaseLabelsParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.LabelCreateRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseLabelParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Label ID */
  labelId: string;
}

export interface Knowledge_patchKnowledgeKnowledgebaseLabelParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Label ID */
  labelId: string;
  body: Schemas.LabelUpdateRequest;
}

export interface Knowledge_deleteKnowledgeKnowledgebaseLabelParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Label ID */
  labelId: string;
}

export interface Knowledge_getKnowledgeKnowledgebaseOperationsParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** If specified, retrieves operations associated with user ids, comma separated values expected. */
    userId?: string[];
    /** If specified, retrieves operations with specified operation type, comma separated values expected. */
    type?: ("Export" | "Import" | "Parse" | "Sync")[];
    /** If specified, retrieves operations with specified operation status, comma separated values expected. */
    status?: string[];
    /** Retrieves the operations modified in specified date and time range. If the after and before cursor parameters are within this interval, it would return valid data, otherwise it throws an error.The dates in the interval are represented in ISO-8601 format: YYYY-MM-DDThh:mm:ssZ/YYYY-MM-DDThh:mm:ssZ */
    interval?: string;
    /** If specified, retrieves operations associated with source ids, comma separated values expected. */
    sourceId?: string[];
  };
}

export interface Knowledge_getKnowledgeKnowledgebaseOperationsUsersQueryParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
}

export interface Knowledge_postKnowledgeKnowledgebaseParseJobsParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.KnowledgeParseJobRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseParseJobParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Parse job ID */
  parseJobId: string;
  query?: {
    /** If expand contains 'urls' downloadURL and failedEntitiesURL will be filled. */
    expand?: "urls"[];
  };
}

export interface Knowledge_patchKnowledgeKnowledgebaseParseJobParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Parse job ID */
  parseJobId: string;
  body: Schemas.KnowledgeParseJobRequestPatch;
}

export interface Knowledge_postKnowledgeKnowledgebaseParseJobImportParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Parse job ID */
  parseJobId: string;
  body: Schemas.KnowledgeParseJobRequestImport;
}

export interface Knowledge_getKnowledgeKnowledgebaseSourcesParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  query?: {
    /** If specified, retrieves integration sources with specified integration type. */
    type?: "Salesforce" | "ServiceNow";
    /** The specified entity attributes will be filled. Comma separated values expected. */
    expand?: "lastsync"[];
    /** If specified, retrieves integration sources with specified IDs. */
    ids?: string[];
  };
}

export interface Knowledge_postKnowledgeKnowledgebaseSourcesSalesforceParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.SalesforceSourceRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseSourcesSalesforceSourceIdParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Source ID */
  sourceId: string;
  query?: {
    /** The specified entity attributes will be filled. Comma separated values expected. */
    expand?: "lastsync"[];
  };
}

export interface Knowledge_putKnowledgeKnowledgebaseSourcesSalesforceSourceIdParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Source ID */
  sourceId: string;
  body: Schemas.SalesforceSourceRequest;
}

export interface Knowledge_deleteKnowledgeKnowledgebaseSourcesSalesforceSourceIdParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Source ID */
  sourceId: string;
}

export interface Knowledge_postKnowledgeKnowledgebaseSourcesSalesforceSourceIdSyncParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Source ID */
  sourceId: string;
  body?: Schemas.KnowledgeSyncRequest;
}

export interface Knowledge_postKnowledgeKnowledgebaseSourcesServicenowParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.ServiceNowSourceRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseSourcesServicenowSourceIdParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Source ID */
  sourceId: string;
  query?: {
    /** The specified entity attributes will be filled. Comma separated values expected. */
    expand?: "lastsync"[];
  };
}

export interface Knowledge_putKnowledgeKnowledgebaseSourcesServicenowSourceIdParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Source ID */
  sourceId: string;
  body: Schemas.ServiceNowSourceRequest;
}

export interface Knowledge_deleteKnowledgeKnowledgebaseSourcesServicenowSourceIdParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Source ID */
  sourceId: string;
}

export interface Knowledge_postKnowledgeKnowledgebaseSourcesServicenowSourceIdSyncParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Source ID */
  sourceId: string;
  body?: Schemas.KnowledgeSyncRequest;
}

export interface Knowledge_postKnowledgeKnowledgebaseSynchronizeJobsParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  body: Schemas.KnowledgeSyncJobRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseSynchronizeJobParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Synchronization job ID */
  syncJobId: string;
}

export interface Knowledge_patchKnowledgeKnowledgebaseSynchronizeJobParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Synchronization job ID */
  syncJobId: string;
  body: Schemas.SyncStatusRequest;
}

export interface Knowledge_deleteKnowledgeKnowledgebaseSynchronizeJobParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Synchronization job ID */
  syncJobId: string;
}

export interface Knowledge_getKnowledgeKnowledgebaseUnansweredGroupsParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  query?: {
    /** The app value to be used for filtering phrases. */
    app?: "SupportCenter" | "MessengerKnowledgeApp" | "BotFlow" | "Assistant" | "SmartAdvisor";
    /** The start date to be used for filtering phrases. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    dateStart?: string;
    /** The end date to be used for filtering phrases. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    dateEnd?: string;
  };
}

export interface Knowledge_getKnowledgeKnowledgebaseUnansweredGroupParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** The ID of the group to be retrieved. */
  groupId: string;
  query?: {
    /** The app value to be used for filtering phrases. */
    app?: "SupportCenter" | "MessengerKnowledgeApp" | "BotFlow" | "Assistant" | "SmartAdvisor";
    /** The start date to be used for filtering phrases. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    dateStart?: string;
    /** The end date to be used for filtering phrases. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    dateEnd?: string;
  };
}

export interface Knowledge_getKnowledgeKnowledgebaseUnansweredGroupPhrasegroupParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** The ID of the group to be retrieved. */
  groupId: string;
  /** The ID of the phraseGroup to be retrieved. */
  phraseGroupId: string;
  query?: {
    /** The app value to be used for filtering phrases. */
    app?: "SupportCenter" | "MessengerKnowledgeApp" | "BotFlow" | "Assistant" | "SmartAdvisor";
    /** The start date to be used for filtering phrases. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    dateStart?: string;
    /** The end date to be used for filtering phrases. Dates are represented as an ISO-8601 string. For example: yyyy-MM-dd */
    dateEnd?: string;
  };
}

export interface Knowledge_patchKnowledgeKnowledgebaseUnansweredGroupPhrasegroupParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** The ID of the group to be updated. */
  groupId: string;
  /** The ID of the phraseGroup to be updated. */
  phraseGroupId: string;
  /** Request body of the update unanswered group endpoint. */
  body: Schemas.UnansweredPhraseGroupPatchRequestBody;
}

export interface Knowledge_postKnowledgeKnowledgebaseUploadsUrlsJobsParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** uploadRequest */
  body: Schemas.CreateUploadSourceUrlJobRequest;
}

export interface Knowledge_getKnowledgeKnowledgebaseUploadsUrlsJobParams {
  /** Knowledge base ID */
  knowledgeBaseId: string;
  /** Upload job ID */
  jobId: string;
}

export interface Knowledge_postKnowledgeSearchParams {
  body?: Schemas.KnowledgeSourcesSearchRequest;
}

export interface Knowledge_postKnowledgeSearchPreviewParams {
  body?: Schemas.KnowledgeSearchPreviewRequest;
}

export interface Knowledge_getKnowledgeSettingsParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
    /** Knowledge setting name to search upon. */
    name?: string;
    /** Source ID to filter knowledge settings by. */
    sourceId?: string;
    /** Field to sort the knowledge settings on. */
    sortBy?: "dateModified" | "name";
    /** Sorting order for knowledge settings. */
    sortOrder?: "Asc" | "Desc";
  };
}

export interface Knowledge_postKnowledgeSettingsParams {
  body?: Schemas.KnowledgeSettingsRequest;
}

export interface Knowledge_getKnowledgeSettingParams {
  /** Knowledge Setting ID. */
  knowledgeSettingId: string;
}

export interface Knowledge_patchKnowledgeSettingParams {
  /** Knowledge Setting ID. */
  knowledgeSettingId: string;
  body: Schemas.KnowledgeSettingsRequest;
}

export interface Knowledge_deleteKnowledgeSettingParams {
  /** Knowledge Setting ID. */
  knowledgeSettingId: string;
}

export interface Knowledge_getKnowledgeSourcesParams {
  query?: {
    /** Optional fields to expand for the Source. */
    expand?: ("lastSync" | "connection")[];
  };
}

export interface Knowledge_postKnowledgeSourcesParams {
  body: Schemas.V3SourceCreateRequest;
}

export interface Knowledge_postKnowledgeSourcesFilesCountsParams {
  body?: Schemas.V3SourceFileCountsRequest;
}

export interface Knowledge_getKnowledgeSourcesSynchronizationsParams {
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
  };
}

export interface Knowledge_getKnowledgeSourcesTagsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Number of items per page. Maximum is 200. */
    pageSize?: number;
    /** Optional substring filter for tag names. */
    tagName?: string;
    /** Optional comma-separated source IDs to scope tags. */
    sourceIds?: string;
  };
}

export interface Knowledge_getKnowledgeSourcesTagsGroupedParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Number of items per page. Maximum is 200. */
    pageSize?: number;
    /** Optional substring filter for tag names. */
    tagName?: string;
  };
}

export interface Knowledge_getKnowledgeSourceParams {
  /** Source ID */
  sourceId: string;
  query?: {
    /** Optional fields to expand for the Source. */
    expand?: ("lastSync" | "filterDetails" | "connection")[];
  };
}

export interface Knowledge_putKnowledgeSourceParams {
  /** Source ID */
  sourceId: string;
  body: Schemas.V3SourceUpdateRequest;
}

export interface Knowledge_deleteKnowledgeSourceParams {
  /** Source ID */
  sourceId: string;
}

export interface Knowledge_getKnowledgeSourceSynchronizationsParams {
  /** Source ID */
  sourceId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
  };
}

export interface Knowledge_postKnowledgeSourceSynchronizationsParams {
  /** Source ID */
  sourceId: string;
  body?: Schemas.V3StartManualSyncRequest;
}

export interface Knowledge_getKnowledgeSourceSynchronizationParams {
  /** Source ID */
  sourceId: string;
  /** Synchronization ID */
  synchronizationId: string;
}

export interface Knowledge_patchKnowledgeSourceSynchronizationParams {
  /** Source ID */
  sourceId: string;
  /** Synchronization ID */
  synchronizationId: string;
  body: Schemas.V3SynchronizationUpdateRequest;
}

export interface Knowledge_getKnowledgeSourceSynchronizationDeletionsParams {
  /** Source ID */
  sourceId: string;
  /** Synchronization ID */
  synchronizationId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
  };
}

export interface Knowledge_postKnowledgeSourceSynchronizationDeletionsParams {
  /** Source ID */
  sourceId: string;
  /** Synchronization ID */
  synchronizationId: string;
  body: Schemas.V3SynchronizationFileDeletionRequest;
}

export interface Knowledge_getKnowledgeSourceSynchronizationDeletionParams {
  /** Source ID */
  sourceId: string;
  /** Synchronization ID */
  synchronizationId: string;
  /** File ID */
  fileId: string;
}

export interface Knowledge_deleteKnowledgeSourceSynchronizationDeletionParams {
  /** Source ID */
  sourceId: string;
  /** Synchronization ID */
  synchronizationId: string;
  /** File ID */
  fileId: string;
}

export interface Knowledge_getKnowledgeSourceSynchronizationUploadsParams {
  /** Source ID */
  sourceId: string;
  /** Synchronization ID */
  synchronizationId: string;
  query?: {
    /** The cursor that points to the start of the set of entities that has been returned. */
    before?: string;
    /** The cursor that points to the end of the set of entities that has been returned. */
    after?: string;
    /** Number of entities to return. Maximum of 200. */
    pageSize?: string;
  };
}

export interface Knowledge_postKnowledgeSourceSynchronizationUploadsParams {
  /** Source ID */
  sourceId: string;
  /** Synchronization ID */
  synchronizationId: string;
  body: Schemas.V3SynchronizationUploadUrlRequest;
}

export interface Knowledge_getKnowledgeSourceSynchronizationUploadParams {
  /** Source ID */
  sourceId: string;
  /** Synchronization ID */
  synchronizationId: string;
  /** File ID */
  fileId: string;
}

export interface Knowledge_deleteKnowledgeSourceSynchronizationUploadParams {
  /** Source ID */
  sourceId: string;
  /** Synchronization ID */
  synchronizationId: string;
  /** File ID */
  fileId: string;
}

/**
 * Knowledge API (130 operations).
 * Knowledge administration and search
 */
export class KnowledgeApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get connections
   *
   * `GET /api/v2/knowledge/connections`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:connection:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-connections
   */
  async getKnowledgeConnections(options?: RequestOptions): Promise<Schemas.ConnectionListing> {
    return this.http.request<Schemas.ConnectionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/connections",
    });
  }

  /**
   * Create new connection
   *
   * `POST /api/v2/knowledge/connections`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:connection:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-connections
   */
  async postKnowledgeConnections(params: Knowledge_postKnowledgeConnectionsParams, options?: RequestOptions): Promise<Schemas.ConnectionCreateResponse> {
    return this.http.request<Schemas.ConnectionCreateResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/connections",
      body: params.body,
    });
  }

  /**
   * Get connection
   *
   * `GET /api/v2/knowledge/connections/{connectionId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:connection:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-connections--connectionId-
   */
  async getKnowledgeConnection(params: Knowledge_getKnowledgeConnectionParams, options?: RequestOptions): Promise<Schemas.ConnectionResponse> {
    return this.http.request<Schemas.ConnectionResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/connections/{connectionId}",
      pathParams: { connectionId: params.connectionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update connection
   *
   * `PATCH /api/v2/knowledge/connections/{connectionId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:connection:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-connections--connectionId-
   */
  async patchKnowledgeConnection(params: Knowledge_patchKnowledgeConnectionParams, options?: RequestOptions): Promise<Schemas.ConnectionResponse> {
    return this.http.request<Schemas.ConnectionResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/connections/{connectionId}",
      pathParams: { connectionId: params.connectionId },
      body: params.body,
    });
  }

  /**
   * Delete connection
   *
   * `DELETE /api/v2/knowledge/connections/{connectionId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:connection:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-connections--connectionId-
   */
  async deleteKnowledgeConnection(params: Knowledge_deleteKnowledgeConnectionParams, options?: RequestOptions): Promise<Schemas.ConnectionResponse | void> {
    return this.http.request<Schemas.ConnectionResponse | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/connections/{connectionId}",
      pathParams: { connectionId: params.connectionId },
    });
  }

  /**
   * Get connection options
   *
   * `GET /api/v2/knowledge/connections/{connectionId}/options`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:connectionOptions:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-connections--connectionId--options
   */
  async getKnowledgeConnectionOptions(params: Knowledge_getKnowledgeConnectionOptionsParams, options?: RequestOptions): Promise<Schemas.ConnectionOptionListing> {
    return this.http.request<Schemas.ConnectionOptionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/connections/{connectionId}/options",
      pathParams: { connectionId: params.connectionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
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
  async postKnowledgeDocumentuploads(params: Knowledge_postKnowledgeDocumentuploadsParams, options?: RequestOptions): Promise<Schemas.UploadUrlResponse> {
    return this.http.request<Schemas.UploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/documentuploads",
      body: params.body,
    });
  }

  /**
   * Create guest session
   *
   * `POST /api/v2/knowledge/guest/sessions`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions
   */
  async postKnowledgeGuestSessions(params: Knowledge_postKnowledgeGuestSessionsParams, options?: RequestOptions): Promise<Schemas.KnowledgeGuestSession> {
    return this.http.request<Schemas.KnowledgeGuestSession>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/guest/sessions",
      body: params.body,
    });
  }

  /**
   * Get categories
   *
   * `GET /api/v2/knowledge/guest/sessions/{sessionId}/categories`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-guest-sessions--sessionId--categories
   */
  async getKnowledgeGuestSessionCategories(params: Knowledge_getKnowledgeGuestSessionCategoriesParams, options?: RequestOptions): Promise<Schemas.GuestCategoryResponseListing> {
    return this.http.request<Schemas.GuestCategoryResponseListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/guest/sessions/{sessionId}/categories",
      pathParams: { sessionId: params.sessionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get documents.
   *
   * `GET /api/v2/knowledge/guest/sessions/{sessionId}/documents`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-guest-sessions--sessionId--documents
   */
  async getKnowledgeGuestSessionDocuments(params: Knowledge_getKnowledgeGuestSessionDocumentsParams, options?: RequestOptions): Promise<Schemas.KnowledgeGuestDocumentResponseListing> {
    return this.http.request<Schemas.KnowledgeGuestDocumentResponseListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/guest/sessions/{sessionId}/documents",
      pathParams: { sessionId: params.sessionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { categoryId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Answer documents.
   *
   * `POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/answers`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents-answers
   */
  async postKnowledgeGuestSessionDocumentsAnswers(params: Knowledge_postKnowledgeGuestSessionDocumentsAnswersParams, options?: RequestOptions): Promise<Schemas.KnowledgeGuestAnswerDocumentsResponse> {
    return this.http.request<Schemas.KnowledgeGuestAnswerDocumentsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/guest/sessions/{sessionId}/documents/answers",
      pathParams: { sessionId: params.sessionId },
      body: params.body,
    });
  }

  /**
   * Indicate that documents were presented to the user.
   *
   * `POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/presentations`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents-presentations
   */
  async postKnowledgeGuestSessionDocumentsPresentations(params: Knowledge_postKnowledgeGuestSessionDocumentsPresentationsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/guest/sessions/{sessionId}/documents/presentations",
      pathParams: { sessionId: params.sessionId },
      body: params.body,
    });
  }

  /**
   * Search the documents in a guest session.
   *
   * `POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/search`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents-search
   */
  async postKnowledgeGuestSessionDocumentsSearch(params: Knowledge_postKnowledgeGuestSessionDocumentsSearchParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentGuestSearch> {
    return this.http.request<Schemas.KnowledgeDocumentGuestSearch>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/guest/sessions/{sessionId}/documents/search",
      pathParams: { sessionId: params.sessionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Query the knowledge documents to provide suggestions for auto completion.
   *
   * `POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/search/suggestions`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents-search-suggestions
   */
  async postKnowledgeGuestSessionDocumentsSearchSuggestions(params: Knowledge_postKnowledgeGuestSessionDocumentsSearchSuggestionsParams, options?: RequestOptions): Promise<Schemas.KnowledgeGuestDocumentSuggestion> {
    return this.http.request<Schemas.KnowledgeGuestDocumentSuggestion>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/guest/sessions/{sessionId}/documents/search/suggestions",
      pathParams: { sessionId: params.sessionId },
      body: params.body,
    });
  }

  /**
   * Update search result.
   *
   * `PATCH /api/v2/knowledge/guest/sessions/{sessionId}/documents/search/{searchId}`
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-guest-sessions--sessionId--documents-search--searchId-
   */
  async patchKnowledgeGuestSessionDocumentsSearchSearchId(params: Knowledge_patchKnowledgeGuestSessionDocumentsSearchSearchIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/guest/sessions/{sessionId}/documents/search/{searchId}",
      pathParams: { sessionId: params.sessionId, searchId: params.searchId },
      body: params.body,
    });
  }

  /**
   * Get a knowledge document by ID.
   *
   * `GET /api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}`
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-guest-sessions--sessionId--documents--documentId-
   */
  async getKnowledgeGuestSessionDocument(params: Knowledge_getKnowledgeGuestSessionDocumentParams, options?: RequestOptions): Promise<Schemas.KnowledgeGuestDocumentResponse> {
    return this.http.request<Schemas.KnowledgeGuestDocumentResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}",
      pathParams: { sessionId: params.sessionId, documentId: params.documentId },
    });
  }

  /**
   * Indicate that the document was copied by the user.
   *
   * `POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/copies`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents--documentId--copies
   */
  async postKnowledgeGuestSessionDocumentCopies(params: Knowledge_postKnowledgeGuestSessionDocumentCopiesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/copies",
      pathParams: { sessionId: params.sessionId, documentId: params.documentId },
      body: params.body,
    });
  }

  /**
   * Give feedback on a document
   *
   * `POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/feedback`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents--documentId--feedback
   */
  async postKnowledgeGuestSessionDocumentFeedback(params: Knowledge_postKnowledgeGuestSessionDocumentFeedbackParams, options?: RequestOptions): Promise<Schemas.KnowledgeGuestDocumentFeedback> {
    return this.http.request<Schemas.KnowledgeGuestDocumentFeedback>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/feedback",
      pathParams: { sessionId: params.sessionId, documentId: params.documentId },
      body: params.body,
    });
  }

  /**
   * Create view event for a document.
   *
   * `POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/views`
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents--documentId--views
   */
  async postKnowledgeGuestSessionDocumentViews(params: Knowledge_postKnowledgeGuestSessionDocumentViewsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/views",
      pathParams: { sessionId: params.sessionId, documentId: params.documentId },
      body: params.body,
    });
  }

  /**
   * Get sync options available for a knowledge-connect integration
   *
   * `GET /api/v2/knowledge/integrations/{integrationId}/options`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:integrationOptions:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-integrations--integrationId--options
   */
  async getKnowledgeIntegrationOptions(params: Knowledge_getKnowledgeIntegrationOptionsParams, options?: RequestOptions): Promise<Schemas.KnowledgeIntegrationOptionsResponse> {
    return this.http.request<Schemas.KnowledgeIntegrationOptionsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/integrations/{integrationId}/options",
      pathParams: { integrationId: params.integrationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { knowledgeBaseIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get knowledge bases
   *
   * `GET /api/v2/knowledge/knowledgebases`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:knowledgebase:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases
   */
  async getKnowledgeKnowledgebases(params: Knowledge_getKnowledgeKnowledgebasesParams = {}, options?: RequestOptions): Promise<Schemas.KnowledgeBaseListing> {
    return this.http.request<Schemas.KnowledgeBaseListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create new knowledge base
   *
   * `POST /api/v2/knowledge/knowledgebases`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:knowledgebase:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases
   */
  async postKnowledgeKnowledgebases(params: Knowledge_postKnowledgeKnowledgebasesParams, options?: RequestOptions): Promise<Schemas.KnowledgeBase> {
    return this.http.request<Schemas.KnowledgeBase>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases",
      body: params.body,
    });
  }

  /**
   * Get knowledge base
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:knowledgebase:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId-
   */
  async getKnowledgeKnowledgebase(params: Knowledge_getKnowledgeKnowledgebaseParams, options?: RequestOptions): Promise<Schemas.KnowledgeBase> {
    return this.http.request<Schemas.KnowledgeBase>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
    });
  }

  /**
   * Update knowledge base
   *
   * `PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:knowledgebase:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId-
   */
  async patchKnowledgeKnowledgebase(params: Knowledge_patchKnowledgeKnowledgebaseParams, options?: RequestOptions): Promise<Schemas.KnowledgeBase> {
    return this.http.request<Schemas.KnowledgeBase>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Delete knowledge base
   *
   * `DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:knowledgebase:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId-
   */
  async deleteKnowledgeKnowledgebase(params: Knowledge_deleteKnowledgeKnowledgebaseParams, options?: RequestOptions): Promise<Schemas.KnowledgeBase | void> {
    return this.http.request<Schemas.KnowledgeBase | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
    });
  }

  /**
   * Get categories
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:category:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories
   */
  async getKnowledgeKnowledgebaseCategories(params: Knowledge_getKnowledgeKnowledgebaseCategoriesParams, options?: RequestOptions): Promise<Schemas.CategoryResponseListing> {
    return this.http.request<Schemas.CategoryResponseListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create new category
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:category:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories
   */
  async postKnowledgeKnowledgebaseCategories(params: Knowledge_postKnowledgeKnowledgebaseCategoriesParams, options?: RequestOptions): Promise<Schemas.CategoryResponse> {
    return this.http.request<Schemas.CategoryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Get category
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:category:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories--categoryId-
   */
  async getKnowledgeKnowledgebaseCategory(params: Knowledge_getKnowledgeKnowledgebaseCategoryParams, options?: RequestOptions): Promise<Schemas.CategoryResponse> {
    return this.http.request<Schemas.CategoryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, categoryId: params.categoryId },
    });
  }

  /**
   * Update category
   *
   * `PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:category:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories--categoryId-
   */
  async patchKnowledgeKnowledgebaseCategory(params: Knowledge_patchKnowledgeKnowledgebaseCategoryParams, options?: RequestOptions): Promise<Schemas.CategoryResponse> {
    return this.http.request<Schemas.CategoryResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, categoryId: params.categoryId },
      body: params.body,
    });
  }

  /**
   * Delete category
   *
   * `DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:category:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories--categoryId-
   */
  async deleteKnowledgeKnowledgebaseCategory(params: Knowledge_deleteKnowledgeKnowledgebaseCategoryParams, options?: RequestOptions): Promise<Schemas.CategoryResponse | void> {
    return this.http.request<Schemas.CategoryResponse | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, categoryId: params.categoryId },
    });
  }

  /**
   * Search for chunks in a knowledge base
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/chunks/search`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:knowledgebase:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--chunks-search
   */
  async postKnowledgeKnowledgebaseChunksSearch(params: Knowledge_postKnowledgeKnowledgebaseChunksSearchParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentChunkResponse> {
    return this.http.request<Schemas.KnowledgeDocumentChunkResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/chunks/search",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Register chunk search result.
   *
   * `PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/chunks/search/{searchId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:knowledgebase:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--chunks-search--searchId-
   */
  async patchKnowledgeKnowledgebaseChunksSearchSearchId(params: Knowledge_patchKnowledgeKnowledgebaseChunksSearchSearchIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/chunks/search/{searchId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, searchId: params.searchId },
      body: params.body,
    });
  }

  /**
   * Get documents.
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:document:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents
   */
  async getKnowledgeKnowledgebaseDocuments(params: Knowledge_getKnowledgeKnowledgebaseDocumentsParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentResponseListing> {
    return this.http.request<Schemas.KnowledgeDocumentResponseListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { documentId: "multi", categoryId: "multi", labelIds: "multi", expand: "multi", externalIds: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create document.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:document:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents
   */
  async postKnowledgeKnowledgebaseDocuments(params: Knowledge_postKnowledgeKnowledgebaseDocumentsParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentResponse> {
    return this.http.request<Schemas.KnowledgeDocumentResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Answer documents.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/answers`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:document:view, knowledge:documentAnswer:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-answers
   */
  async postKnowledgeKnowledgebaseDocumentsAnswers(params: Knowledge_postKnowledgeKnowledgebaseDocumentsAnswersParams, options?: RequestOptions): Promise<Schemas.KnowledgeAnswerDocumentsResponse> {
    return this.http.request<Schemas.KnowledgeAnswerDocumentsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/answers",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Bulk remove documents.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/bulk/remove`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:document:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-bulk-remove
   */
  async postKnowledgeKnowledgebaseDocumentsBulkRemove(params: Knowledge_postKnowledgeKnowledgebaseDocumentsBulkRemoveParams, options?: RequestOptions): Promise<Schemas.BulkResponse> {
    return this.http.request<Schemas.BulkResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/bulk/remove",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Bulk update documents.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/bulk/update`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:document:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-bulk-update
   */
  async postKnowledgeKnowledgebaseDocumentsBulkUpdate(params: Knowledge_postKnowledgeKnowledgebaseDocumentsBulkUpdateParams, options?: RequestOptions): Promise<Schemas.BulkResponse> {
    return this.http.request<Schemas.BulkResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/bulk/update",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Get a list of feedback records given on documents in a knowledge base
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/feedback`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ANY): knowledge:feedback:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-feedback
   */
  async getKnowledgeKnowledgebaseDocumentsFeedback(params: Knowledge_getKnowledgeKnowledgebaseDocumentsFeedbackParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentFeedbackResponseListing> {
    return this.http.request<Schemas.KnowledgeDocumentFeedbackResponseListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/feedback",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Indicate that documents were presented to the user.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/presentations`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:documentPresentation:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-presentations
   */
  async postKnowledgeKnowledgebaseDocumentsPresentations(params: Knowledge_postKnowledgeKnowledgebaseDocumentsPresentationsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/presentations",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Query for knowledge documents.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/query`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:document:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-query
   */
  async postKnowledgeKnowledgebaseDocumentsQuery(params: Knowledge_postKnowledgeKnowledgebaseDocumentsQueryParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentQueryResponse> {
    return this.http.request<Schemas.KnowledgeDocumentQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/query",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Search the documents in a knowledge base.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:knowledgebase:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-search
   */
  async postKnowledgeKnowledgebaseDocumentsSearch(params: Knowledge_postKnowledgeKnowledgebaseDocumentsSearchParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentSearch> {
    return this.http.request<Schemas.KnowledgeDocumentSearch>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
      body: params.body,
    });
  }

  /**
   * Query the knowledge documents to provide suggestions for auto completion.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search/suggestions`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:knowledgebase:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-search-suggestions
   */
  async postKnowledgeKnowledgebaseDocumentsSearchSuggestions(params: Knowledge_postKnowledgeKnowledgebaseDocumentsSearchSuggestionsParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentSuggestion> {
    return this.http.request<Schemas.KnowledgeDocumentSuggestion>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search/suggestions",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Update search result.
   *
   * `PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search/{searchId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:search:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-search--searchId-
   */
  async patchKnowledgeKnowledgebaseDocumentsSearchSearchId(params: Knowledge_patchKnowledgeKnowledgebaseDocumentsSearchSearchIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search/{searchId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, searchId: params.searchId },
      body: params.body,
    });
  }

  /**
   * Bulk add document versions.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/versions/bulk/add`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:documentVersion:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-versions-bulk-add
   */
  async postKnowledgeKnowledgebaseDocumentsVersionsBulkAdd(params: Knowledge_postKnowledgeKnowledgebaseDocumentsVersionsBulkAddParams, options?: RequestOptions): Promise<Schemas.BulkResponse> {
    return this.http.request<Schemas.BulkResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/versions/bulk/add",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Get document.
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:document:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId-
   */
  async getKnowledgeKnowledgebaseDocument(params: Knowledge_getKnowledgeKnowledgebaseDocumentParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentResponse> {
    return this.http.request<Schemas.KnowledgeDocumentResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update document.
   *
   * `PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:document:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId-
   */
  async patchKnowledgeKnowledgebaseDocument(params: Knowledge_patchKnowledgeKnowledgebaseDocumentParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentResponse> {
    return this.http.request<Schemas.KnowledgeDocumentResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId },
      body: params.body,
    });
  }

  /**
   * Delete document.
   *
   * `DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:document:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId-
   */
  async deleteKnowledgeKnowledgebaseDocument(params: Knowledge_deleteKnowledgeKnowledgebaseDocumentParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId },
    });
  }

  /**
   * Indicate that the document was copied by the user.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/copies`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:documentCopy:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--copies
   */
  async postKnowledgeKnowledgebaseDocumentCopies(params: Knowledge_postKnowledgeKnowledgebaseDocumentCopiesParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/copies",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId },
      body: params.body,
    });
  }

  /**
   * Get a list of feedback records given on a document
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ANY): knowledge:feedback:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--feedback
   */
  async getKnowledgeKnowledgebaseDocumentFeedback(params: Knowledge_getKnowledgeKnowledgebaseDocumentFeedbackParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentFeedbackResponseListing> {
    return this.http.request<Schemas.KnowledgeDocumentFeedbackResponseListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Give feedback on a document
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback`
   * OAuth Scopes: knowledge
   * Permissions (ANY): knowledge:feedback:create
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--feedback
   */
  async postKnowledgeKnowledgebaseDocumentFeedback(params: Knowledge_postKnowledgeKnowledgebaseDocumentFeedbackParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentFeedbackResponse> {
    return this.http.request<Schemas.KnowledgeDocumentFeedbackResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId },
      body: params.body,
    });
  }

  /**
   * Get a single feedback record given on a document
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback/{feedbackId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ANY): knowledge:feedback:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--feedback--feedbackId-
   */
  async getKnowledgeKnowledgebaseDocumentFeedbackFeedbackId(params: Knowledge_getKnowledgeKnowledgebaseDocumentFeedbackFeedbackIdParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentFeedbackResponse> {
    return this.http.request<Schemas.KnowledgeDocumentFeedbackResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback/{feedbackId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId, feedbackId: params.feedbackId },
    });
  }

  /**
   * Update feedback on a document
   *
   * `PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback/{feedbackId}`
   * OAuth Scopes: knowledge
   * Permissions (ANY): knowledge:feedback:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--feedback--feedbackId-
   */
  async patchKnowledgeKnowledgebaseDocumentFeedbackFeedbackId(params: Knowledge_patchKnowledgeKnowledgebaseDocumentFeedbackFeedbackIdParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentFeedbackResponse> {
    return this.http.request<Schemas.KnowledgeDocumentFeedbackResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback/{feedbackId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId, feedbackId: params.feedbackId },
      body: params.body,
    });
  }

  /**
   * Get variations for a document.
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:document:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations
   */
  async getKnowledgeKnowledgebaseDocumentVariations(params: Knowledge_getKnowledgeKnowledgebaseDocumentVariationsParams, options?: RequestOptions): Promise<Schemas.DocumentVariationResponseListing> {
    return this.http.request<Schemas.DocumentVariationResponseListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a variation for a document.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations`
   * OAuth Scopes: knowledge
   * Permissions (ANY): knowledge:document:add, knowledge:document:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations
   */
  async postKnowledgeKnowledgebaseDocumentVariations(params: Knowledge_postKnowledgeKnowledgebaseDocumentVariationsParams, options?: RequestOptions): Promise<Schemas.DocumentVariationResponse> {
    return this.http.request<Schemas.DocumentVariationResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId },
      body: params.body,
    });
  }

  /**
   * Get a variation for a document.
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:document:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations--documentVariationId-
   */
  async getKnowledgeKnowledgebaseDocumentVariation(params: Knowledge_getKnowledgeKnowledgebaseDocumentVariationParams, options?: RequestOptions): Promise<Schemas.DocumentVariationResponse> {
    return this.http.request<Schemas.DocumentVariationResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}",
      pathParams: { documentVariationId: params.documentVariationId, documentId: params.documentId, knowledgeBaseId: params.knowledgeBaseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a variation for a document.
   *
   * `PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:document:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations--documentVariationId-
   */
  async patchKnowledgeKnowledgebaseDocumentVariation(params: Knowledge_patchKnowledgeKnowledgebaseDocumentVariationParams, options?: RequestOptions): Promise<Schemas.DocumentVariationResponse> {
    return this.http.request<Schemas.DocumentVariationResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}",
      pathParams: { documentVariationId: params.documentVariationId, documentId: params.documentId, knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Delete a variation for a document.
   *
   * `DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}`
   * OAuth Scopes: knowledge
   * Permissions (ANY): knowledge:document:delete, knowledge:document:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations--documentVariationId-
   */
  async deleteKnowledgeKnowledgebaseDocumentVariation(params: Knowledge_deleteKnowledgeKnowledgebaseDocumentVariationParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}",
      pathParams: { documentVariationId: params.documentVariationId, documentId: params.documentId, knowledgeBaseId: params.knowledgeBaseId },
    });
  }

  /**
   * Get document versions.
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:documentVersion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions
   */
  async getKnowledgeKnowledgebaseDocumentVersions(params: Knowledge_getKnowledgeKnowledgebaseDocumentVersionsParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentVersionListing> {
    return this.http.request<Schemas.KnowledgeDocumentVersionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Creates or restores a document version.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:documentVersion:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions
   */
  async postKnowledgeKnowledgebaseDocumentVersions(params: Knowledge_postKnowledgeKnowledgebaseDocumentVersionsParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentVersion> {
    return this.http.request<Schemas.KnowledgeDocumentVersion>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId },
      body: params.body,
    });
  }

  /**
   * Get document version.
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:documentVersion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions--versionId-
   */
  async getKnowledgeKnowledgebaseDocumentVersion(params: Knowledge_getKnowledgeKnowledgebaseDocumentVersionParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentVersion> {
    return this.http.request<Schemas.KnowledgeDocumentVersion>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId, versionId: params.versionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get variations for the given document version.
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}/variations`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:documentVersion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions--versionId--variations
   */
  async getKnowledgeKnowledgebaseDocumentVersionVariations(params: Knowledge_getKnowledgeKnowledgebaseDocumentVersionVariationsParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentVersionVariationListing> {
    return this.http.request<Schemas.KnowledgeDocumentVersionVariationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}/variations",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId, versionId: params.versionId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get variation for the given document version.
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}/variations/{variationId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:documentVersion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions--versionId--variations--variationId-
   */
  async getKnowledgeKnowledgebaseDocumentVersionVariation(params: Knowledge_getKnowledgeKnowledgebaseDocumentVersionVariationParams, options?: RequestOptions): Promise<Schemas.KnowledgeDocumentVersionVariation> {
    return this.http.request<Schemas.KnowledgeDocumentVersionVariation>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}/variations/{variationId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId, versionId: params.versionId, variationId: params.variationId },
    });
  }

  /**
   * Create view for a document.
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/views`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:documentView:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--views
   */
  async postKnowledgeKnowledgebaseDocumentViews(params: Knowledge_postKnowledgeKnowledgebaseDocumentViewsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/views",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, documentId: params.documentId },
      body: params.body,
    });
  }

  /**
   * Create export job
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:exportJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--export-jobs
   */
  async postKnowledgeKnowledgebaseExportJobs(params: Knowledge_postKnowledgeKnowledgebaseExportJobsParams, options?: RequestOptions): Promise<Schemas.KnowledgeExportJobResponse> {
    return this.http.request<Schemas.KnowledgeExportJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Get export job report
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs/{exportJobId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:exportJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--export-jobs--exportJobId-
   */
  async getKnowledgeKnowledgebaseExportJob(params: Knowledge_getKnowledgeKnowledgebaseExportJobParams, options?: RequestOptions): Promise<Schemas.KnowledgeExportJobResponse> {
    return this.http.request<Schemas.KnowledgeExportJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs/{exportJobId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, exportJobId: params.exportJobId },
    });
  }

  /**
   * Delete export job
   *
   * `DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs/{exportJobId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:exportJob:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--export-jobs--exportJobId-
   */
  async deleteKnowledgeKnowledgebaseExportJob(params: Knowledge_deleteKnowledgeKnowledgebaseExportJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs/{exportJobId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, exportJobId: params.exportJobId },
    });
  }

  /**
   * Create import job
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:importJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--import-jobs
   */
  async postKnowledgeKnowledgebaseImportJobs(params: Knowledge_postKnowledgeKnowledgebaseImportJobsParams, options?: RequestOptions): Promise<Schemas.KnowledgeImportJobResponse> {
    return this.http.request<Schemas.KnowledgeImportJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Get import job report
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:importJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--import-jobs--importJobId-
   */
  async getKnowledgeKnowledgebaseImportJob(params: Knowledge_getKnowledgeKnowledgebaseImportJobParams, options?: RequestOptions): Promise<Schemas.KnowledgeImportJobResponse> {
    return this.http.request<Schemas.KnowledgeImportJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, importJobId: params.importJobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Start import job
   *
   * `PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:importJob:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--import-jobs--importJobId-
   */
  async patchKnowledgeKnowledgebaseImportJob(params: Knowledge_patchKnowledgeKnowledgebaseImportJobParams, options?: RequestOptions): Promise<Schemas.KnowledgeImportJobResponse> {
    return this.http.request<Schemas.KnowledgeImportJobResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, importJobId: params.importJobId },
      body: params.body,
    });
  }

  /**
   * Delete import job
   *
   * `DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:importJob:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--import-jobs--importJobId-
   */
  async deleteKnowledgeKnowledgebaseImportJob(params: Knowledge_deleteKnowledgeKnowledgebaseImportJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, importJobId: params.importJobId },
    });
  }

  /**
   * Get labels
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:label:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels
   */
  async getKnowledgeKnowledgebaseLabels(params: Knowledge_getKnowledgeKnowledgebaseLabelsParams, options?: RequestOptions): Promise<Schemas.LabelListing> {
    return this.http.request<Schemas.LabelListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create new label
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:label:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels
   */
  async postKnowledgeKnowledgebaseLabels(params: Knowledge_postKnowledgeKnowledgebaseLabelsParams, options?: RequestOptions): Promise<Schemas.LabelResponse> {
    return this.http.request<Schemas.LabelResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Get label
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:label:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels--labelId-
   */
  async getKnowledgeKnowledgebaseLabel(params: Knowledge_getKnowledgeKnowledgebaseLabelParams, options?: RequestOptions): Promise<Schemas.LabelResponse> {
    return this.http.request<Schemas.LabelResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, labelId: params.labelId },
    });
  }

  /**
   * Update label
   *
   * `PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:label:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels--labelId-
   */
  async patchKnowledgeKnowledgebaseLabel(params: Knowledge_patchKnowledgeKnowledgebaseLabelParams, options?: RequestOptions): Promise<Schemas.LabelResponse> {
    return this.http.request<Schemas.LabelResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, labelId: params.labelId },
      body: params.body,
    });
  }

  /**
   * Delete label
   *
   * `DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:label:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels--labelId-
   */
  async deleteKnowledgeKnowledgebaseLabel(params: Knowledge_deleteKnowledgeKnowledgebaseLabelParams, options?: RequestOptions): Promise<Schemas.LabelResponse | void> {
    return this.http.request<Schemas.LabelResponse | void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, labelId: params.labelId },
    });
  }

  /**
   * Get operations
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/operations`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:importExportOperationsList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--operations
   */
  async getKnowledgeKnowledgebaseOperations(params: Knowledge_getKnowledgeKnowledgebaseOperationsParams, options?: RequestOptions): Promise<Schemas.OperationListing> {
    return this.http.request<Schemas.OperationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/operations",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { userId: "multi", type: "multi", status: "multi", sourceId: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Get ids of operation creator users and oauth clients
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/operations/users/query`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:importExportOperationsList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--operations-users-query
   */
  async getKnowledgeKnowledgebaseOperationsUsersQuery(params: Knowledge_getKnowledgeKnowledgebaseOperationsUsersQueryParams, options?: RequestOptions): Promise<Schemas.OperationCreatorUserResponse> {
    return this.http.request<Schemas.OperationCreatorUserResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/operations/users/query",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
    });
  }

  /**
   * Create parse job
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:importJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--parse-jobs
   */
  async postKnowledgeKnowledgebaseParseJobs(params: Knowledge_postKnowledgeKnowledgebaseParseJobsParams, options?: RequestOptions): Promise<Schemas.KnowledgeParseJobResponse> {
    return this.http.request<Schemas.KnowledgeParseJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Get parse job report
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:importJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--parse-jobs--parseJobId-
   */
  async getKnowledgeKnowledgebaseParseJob(params: Knowledge_getKnowledgeKnowledgebaseParseJobParams, options?: RequestOptions): Promise<Schemas.KnowledgeParseJobResponse> {
    return this.http.request<Schemas.KnowledgeParseJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, parseJobId: params.parseJobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Send update to the parse operation
   *
   * `PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:importJob:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--parse-jobs--parseJobId-
   */
  async patchKnowledgeKnowledgebaseParseJob(params: Knowledge_patchKnowledgeKnowledgebaseParseJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, parseJobId: params.parseJobId },
      body: params.body,
    });
  }

  /**
   * Import the parsed articles
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}/import`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:importJob:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--parse-jobs--parseJobId--import
   */
  async postKnowledgeKnowledgebaseParseJobImport(params: Knowledge_postKnowledgeKnowledgebaseParseJobImportParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}/import",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, parseJobId: params.parseJobId },
      body: params.body,
    });
  }

  /**
   * Get Knowledge integration sources
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:integrationSource:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources
   */
  async getKnowledgeKnowledgebaseSources(params: Knowledge_getKnowledgeKnowledgebaseSourcesParams, options?: RequestOptions): Promise<Schemas.SourceBaseResponse[]> {
    return this.http.request<Schemas.SourceBaseResponse[]>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi", ids: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create Salesforce Knowledge integration source
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:integrationSource:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce
   */
  async postKnowledgeKnowledgebaseSourcesSalesforce(params: Knowledge_postKnowledgeKnowledgebaseSourcesSalesforceParams, options?: RequestOptions): Promise<Schemas.KnowledgeSyncJobResponse> {
    return this.http.request<Schemas.KnowledgeSyncJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Get Salesforce Knowledge integration source
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:integrationSource:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce--sourceId-
   */
  async getKnowledgeKnowledgebaseSourcesSalesforceSourceId(params: Knowledge_getKnowledgeKnowledgebaseSourcesSalesforceSourceIdParams, options?: RequestOptions): Promise<Schemas.SalesforceSourceResponse> {
    return this.http.request<Schemas.SalesforceSourceResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, sourceId: params.sourceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update Salesforce Knowledge integration source
   *
   * `PUT /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:integrationSource:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce--sourceId-
   */
  async putKnowledgeKnowledgebaseSourcesSalesforceSourceId(params: Knowledge_putKnowledgeKnowledgebaseSourcesSalesforceSourceIdParams, options?: RequestOptions): Promise<Schemas.SalesforceSourceResponse> {
    return this.http.request<Schemas.SalesforceSourceResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, sourceId: params.sourceId },
      body: params.body,
    });
  }

  /**
   * Delete Salesforce Knowledge integration source
   *
   * `DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:integrationSource:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce--sourceId-
   */
  async deleteKnowledgeKnowledgebaseSourcesSalesforceSourceId(params: Knowledge_deleteKnowledgeKnowledgebaseSourcesSalesforceSourceIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, sourceId: params.sourceId },
    });
  }

  /**
   * Start sync on Salesforce Knowledge integration source
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}/sync`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:integrationSource:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce--sourceId--sync
   */
  async postKnowledgeKnowledgebaseSourcesSalesforceSourceIdSync(params: Knowledge_postKnowledgeKnowledgebaseSourcesSalesforceSourceIdSyncParams, options?: RequestOptions): Promise<Schemas.SourceSyncResponse> {
    return this.http.request<Schemas.SourceSyncResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}/sync",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, sourceId: params.sourceId },
      body: params.body,
    });
  }

  /**
   * Create ServiceNow Knowledge integration source
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:integrationSource:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow
   */
  async postKnowledgeKnowledgebaseSourcesServicenow(params: Knowledge_postKnowledgeKnowledgebaseSourcesServicenowParams, options?: RequestOptions): Promise<Schemas.KnowledgeSyncJobResponse> {
    return this.http.request<Schemas.KnowledgeSyncJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Get ServiceNow Knowledge integration source
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:integrationSource:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow--sourceId-
   */
  async getKnowledgeKnowledgebaseSourcesServicenowSourceId(params: Knowledge_getKnowledgeKnowledgebaseSourcesServicenowSourceIdParams, options?: RequestOptions): Promise<Schemas.ServiceNowSourceResponse> {
    return this.http.request<Schemas.ServiceNowSourceResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, sourceId: params.sourceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update ServiceNow Knowledge integration source
   *
   * `PUT /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:integrationSource:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow--sourceId-
   */
  async putKnowledgeKnowledgebaseSourcesServicenowSourceId(params: Knowledge_putKnowledgeKnowledgebaseSourcesServicenowSourceIdParams, options?: RequestOptions): Promise<Schemas.ServiceNowSourceResponse> {
    return this.http.request<Schemas.ServiceNowSourceResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, sourceId: params.sourceId },
      body: params.body,
    });
  }

  /**
   * Delete ServiceNow Knowledge integration source
   *
   * `DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:integrationSource:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow--sourceId-
   */
  async deleteKnowledgeKnowledgebaseSourcesServicenowSourceId(params: Knowledge_deleteKnowledgeKnowledgebaseSourcesServicenowSourceIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, sourceId: params.sourceId },
    });
  }

  /**
   * Start synchronization on ServiceNow Knowledge integration source
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}/sync`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:integrationSource:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow--sourceId--sync
   */
  async postKnowledgeKnowledgebaseSourcesServicenowSourceIdSync(params: Knowledge_postKnowledgeKnowledgebaseSourcesServicenowSourceIdSyncParams, options?: RequestOptions): Promise<Schemas.SourceSyncResponse> {
    return this.http.request<Schemas.SourceSyncResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}/sync",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, sourceId: params.sourceId },
      body: params.body,
    });
  }

  /**
   * Create synchronization job
   *
   * `POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:syncJob:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--synchronize-jobs
   */
  async postKnowledgeKnowledgebaseSynchronizeJobs(params: Knowledge_postKnowledgeKnowledgebaseSynchronizeJobsParams, options?: RequestOptions): Promise<Schemas.KnowledgeSyncJobResponse> {
    return this.http.request<Schemas.KnowledgeSyncJobResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      body: params.body,
    });
  }

  /**
   * Get synchronization job report
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:syncJob:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--synchronize-jobs--syncJobId-
   */
  async getKnowledgeKnowledgebaseSynchronizeJob(params: Knowledge_getKnowledgeKnowledgebaseSynchronizeJobParams, options?: RequestOptions): Promise<Schemas.KnowledgeSyncJobResponse> {
    return this.http.request<Schemas.KnowledgeSyncJobResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, syncJobId: params.syncJobId },
    });
  }

  /**
   * Update synchronization job
   *
   * `PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:syncJob:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--synchronize-jobs--syncJobId-
   */
  async patchKnowledgeKnowledgebaseSynchronizeJob(params: Knowledge_patchKnowledgeKnowledgebaseSynchronizeJobParams, options?: RequestOptions): Promise<Schemas.KnowledgeSyncJobResponse> {
    return this.http.request<Schemas.KnowledgeSyncJobResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, syncJobId: params.syncJobId },
      body: params.body,
    });
  }

  /**
   * Delete synchronization job
   *
   * `DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:syncJob:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--synchronize-jobs--syncJobId-
   */
  async deleteKnowledgeKnowledgebaseSynchronizeJob(params: Knowledge_deleteKnowledgeKnowledgebaseSynchronizeJobParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, syncJobId: params.syncJobId },
    });
  }

  /**
   * Get knowledge base unanswered groups
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:groups:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--unanswered-groups
   */
  async getKnowledgeKnowledgebaseUnansweredGroups(params: Knowledge_getKnowledgeKnowledgebaseUnansweredGroupsParams, options?: RequestOptions): Promise<Schemas.UnansweredGroups> {
    return this.http.request<Schemas.UnansweredGroups>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get knowledge base unanswered group for a particular groupId
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:groups:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--unanswered-groups--groupId-
   */
  async getKnowledgeKnowledgebaseUnansweredGroup(params: Knowledge_getKnowledgeKnowledgebaseUnansweredGroupParams, options?: RequestOptions): Promise<Schemas.UnansweredGroup> {
    return this.http.request<Schemas.UnansweredGroup>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, groupId: params.groupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get knowledge base unanswered phrase group for a particular phraseGroupId
   *
   * `GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}/phrasegroups/{phraseGroupId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:groups:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--unanswered-groups--groupId--phrasegroups--phraseGroupId-
   */
  async getKnowledgeKnowledgebaseUnansweredGroupPhrasegroup(params: Knowledge_getKnowledgeKnowledgebaseUnansweredGroupPhrasegroupParams, options?: RequestOptions): Promise<Schemas.UnansweredPhraseGroup> {
    return this.http.request<Schemas.UnansweredPhraseGroup>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}/phrasegroups/{phraseGroupId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, groupId: params.groupId, phraseGroupId: params.phraseGroupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a Knowledge base unanswered phrase group
   *
   * `PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}/phrasegroups/{phraseGroupId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:document:edit, knowledge:groups:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--unanswered-groups--groupId--phrasegroups--phraseGroupId-
   */
  async patchKnowledgeKnowledgebaseUnansweredGroupPhrasegroup(params: Knowledge_patchKnowledgeKnowledgebaseUnansweredGroupPhrasegroupParams, options?: RequestOptions): Promise<Schemas.UnansweredPhraseGroupUpdateResponse> {
    return this.http.request<Schemas.UnansweredPhraseGroupUpdateResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}/phrasegroups/{phraseGroupId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, groupId: params.groupId, phraseGroupId: params.phraseGroupId },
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
  async postKnowledgeKnowledgebaseUploadsUrlsJobs(params: Knowledge_postKnowledgeKnowledgebaseUploadsUrlsJobsParams, options?: RequestOptions): Promise<Schemas.CreateUploadSourceUrlJobResponse> {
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
  async getKnowledgeKnowledgebaseUploadsUrlsJob(params: Knowledge_getKnowledgeKnowledgebaseUploadsUrlsJobParams, options?: RequestOptions): Promise<Schemas.GetUploadSourceUrlJobStatusResponse> {
    return this.http.request<Schemas.GetUploadSourceUrlJobStatusResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs/{jobId}",
      pathParams: { knowledgeBaseId: params.knowledgeBaseId, jobId: params.jobId },
    });
  }

  /**
   * Get Knowledge Search
   *
   * `POST /api/v2/knowledge/search`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:knowledgeSetting:search
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-search
   */
  async postKnowledgeSearch(params: Knowledge_postKnowledgeSearchParams = {}, options?: RequestOptions): Promise<Schemas.KnowledgeSourcesSearchResponse> {
    return this.http.request<Schemas.KnowledgeSourcesSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/search",
      body: params.body,
    });
  }

  /**
   * Get Knowledge Search Preview
   *
   * `POST /api/v2/knowledge/search/preview`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:knowledgeSetting:searchPreview
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-search-preview
   */
  async postKnowledgeSearchPreview(params: Knowledge_postKnowledgeSearchPreviewParams = {}, options?: RequestOptions): Promise<Schemas.KnowledgeSearchPreviewResponse> {
    return this.http.request<Schemas.KnowledgeSearchPreviewResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/search/preview",
      body: params.body,
    });
  }

  /**
   * Get Knowledge settings.
   *
   * `GET /api/v2/knowledge/settings`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:knowledgeSetting:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-settings
   */
  async getKnowledgeSettings(params: Knowledge_getKnowledgeSettingsParams = {}, options?: RequestOptions): Promise<Schemas.KnowledgeSettingListing> {
    return this.http.request<Schemas.KnowledgeSettingListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/settings",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create Knowledge setting.
   *
   * `POST /api/v2/knowledge/settings`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:knowledgeSetting:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-settings
   */
  async postKnowledgeSettings(params: Knowledge_postKnowledgeSettingsParams = {}, options?: RequestOptions): Promise<Schemas.KnowledgeSettingsResponse> {
    return this.http.request<Schemas.KnowledgeSettingsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/settings",
      body: params.body,
    });
  }

  /**
   * Get Knowledge setting.
   *
   * `GET /api/v2/knowledge/settings/{knowledgeSettingId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:knowledgeSetting:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-settings--knowledgeSettingId-
   */
  async getKnowledgeSetting(params: Knowledge_getKnowledgeSettingParams, options?: RequestOptions): Promise<Schemas.KnowledgeSettingsResponse> {
    return this.http.request<Schemas.KnowledgeSettingsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/settings/{knowledgeSettingId}",
      pathParams: { knowledgeSettingId: params.knowledgeSettingId },
    });
  }

  /**
   * Update Knowledge setting.
   *
   * `PATCH /api/v2/knowledge/settings/{knowledgeSettingId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:knowledgeSetting:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-settings--knowledgeSettingId-
   */
  async patchKnowledgeSetting(params: Knowledge_patchKnowledgeSettingParams, options?: RequestOptions): Promise<Schemas.KnowledgeSettingsResponse> {
    return this.http.request<Schemas.KnowledgeSettingsResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/settings/{knowledgeSettingId}",
      pathParams: { knowledgeSettingId: params.knowledgeSettingId },
      body: params.body,
    });
  }

  /**
   * Delete Knowledge setting.
   *
   * `DELETE /api/v2/knowledge/settings/{knowledgeSettingId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:knowledgeSetting:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-settings--knowledgeSettingId-
   */
  async deleteKnowledgeSetting(params: Knowledge_deleteKnowledgeSettingParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/settings/{knowledgeSettingId}",
      pathParams: { knowledgeSettingId: params.knowledgeSettingId },
    });
  }

  /**
   * List sources
   *
   * `GET /api/v2/knowledge/sources`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:source:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources
   */
  async getKnowledgeSources(params: Knowledge_getKnowledgeSourcesParams = {}, options?: RequestOptions): Promise<Schemas.V3SourceExpandableListing> {
    return this.http.request<Schemas.V3SourceExpandableListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/sources",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a new source
   *
   * `POST /api/v2/knowledge/sources`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:source:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources
   */
  async postKnowledgeSources(params: Knowledge_postKnowledgeSourcesParams, options?: RequestOptions): Promise<Schemas.V3SourceDetailedResponse> {
    return this.http.request<Schemas.V3SourceDetailedResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/sources",
      body: params.body,
    });
  }

  /**
   * Get per-source file counts for the selected tag filter
   *
   * `POST /api/v2/knowledge/sources/files/counts`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:sourceFileCount:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources-files-counts
   */
  async postKnowledgeSourcesFilesCounts(params: Knowledge_postKnowledgeSourcesFilesCountsParams = {}, options?: RequestOptions): Promise<Schemas.V3SourceFileCountsResponse> {
    return this.http.request<Schemas.V3SourceFileCountsResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/sources/files/counts",
      body: params.body,
    });
  }

  /**
   * Get synchronizations of all sources of the organization.
   *
   * `GET /api/v2/knowledge/sources/synchronizations`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:synchronization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources-synchronizations
   */
  async getKnowledgeSourcesSynchronizations(params: Knowledge_getKnowledgeSourcesSynchronizationsParams = {}, options?: RequestOptions): Promise<Schemas.V3SynchronizationListing> {
    return this.http.request<Schemas.V3SynchronizationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/sources/synchronizations",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get tags across sources for the organization
   *
   * `GET /api/v2/knowledge/sources/tags`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:sourceTagList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources-tags
   */
  async getKnowledgeSourcesTags(params: Knowledge_getKnowledgeSourcesTagsParams = {}, options?: RequestOptions): Promise<Schemas.OrgV3SourcesTagsResponse> {
    return this.http.request<Schemas.OrgV3SourcesTagsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/sources/tags",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get tags grouped by source for the organization
   *
   * `GET /api/v2/knowledge/sources/tags/grouped`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:sourceTagList:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources-tags-grouped
   */
  async getKnowledgeSourcesTagsGrouped(params: Knowledge_getKnowledgeSourcesTagsGroupedParams = {}, options?: RequestOptions): Promise<Schemas.V3SourceTagsGroupedResponse> {
    return this.http.request<Schemas.V3SourceTagsGroupedResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/sources/tags/grouped",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get source
   *
   * `GET /api/v2/knowledge/sources/{sourceId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:source:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId-
   */
  async getKnowledgeSource(params: Knowledge_getKnowledgeSourceParams, options?: RequestOptions): Promise<Schemas.V3SourceExpandableResponse> {
    return this.http.request<Schemas.V3SourceExpandableResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/sources/{sourceId}",
      pathParams: { sourceId: params.sourceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update the source
   *
   * `PUT /api/v2/knowledge/sources/{sourceId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:source:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-knowledge-sources--sourceId-
   */
  async putKnowledgeSource(params: Knowledge_putKnowledgeSourceParams, options?: RequestOptions): Promise<Schemas.V3SourceDetailedResponse> {
    return this.http.request<Schemas.V3SourceDetailedResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/knowledge/sources/{sourceId}",
      pathParams: { sourceId: params.sourceId },
      body: params.body,
    });
  }

  /**
   * Delete source
   *
   * `DELETE /api/v2/knowledge/sources/{sourceId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:source:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-sources--sourceId-
   */
  async deleteKnowledgeSource(params: Knowledge_deleteKnowledgeSourceParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/sources/{sourceId}",
      pathParams: { sourceId: params.sourceId },
    });
  }

  /**
   * Get synchronizations of a source.
   *
   * `GET /api/v2/knowledge/sources/{sourceId}/synchronizations`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:synchronization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations
   */
  async getKnowledgeSourceSynchronizations(params: Knowledge_getKnowledgeSourceSynchronizationsParams, options?: RequestOptions): Promise<Schemas.V3SynchronizationListing> {
    return this.http.request<Schemas.V3SynchronizationListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/sources/{sourceId}/synchronizations",
      pathParams: { sourceId: params.sourceId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Start a manual synchronization from a source.
   *
   * `POST /api/v2/knowledge/sources/{sourceId}/synchronizations`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:synchronization:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources--sourceId--synchronizations
   */
  async postKnowledgeSourceSynchronizations(params: Knowledge_postKnowledgeSourceSynchronizationsParams, options?: RequestOptions): Promise<Schemas.V3Synchronization> {
    return this.http.request<Schemas.V3Synchronization>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/sources/{sourceId}/synchronizations",
      pathParams: { sourceId: params.sourceId },
      body: params.body,
    });
  }

  /**
   * Get a specific synchronization of a source.
   *
   * `GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:synchronization:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId-
   */
  async getKnowledgeSourceSynchronization(params: Knowledge_getKnowledgeSourceSynchronizationParams, options?: RequestOptions): Promise<Schemas.V3Synchronization> {
    return this.http.request<Schemas.V3Synchronization>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}",
      pathParams: { sourceId: params.sourceId, synchronizationId: params.synchronizationId },
    });
  }

  /**
   * Update synchronization.
   *
   * `PATCH /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:synchronization:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId-
   */
  async patchKnowledgeSourceSynchronization(params: Knowledge_patchKnowledgeSourceSynchronizationParams, options?: RequestOptions): Promise<Schemas.V3Synchronization> {
    return this.http.request<Schemas.V3Synchronization>({
      ...options,
      method: "PATCH",
      path: "/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}",
      pathParams: { sourceId: params.sourceId, synchronizationId: params.synchronizationId },
      body: params.body,
    });
  }

  /**
   * Get deletion entries associated with the synchronization.
   *
   * `GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:synchronizationFileDeletion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--deletions
   */
  async getKnowledgeSourceSynchronizationDeletions(params: Knowledge_getKnowledgeSourceSynchronizationDeletionsParams, options?: RequestOptions): Promise<Schemas.V3SynchronizationDeletionListing> {
    return this.http.request<Schemas.V3SynchronizationDeletionListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions",
      pathParams: { sourceId: params.sourceId, synchronizationId: params.synchronizationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Mark a previously synced file for deletion in the synchronization.
   *
   * `POST /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:synchronization:deleteFile
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--deletions
   */
  async postKnowledgeSourceSynchronizationDeletions(params: Knowledge_postKnowledgeSourceSynchronizationDeletionsParams, options?: RequestOptions): Promise<Schemas.V3SynchronizationDeletion> {
    return this.http.request<Schemas.V3SynchronizationDeletion>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions",
      pathParams: { sourceId: params.sourceId, synchronizationId: params.synchronizationId },
      body: params.body,
    });
  }

  /**
   * Get a deletion entry associated with the synchronization
   *
   * `GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions/{fileId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:synchronizationFileDeletion:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--deletions--fileId-
   */
  async getKnowledgeSourceSynchronizationDeletion(params: Knowledge_getKnowledgeSourceSynchronizationDeletionParams, options?: RequestOptions): Promise<Schemas.V3SynchronizationDeletion> {
    return this.http.request<Schemas.V3SynchronizationDeletion>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions/{fileId}",
      pathParams: { sourceId: params.sourceId, synchronizationId: params.synchronizationId, fileId: params.fileId },
    });
  }

  /**
   * Remove a deletion entry associated with the synchronization
   *
   * `DELETE /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions/{fileId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:synchronizationFileDeletion:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--deletions--fileId-
   */
  async deleteKnowledgeSourceSynchronizationDeletion(params: Knowledge_deleteKnowledgeSourceSynchronizationDeletionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions/{fileId}",
      pathParams: { sourceId: params.sourceId, synchronizationId: params.synchronizationId, fileId: params.fileId },
    });
  }

  /**
   * Get file upload entries associated with the synchronization
   *
   * `GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:synchronizationFileUpload:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--uploads
   */
  async getKnowledgeSourceSynchronizationUploads(params: Knowledge_getKnowledgeSourceSynchronizationUploadsParams, options?: RequestOptions): Promise<Schemas.V3SynchronizationUploadListing> {
    return this.http.request<Schemas.V3SynchronizationUploadListing>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads",
      pathParams: { sourceId: params.sourceId, synchronizationId: params.synchronizationId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create presigned URL for uploading a file in the synchronization.
   *
   * `POST /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:synchronization:upload
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--uploads
   */
  async postKnowledgeSourceSynchronizationUploads(params: Knowledge_postKnowledgeSourceSynchronizationUploadsParams, options?: RequestOptions): Promise<Schemas.V3SynchronizationUploadUrlResponse> {
    return this.http.request<Schemas.V3SynchronizationUploadUrlResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads",
      pathParams: { sourceId: params.sourceId, synchronizationId: params.synchronizationId },
      body: params.body,
    });
  }

  /**
   * Get a file upload entry associated with the synchronization
   *
   * `GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads/{fileId}`
   * OAuth Scopes: knowledge, knowledge:readonly
   * Permissions (ALL): knowledge:synchronizationFileUpload:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--uploads--fileId-
   */
  async getKnowledgeSourceSynchronizationUpload(params: Knowledge_getKnowledgeSourceSynchronizationUploadParams, options?: RequestOptions): Promise<Schemas.V3SynchronizationUpload> {
    return this.http.request<Schemas.V3SynchronizationUpload>({
      ...options,
      method: "GET",
      path: "/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads/{fileId}",
      pathParams: { sourceId: params.sourceId, synchronizationId: params.synchronizationId, fileId: params.fileId },
    });
  }

  /**
   * Remove a file upload entry associated with the synchronization
   *
   * `DELETE /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads/{fileId}`
   * OAuth Scopes: knowledge
   * Permissions (ALL): knowledge:synchronizationFileUpload:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--uploads--fileId-
   */
  async deleteKnowledgeSourceSynchronizationUpload(params: Knowledge_deleteKnowledgeSourceSynchronizationUploadParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads/{fileId}",
      pathParams: { sourceId: params.sourceId, synchronizationId: params.synchronizationId, fileId: params.fileId },
    });
  }

}
