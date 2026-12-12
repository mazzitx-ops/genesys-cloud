/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Social Media (social-media)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface SocialMedia_postSocialmediaAnalyticsAggregatesJobsParams {
  /** query */
  body: Schemas.SocialMediaAsyncAggregationQuery;
}

export interface SocialMedia_getSocialmediaAnalyticsAggregatesJobParams {
  /** jobId */
  jobId: string;
}

export interface SocialMedia_getSocialmediaAnalyticsAggregatesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface SocialMedia_postSocialmediaAnalyticsMessagesJobsParams {
  /** query */
  body: Schemas.SocialMediaAsyncDetailQuery;
}

export interface SocialMedia_getSocialmediaAnalyticsMessagesJobParams {
  /** jobId */
  jobId: string;
}

export interface SocialMedia_getSocialmediaAnalyticsMessagesJobResultsParams {
  /** jobId */
  jobId: string;
  query?: {
    /** Cursor token to retrieve next page */
    cursor?: string;
  };
}

export interface SocialMedia_getSocialmediaEscalationrulesParams {
  query: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** One division ID */
    divisionId: string;
  };
}

export interface SocialMedia_postSocialmediaEscalationrulesParams {
  body?: Schemas.EscalationRuleRequest;
}

export interface SocialMedia_getSocialmediaEscalationruleParams {
  /** escalationRuleId */
  escalationRuleId: string;
  query?: {
    /** which fields, if any, to expand */
    expand?: "dataIngestionRule";
  };
}

export interface SocialMedia_putSocialmediaEscalationruleParams {
  /** escalationRuleId */
  escalationRuleId: string;
  body?: Schemas.EscalationRuleRequest;
}

export interface SocialMedia_deleteSocialmediaEscalationruleParams {
  /** escalationRuleId */
  escalationRuleId: string;
}

export interface SocialMedia_postSocialmediaEscalationsMessagesParams {
  body?: Schemas.ManualEscalationRequest;
  query: {
    /** One division ID */
    divisionId: string;
  };
}

export interface SocialMedia_getSocialmediaTopicsParams {
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** One or more division IDs. If nothing is provided, the social topics associated withthe list of divisions that the user has access to will be returned. */
    divisionIds?: string[];
    /** Determines whether to include soft-deleted items in the result. */
    includeDeleted?: boolean;
    /** Search for topic by name that contains the given search string, search is case insensitive */
    name?: string;
    /** One or more topic IDs to search through the topics. */
    ids?: string[];
  };
}

export interface SocialMedia_postSocialmediaTopicsParams {
  body?: Schemas.SocialTopicRequest;
}

export interface SocialMedia_getSocialmediaTopicParams {
  /** topicId */
  topicId: string;
  query?: {
    /** Determines whether to include soft-deleted items in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_patchSocialmediaTopicParams {
  /** topicId */
  topicId: string;
  body?: Schemas.SocialTopicPatchRequest;
}

export interface SocialMedia_deleteSocialmediaTopicParams {
  /** topicId */
  topicId: string;
  query?: {
    /** Determines whether a Social topic should be soft-deleted or hard-deleted (permanently removed). Set to false (soft-delete) by default. */
    hardDelete?: boolean;
  };
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesParams {
  /** topicId */
  topicId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Determines whether to include soft-deleted items in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_postSocialmediaTopicDataingestionrulesFacebookParams {
  /** topicId */
  topicId: string;
  body?: Schemas.FacebookDataIngestionRuleRequest;
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdParams {
  /** topicId */
  topicId: string;
  /** facebookIngestionRuleId */
  facebookIngestionRuleId: string;
  query?: {
    /** Determines whether to include soft-deleted items in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_putSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdParams {
  /** topicId */
  topicId: string;
  /** facebookIngestionRuleId */
  facebookIngestionRuleId: string;
  body?: Schemas.FacebookDataIngestionRuleRequest;
}

export interface SocialMedia_patchSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdParams {
  /** topicId */
  topicId: string;
  /** facebookIngestionRuleId */
  facebookIngestionRuleId: string;
  body?: Schemas.DataIngestionRuleStatusPatchRequest;
}

export interface SocialMedia_deleteSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdParams {
  /** topicId */
  topicId: string;
  /** facebookIngestionRuleId */
  facebookIngestionRuleId: string;
  query?: {
    /** Determines whether a Facebook data ingestion rule should be soft-deleted (have it's state set to deleted) or hard-deleted (permanently removed). Set to false (soft-delete) by default. */
    hardDelete?: boolean;
  };
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdVersionsParams {
  /** topicId */
  topicId: string;
  /** facebookIngestionRuleId */
  facebookIngestionRuleId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Determines whether to include soft-deleted items in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdVersionParams {
  /** topicId */
  topicId: string;
  /** facebookIngestionRuleId */
  facebookIngestionRuleId: string;
  /** version */
  dataIngestionRuleVersion: string;
  query?: {
    /** Determines whether to include soft-deleted item in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_postSocialmediaTopicDataingestionrulesInstagramParams {
  /** topicId */
  topicId: string;
  body?: Schemas.InstagramDataIngestionRuleRequest;
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdParams {
  /** topicId */
  topicId: string;
  /** instagramIngestionRuleId */
  instagramIngestionRuleId: string;
  query?: {
    /** Determines whether to include soft-deleted items in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_putSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdParams {
  /** topicId */
  topicId: string;
  /** instagramIngestionRuleId */
  instagramIngestionRuleId: string;
  body?: Schemas.InstagramDataIngestionRuleRequest;
}

export interface SocialMedia_patchSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdParams {
  /** topicId */
  topicId: string;
  /** instagramIngestionRuleId */
  instagramIngestionRuleId: string;
  body?: Schemas.DataIngestionRuleStatusPatchRequest;
}

export interface SocialMedia_deleteSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdParams {
  /** topicId */
  topicId: string;
  /** instagramIngestionRuleId */
  instagramIngestionRuleId: string;
  query?: {
    /** Determines whether a Instagram data ingestion rule should be soft-deleted (have it's state set to deleted) or hard-deleted (permanently removed). Set to false (soft-delete) by default. */
    hardDelete?: boolean;
  };
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdVersionsParams {
  /** topicId */
  topicId: string;
  /** instagramIngestionRuleId */
  instagramIngestionRuleId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Determines whether to include soft-deleted items in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdVersionParams {
  /** topicId */
  topicId: string;
  /** instagramIngestionRuleId */
  instagramIngestionRuleId: string;
  /** version */
  dataIngestionRuleVersion: string;
  query?: {
    /** Determines whether to include soft-deleted item in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_postSocialmediaTopicDataingestionrulesOpenParams {
  /** topicId */
  topicId: string;
  body?: Schemas.OpenDataIngestionRuleRequest;
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesOpenOpenIdParams {
  /** topicId */
  topicId: string;
  /** openId */
  openId: string;
  query?: {
    /** Determines whether to include soft-deleted items in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_putSocialmediaTopicDataingestionrulesOpenOpenIdParams {
  /** topicId */
  topicId: string;
  /** openId */
  openId: string;
  body?: Schemas.OpenDataIngestionRuleRequest;
}

export interface SocialMedia_patchSocialmediaTopicDataingestionrulesOpenOpenIdParams {
  /** topicId */
  topicId: string;
  /** openId */
  openId: string;
  body?: Schemas.DataIngestionRuleStatusPatchRequest;
}

export interface SocialMedia_deleteSocialmediaTopicDataingestionrulesOpenOpenIdParams {
  /** topicId */
  topicId: string;
  /** openId */
  openId: string;
  query?: {
    /** Determines whether a open data ingestion rule should be soft-deleted (have it's state set to deleted) or hard-deleted (permanently removed). Set to false (soft-delete) by default. */
    hardDelete?: boolean;
  };
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesOpenOpenIdVersionsParams {
  /** topicId */
  topicId: string;
  /** openId */
  openId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Determines whether to include soft-deleted items in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesOpenOpenIdVersionParams {
  /** topicId */
  topicId: string;
  /** openId */
  openId: string;
  /** version */
  dataIngestionRuleVersion: string;
  query?: {
    /** Determines whether to include soft-deleted item in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_postSocialmediaTopicDataingestionrulesOpenRuleIdMessagesBulkParams {
  /** Topic ID */
  topicId: string;
  /** Data Ingestion Rule ID */
  ruleId: string;
  /** NormalizedMessage */
  body: Schemas.OpenSocialMediaNormalizedMessage[];
}

export interface SocialMedia_postSocialmediaTopicDataingestionrulesOpenRuleIdReactionsBulkParams {
  /** Topic ID */
  topicId: string;
  /** Data Ingestion Rule ID */
  ruleId: string;
  /** NormalizedEvent */
  body: Schemas.OpenSocialMediaReactionsRequest;
}

export interface SocialMedia_postSocialmediaTopicDataingestionrulesTwitterParams {
  /** topicId */
  topicId: string;
  body?: Schemas.TwitterDataIngestionRuleRequest;
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdParams {
  /** topicId */
  topicId: string;
  /** twitterIngestionRuleId */
  twitterIngestionRuleId: string;
  query?: {
    /** Determines whether to include soft-deleted items in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_putSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdParams {
  /** topicId */
  topicId: string;
  /** twitterIngestionRuleId */
  twitterIngestionRuleId: string;
  body?: Schemas.TwitterDataIngestionRuleRequest;
}

export interface SocialMedia_patchSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdParams {
  /** topicId */
  topicId: string;
  /** twitterIngestionRuleId */
  twitterIngestionRuleId: string;
  body?: Schemas.DataIngestionRuleStatusPatchRequest;
}

export interface SocialMedia_deleteSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdParams {
  /** topicId */
  topicId: string;
  /** twitterIngestionRuleId */
  twitterIngestionRuleId: string;
  query?: {
    /** Determines whether a X (formally Twitter) data ingestion rule should be soft-deleted (have it's state set to deleted) or hard-deleted (permanently removed). Set to false (soft-delete) by default. */
    hardDelete?: boolean;
  };
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdVersionsParams {
  /** topicId */
  topicId: string;
  /** twitterIngestionRuleId */
  twitterIngestionRuleId: string;
  query?: {
    /** Page number */
    pageNumber?: number;
    /** Page size */
    pageSize?: number;
    /** Determines whether to include soft-deleted items in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_getSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdVersionParams {
  /** topicId */
  topicId: string;
  /** twitterIngestionRuleId */
  twitterIngestionRuleId: string;
  /** version */
  dataIngestionRuleVersion: string;
  query?: {
    /** Determines whether to include soft-deleted item in the result. */
    includeDeleted?: boolean;
  };
}

export interface SocialMedia_postSocialmediaTwitterHistoricalTweetsParams {
  /** TwitterDataHistoricalTweetRequest */
  body: Schemas.TwitterDataHistoricalTweetRequest;
}

/**
 * Social Media API (49 operations).
 * Resources and analytics related to social media listening and response
 */
export class SocialMediaApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Query for social media aggregates asynchronously
   *
   * `POST /api/v2/socialmedia/analytics/aggregates/jobs`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ANY): socialmedia:postAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-analytics-aggregates-jobs
   */
  async postSocialmediaAnalyticsAggregatesJobs(params: SocialMedia_postSocialmediaAnalyticsAggregatesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/socialmedia/analytics/aggregates/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for social media aggregates
   *
   * `GET /api/v2/socialmedia/analytics/aggregates/jobs/{jobId}`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ANY): socialmedia:postAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-analytics-aggregates-jobs--jobId-
   */
  async getSocialmediaAnalyticsAggregatesJob(params: SocialMedia_getSocialmediaAnalyticsAggregatesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/analytics/aggregates/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async social media query
   *
   * `GET /api/v2/socialmedia/analytics/aggregates/jobs/{jobId}/results`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ANY): socialmedia:postAggregate:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-analytics-aggregates-jobs--jobId--results
   */
  async getSocialmediaAnalyticsAggregatesJobResults(params: SocialMedia_getSocialmediaAnalyticsAggregatesJobResultsParams, options?: RequestOptions): Promise<Schemas.SocialMediaAsyncAggregateQueryResponse> {
    return this.http.request<Schemas.SocialMediaAsyncAggregateQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/analytics/aggregates/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Query for social media messages asynchronously
   *
   * `POST /api/v2/socialmedia/analytics/messages/jobs`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ANY): socialmedia:postDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-analytics-messages-jobs
   */
  async postSocialmediaAnalyticsMessagesJobs(params: SocialMedia_postSocialmediaAnalyticsMessagesJobsParams, options?: RequestOptions): Promise<Schemas.AsyncQueryResponse> {
    return this.http.request<Schemas.AsyncQueryResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/socialmedia/analytics/messages/jobs",
      body: params.body,
    });
  }

  /**
   * Get status for async query for social media messages job
   *
   * `GET /api/v2/socialmedia/analytics/messages/jobs/{jobId}`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ANY): socialmedia:postDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-analytics-messages-jobs--jobId-
   */
  async getSocialmediaAnalyticsMessagesJob(params: SocialMedia_getSocialmediaAnalyticsMessagesJobParams, options?: RequestOptions): Promise<Schemas.AsyncQueryStatus> {
    return this.http.request<Schemas.AsyncQueryStatus>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/analytics/messages/jobs/{jobId}",
      pathParams: { jobId: params.jobId },
    });
  }

  /**
   * Fetch a page of results for an async social media messages query
   *
   * `GET /api/v2/socialmedia/analytics/messages/jobs/{jobId}/results`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ANY): socialmedia:postDetail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-analytics-messages-jobs--jobId--results
   */
  async getSocialmediaAnalyticsMessagesJobResults(params: SocialMedia_getSocialmediaAnalyticsMessagesJobResultsParams, options?: RequestOptions): Promise<Schemas.SocialMediaAsyncDetailQueryResponse> {
    return this.http.request<Schemas.SocialMediaAsyncDetailQueryResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/analytics/messages/jobs/{jobId}/results",
      pathParams: { jobId: params.jobId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieve all escalation rules for a division.
   *
   * `GET /api/v2/socialmedia/escalationrules`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ANY): socialmedia:escalationRules:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-escalationrules
   */
  async getSocialmediaEscalationrules(params: SocialMedia_getSocialmediaEscalationrulesParams, options?: RequestOptions): Promise<Schemas.SocialEscalationResponseEntityListing> {
    return this.http.request<Schemas.SocialEscalationResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/escalationrules",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an escalation rule.
   *
   * `POST /api/v2/socialmedia/escalationrules`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:escalationRules:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-escalationrules
   */
  async postSocialmediaEscalationrules(params: SocialMedia_postSocialmediaEscalationrulesParams = {}, options?: RequestOptions): Promise<Schemas.EscalationRuleResponse> {
    return this.http.request<Schemas.EscalationRuleResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/socialmedia/escalationrules",
      body: params.body,
    });
  }

  /**
   * Get a single escalation rule.
   *
   * `GET /api/v2/socialmedia/escalationrules/{escalationRuleId}`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:escalationRules:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-escalationrules--escalationRuleId-
   */
  async getSocialmediaEscalationrule(params: SocialMedia_getSocialmediaEscalationruleParams, options?: RequestOptions): Promise<Schemas.EscalationRuleResponse> {
    return this.http.request<Schemas.EscalationRuleResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/escalationrules/{escalationRuleId}",
      pathParams: { escalationRuleId: params.escalationRuleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update the escalation rule.
   *
   * `PUT /api/v2/socialmedia/escalationrules/{escalationRuleId}`
   * OAuth Scopes: social-media
   * Permissions (ALL): socialmedia:escalationRules:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-escalationrules--escalationRuleId-
   */
  async putSocialmediaEscalationrule(params: SocialMedia_putSocialmediaEscalationruleParams, options?: RequestOptions): Promise<Schemas.EscalationRuleResponse> {
    return this.http.request<Schemas.EscalationRuleResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/socialmedia/escalationrules/{escalationRuleId}",
      pathParams: { escalationRuleId: params.escalationRuleId },
      body: params.body,
    });
  }

  /**
   * Delete an escalation rule.
   *
   * `DELETE /api/v2/socialmedia/escalationrules/{escalationRuleId}`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:escalationRules:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-escalationrules--escalationRuleId-
   */
  async deleteSocialmediaEscalationrule(params: SocialMedia_deleteSocialmediaEscalationruleParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/socialmedia/escalationrules/{escalationRuleId}",
      pathParams: { escalationRuleId: params.escalationRuleId },
    });
  }

  /**
   * Escalate message to a conversation manually
   *
   * `POST /api/v2/socialmedia/escalations/messages`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:message:escalate
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-escalations-messages
   */
  async postSocialmediaEscalationsMessages(params: SocialMedia_postSocialmediaEscalationsMessagesParams, options?: RequestOptions): Promise<Schemas.ManualEscalationResponse> {
    return this.http.request<Schemas.ManualEscalationResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/socialmedia/escalations/messages",
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Retrieve all social topics.
   *
   * `GET /api/v2/socialmedia/topics`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ANY): socialmedia:topic:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics
   */
  async getSocialmediaTopics(params: SocialMedia_getSocialmediaTopicsParams = {}, options?: RequestOptions): Promise<Schemas.SocialTopicWithDataIngestionRuleMetadataResponseEntityListing> {
    return this.http.request<Schemas.SocialTopicWithDataIngestionRuleMetadataResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { divisionIds: "multi", ids: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Create a social topic.
   *
   * `POST /api/v2/socialmedia/topics`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:topic:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics
   */
  async postSocialmediaTopics(params: SocialMedia_postSocialmediaTopicsParams = {}, options?: RequestOptions): Promise<Schemas.SocialTopicResponse> {
    return this.http.request<Schemas.SocialTopicResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/socialmedia/topics",
      body: params.body,
    });
  }

  /**
   * Get a single social topic.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ANY): socialmedia:topic:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId-
   */
  async getSocialmediaTopic(params: SocialMedia_getSocialmediaTopicParams, options?: RequestOptions): Promise<Schemas.SocialTopicWithDataIngestionRuleMetadataResponse> {
    return this.http.request<Schemas.SocialTopicWithDataIngestionRuleMetadataResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}",
      pathParams: { topicId: params.topicId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update a social topic.
   *
   * `PATCH /api/v2/socialmedia/topics/{topicId}`
   * OAuth Scopes: social-media
   * Permissions (ALL): socialmedia:topic:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId-
   */
  async patchSocialmediaTopic(params: SocialMedia_patchSocialmediaTopicParams, options?: RequestOptions): Promise<Schemas.SocialTopicResponse> {
    return this.http.request<Schemas.SocialTopicResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/socialmedia/topics/{topicId}",
      pathParams: { topicId: params.topicId },
      body: params.body,
    });
  }

  /**
   * Delete a social topic.
   *
   * `DELETE /api/v2/socialmedia/topics/{topicId}`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:topic:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId-
   */
  async deleteSocialmediaTopic(params: SocialMedia_deleteSocialmediaTopicParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/socialmedia/topics/{topicId}",
      pathParams: { topicId: params.topicId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieve all social topic data ingestion rules with pagination.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ANY): socialmedia:topic:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules
   */
  async getSocialmediaTopicDataingestionrules(params: SocialMedia_getSocialmediaTopicDataingestionrulesParams, options?: RequestOptions): Promise<Schemas.GenericDataIngestionRuleResponseEntityListing> {
    return this.http.request<Schemas.GenericDataIngestionRuleResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules",
      pathParams: { topicId: params.topicId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an Facebook data ingestion rule.
   *
   * `POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:facebookDataIngestionRule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook
   */
  async postSocialmediaTopicDataingestionrulesFacebook(params: SocialMedia_postSocialmediaTopicDataingestionrulesFacebookParams, options?: RequestOptions): Promise<Schemas.FacebookDataIngestionRuleResponse> {
    return this.http.request<Schemas.FacebookDataIngestionRuleResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook",
      pathParams: { topicId: params.topicId },
      body: params.body,
    });
  }

  /**
   * Get a single Facebook data ingestion rule.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:facebookDataIngestionRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId-
   */
  async getSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleId(params: SocialMedia_getSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdParams, options?: RequestOptions): Promise<Schemas.FacebookDataIngestionRuleResponse> {
    return this.http.request<Schemas.FacebookDataIngestionRuleResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}",
      pathParams: { topicId: params.topicId, facebookIngestionRuleId: params.facebookIngestionRuleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update the Facebook data ingestion rule.
   *
   * `PUT /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}`
   * OAuth Scopes: social-media
   * Permissions (ALL): socialmedia:facebookDataIngestionRule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId-
   */
  async putSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleId(params: SocialMedia_putSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdParams, options?: RequestOptions): Promise<Schemas.FacebookDataIngestionRuleResponse> {
    return this.http.request<Schemas.FacebookDataIngestionRuleResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}",
      pathParams: { topicId: params.topicId, facebookIngestionRuleId: params.facebookIngestionRuleId },
      body: params.body,
    });
  }

  /**
   * Update the status of a Facebook data ingestion rule.
   *
   * `PATCH /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}`
   * OAuth Scopes: social-media
   * Permissions (ALL): socialmedia:facebookDataIngestionRule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId-
   */
  async patchSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleId(params: SocialMedia_patchSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdParams, options?: RequestOptions): Promise<Schemas.FacebookDataIngestionRuleResponse> {
    return this.http.request<Schemas.FacebookDataIngestionRuleResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}",
      pathParams: { topicId: params.topicId, facebookIngestionRuleId: params.facebookIngestionRuleId },
      body: params.body,
    });
  }

  /**
   * Delete a Facebook data ingestion rule.
   *
   * `DELETE /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:facebookDataIngestionRule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId-
   */
  async deleteSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleId(params: SocialMedia_deleteSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}",
      pathParams: { topicId: params.topicId, facebookIngestionRuleId: params.facebookIngestionRuleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the Facebook data ingestion rule versions.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}/versions`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:facebookDataIngestionRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId--versions
   */
  async getSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdVersions(params: SocialMedia_getSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdVersionsParams, options?: RequestOptions): Promise<Schemas.FacebookDataIngestionRuleVersionResponseEntityListing> {
    return this.http.request<Schemas.FacebookDataIngestionRuleVersionResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}/versions",
      pathParams: { topicId: params.topicId, facebookIngestionRuleId: params.facebookIngestionRuleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a single Facebook data ingestion rule version.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}/versions/{dataIngestionRuleVersion}`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:facebookDataIngestionRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId--versions--dataIngestionRuleVersion-
   */
  async getSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdVersion(params: SocialMedia_getSocialmediaTopicDataingestionrulesFacebookFacebookIngestionRuleIdVersionParams, options?: RequestOptions): Promise<Schemas.FacebookDataIngestionRuleVersionResponse> {
    return this.http.request<Schemas.FacebookDataIngestionRuleVersionResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}/versions/{dataIngestionRuleVersion}",
      pathParams: { topicId: params.topicId, facebookIngestionRuleId: params.facebookIngestionRuleId, dataIngestionRuleVersion: params.dataIngestionRuleVersion },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an Instagram data ingestion rule.
   *
   * `POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:instagramDataIngestionRule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram
   */
  async postSocialmediaTopicDataingestionrulesInstagram(params: SocialMedia_postSocialmediaTopicDataingestionrulesInstagramParams, options?: RequestOptions): Promise<Schemas.InstagramDataIngestionRuleResponse> {
    return this.http.request<Schemas.InstagramDataIngestionRuleResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram",
      pathParams: { topicId: params.topicId },
      body: params.body,
    });
  }

  /**
   * Get a single Instagram data ingestion rule.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:instagramDataIngestionRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId-
   */
  async getSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleId(params: SocialMedia_getSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdParams, options?: RequestOptions): Promise<Schemas.InstagramDataIngestionRuleResponse> {
    return this.http.request<Schemas.InstagramDataIngestionRuleResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}",
      pathParams: { topicId: params.topicId, instagramIngestionRuleId: params.instagramIngestionRuleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update the Instagram data ingestion rule.
   *
   * `PUT /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}`
   * OAuth Scopes: social-media
   * Permissions (ALL): socialmedia:instagramDataIngestionRule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId-
   */
  async putSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleId(params: SocialMedia_putSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdParams, options?: RequestOptions): Promise<Schemas.InstagramDataIngestionRuleResponse> {
    return this.http.request<Schemas.InstagramDataIngestionRuleResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}",
      pathParams: { topicId: params.topicId, instagramIngestionRuleId: params.instagramIngestionRuleId },
      body: params.body,
    });
  }

  /**
   * Update the status of a Instagram data ingestion rule.
   *
   * `PATCH /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}`
   * OAuth Scopes: social-media
   * Permissions (ALL): socialmedia:instagramDataIngestionRule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId-
   */
  async patchSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleId(params: SocialMedia_patchSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdParams, options?: RequestOptions): Promise<Schemas.InstagramDataIngestionRuleResponse> {
    return this.http.request<Schemas.InstagramDataIngestionRuleResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}",
      pathParams: { topicId: params.topicId, instagramIngestionRuleId: params.instagramIngestionRuleId },
      body: params.body,
    });
  }

  /**
   * Delete a Instagram data ingestion rule.
   *
   * `DELETE /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:instagramDataIngestionRule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId-
   */
  async deleteSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleId(params: SocialMedia_deleteSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}",
      pathParams: { topicId: params.topicId, instagramIngestionRuleId: params.instagramIngestionRuleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the Instagram data ingestion rule versions.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}/versions`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:instagramDataIngestionRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId--versions
   */
  async getSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdVersions(params: SocialMedia_getSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdVersionsParams, options?: RequestOptions): Promise<Schemas.InstagramDataIngestionRuleVersionResponseEntityListing> {
    return this.http.request<Schemas.InstagramDataIngestionRuleVersionResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}/versions",
      pathParams: { topicId: params.topicId, instagramIngestionRuleId: params.instagramIngestionRuleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a single Instagram data ingestion rule version.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}/versions/{dataIngestionRuleVersion}`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:instagramDataIngestionRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId--versions--dataIngestionRuleVersion-
   */
  async getSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdVersion(params: SocialMedia_getSocialmediaTopicDataingestionrulesInstagramInstagramIngestionRuleIdVersionParams, options?: RequestOptions): Promise<Schemas.InstagramDataIngestionRuleVersionResponse> {
    return this.http.request<Schemas.InstagramDataIngestionRuleVersionResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}/versions/{dataIngestionRuleVersion}",
      pathParams: { topicId: params.topicId, instagramIngestionRuleId: params.instagramIngestionRuleId, dataIngestionRuleVersion: params.dataIngestionRuleVersion },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create an open data ingestion rule.
   *
   * `POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:openDataIngestionRule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-open
   */
  async postSocialmediaTopicDataingestionrulesOpen(params: SocialMedia_postSocialmediaTopicDataingestionrulesOpenParams, options?: RequestOptions): Promise<Schemas.OpenDataIngestionRuleResponse> {
    return this.http.request<Schemas.OpenDataIngestionRuleResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open",
      pathParams: { topicId: params.topicId },
      body: params.body,
    });
  }

  /**
   * Get a single open data ingestion rule.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:openDataIngestionRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId-
   */
  async getSocialmediaTopicDataingestionrulesOpenOpenId(params: SocialMedia_getSocialmediaTopicDataingestionrulesOpenOpenIdParams, options?: RequestOptions): Promise<Schemas.OpenDataIngestionRuleResponse> {
    return this.http.request<Schemas.OpenDataIngestionRuleResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}",
      pathParams: { topicId: params.topicId, openId: params.openId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update the open data ingestion rule.
   *
   * `PUT /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}`
   * OAuth Scopes: social-media
   * Permissions (ALL): socialmedia:openDataIngestionRule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId-
   */
  async putSocialmediaTopicDataingestionrulesOpenOpenId(params: SocialMedia_putSocialmediaTopicDataingestionrulesOpenOpenIdParams, options?: RequestOptions): Promise<Schemas.OpenDataIngestionRuleResponse> {
    return this.http.request<Schemas.OpenDataIngestionRuleResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}",
      pathParams: { topicId: params.topicId, openId: params.openId },
      body: params.body,
    });
  }

  /**
   * Update the status of a open data ingestion rule.
   *
   * `PATCH /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}`
   * OAuth Scopes: social-media
   * Permissions (ALL): socialmedia:openDataIngestionRule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId-
   */
  async patchSocialmediaTopicDataingestionrulesOpenOpenId(params: SocialMedia_patchSocialmediaTopicDataingestionrulesOpenOpenIdParams, options?: RequestOptions): Promise<Schemas.OpenDataIngestionRuleResponse> {
    return this.http.request<Schemas.OpenDataIngestionRuleResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}",
      pathParams: { topicId: params.topicId, openId: params.openId },
      body: params.body,
    });
  }

  /**
   * Delete a open data ingestion rule.
   *
   * `DELETE /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:openDataIngestionRule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId-
   */
  async deleteSocialmediaTopicDataingestionrulesOpenOpenId(params: SocialMedia_deleteSocialmediaTopicDataingestionrulesOpenOpenIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}",
      pathParams: { topicId: params.topicId, openId: params.openId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the Open data ingestion rule versions.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}/versions`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:openDataIngestionRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId--versions
   */
  async getSocialmediaTopicDataingestionrulesOpenOpenIdVersions(params: SocialMedia_getSocialmediaTopicDataingestionrulesOpenOpenIdVersionsParams, options?: RequestOptions): Promise<Schemas.OpenDataIngestionRuleVersionResponseEntityListing> {
    return this.http.request<Schemas.OpenDataIngestionRuleVersionResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}/versions",
      pathParams: { topicId: params.topicId, openId: params.openId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a single Open data ingestion rule version.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}/versions/{dataIngestionRuleVersion}`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:openDataIngestionRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId--versions--dataIngestionRuleVersion-
   */
  async getSocialmediaTopicDataingestionrulesOpenOpenIdVersion(params: SocialMedia_getSocialmediaTopicDataingestionrulesOpenOpenIdVersionParams, options?: RequestOptions): Promise<Schemas.OpenDataIngestionRuleVersionResponse> {
    return this.http.request<Schemas.OpenDataIngestionRuleVersionResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}/versions/{dataIngestionRuleVersion}",
      pathParams: { topicId: params.topicId, openId: params.openId, dataIngestionRuleVersion: params.dataIngestionRuleVersion },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Ingest a list of Open Social Messages
   *
   * Ingest a list of open social messages to an ingestion rule on a topic. This endpoint will ingest and enrich these messages.  In order to call this endpoint you will need OAuth token generated using OAuth client credentials authorized with at least social scope.
   *
   * `POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{ruleId}/messages/bulk`
   * OAuth Scopes: social-media
   * Permissions (ALL): socialmedia:message:receive
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-open--ruleId--messages-bulk
   */
  async postSocialmediaTopicDataingestionrulesOpenRuleIdMessagesBulk(params: SocialMedia_postSocialmediaTopicDataingestionrulesOpenRuleIdMessagesBulkParams, options?: RequestOptions): Promise<Schemas.OpenSocialNormalizedMessageEntityListing> {
    return this.http.request<Schemas.OpenSocialNormalizedMessageEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{ruleId}/messages/bulk",
      pathParams: { topicId: params.topicId, ruleId: params.ruleId },
      body: params.body,
    });
  }

  /**
   * Ingest a list of Open Social Reactions
   *
   * Ingest a list of open social reactions to an ingestion rule on a topic. This endpoint will ingest these reactions.  In order to call this endpoint you will need OAuth token generated using OAuth client credentials authorized with at least social scope.
   *
   * `POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{ruleId}/reactions/bulk`
   * OAuth Scopes: social-media
   * Permissions (ALL): socialmedia:reaction:receive
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-open--ruleId--reactions-bulk
   */
  async postSocialmediaTopicDataingestionrulesOpenRuleIdReactionsBulk(params: SocialMedia_postSocialmediaTopicDataingestionrulesOpenRuleIdReactionsBulkParams, options?: RequestOptions): Promise<Schemas.OpenSocialReactionsNormalizedEventEntityListing> {
    return this.http.request<Schemas.OpenSocialReactionsNormalizedEventEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{ruleId}/reactions/bulk",
      pathParams: { topicId: params.topicId, ruleId: params.ruleId },
      body: params.body,
    });
  }

  /**
   * Create an twitter data ingestion rule.
   *
   * `POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:twitterDataIngestionRule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter
   */
  async postSocialmediaTopicDataingestionrulesTwitter(params: SocialMedia_postSocialmediaTopicDataingestionrulesTwitterParams, options?: RequestOptions): Promise<Schemas.TwitterDataIngestionRuleResponse> {
    return this.http.request<Schemas.TwitterDataIngestionRuleResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter",
      pathParams: { topicId: params.topicId },
      body: params.body,
    });
  }

  /**
   * Get a single X (formally Twitter) data ingestion rule.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:twitterDataIngestionRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId-
   */
  async getSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleId(params: SocialMedia_getSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdParams, options?: RequestOptions): Promise<Schemas.TwitterDataIngestionRuleResponse> {
    return this.http.request<Schemas.TwitterDataIngestionRuleResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}",
      pathParams: { topicId: params.topicId, twitterIngestionRuleId: params.twitterIngestionRuleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Update the X (formally Twitter) data ingestion rule.
   *
   * `PUT /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}`
   * OAuth Scopes: social-media
   * Permissions (ALL): socialmedia:twitterDataIngestionRule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId-
   */
  async putSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleId(params: SocialMedia_putSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdParams, options?: RequestOptions): Promise<Schemas.TwitterDataIngestionRuleResponse> {
    return this.http.request<Schemas.TwitterDataIngestionRuleResponse>({
      ...options,
      method: "PUT",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}",
      pathParams: { topicId: params.topicId, twitterIngestionRuleId: params.twitterIngestionRuleId },
      body: params.body,
    });
  }

  /**
   * Update the status of a X (formally Twitter) data ingestion rule.
   *
   * `PATCH /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}`
   * OAuth Scopes: social-media
   * Permissions (ALL): socialmedia:twitterDataIngestionRule:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId-
   */
  async patchSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleId(params: SocialMedia_patchSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdParams, options?: RequestOptions): Promise<Schemas.TwitterDataIngestionRuleResponse> {
    return this.http.request<Schemas.TwitterDataIngestionRuleResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}",
      pathParams: { topicId: params.topicId, twitterIngestionRuleId: params.twitterIngestionRuleId },
      body: params.body,
    });
  }

  /**
   * Delete a X (formally Twitter) data ingestion rule.
   *
   * `DELETE /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}`
   * OAuth Scopes: social-media
   * Permissions (ANY): socialmedia:twitterDataIngestionRule:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId-
   */
  async deleteSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleId(params: SocialMedia_deleteSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}",
      pathParams: { topicId: params.topicId, twitterIngestionRuleId: params.twitterIngestionRuleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the Open data ingestion rule versions.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}/versions`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:twitterDataIngestionRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId--versions
   */
  async getSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdVersions(params: SocialMedia_getSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdVersionsParams, options?: RequestOptions): Promise<Schemas.TwitterDataIngestionRuleVersionResponseEntityListing> {
    return this.http.request<Schemas.TwitterDataIngestionRuleVersionResponseEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}/versions",
      pathParams: { topicId: params.topicId, twitterIngestionRuleId: params.twitterIngestionRuleId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a single X (formally Twitter) data ingestion rule version.
   *
   * `GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}/versions/{dataIngestionRuleVersion}`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:twitterDataIngestionRule:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId--versions--dataIngestionRuleVersion-
   */
  async getSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdVersion(params: SocialMedia_getSocialmediaTopicDataingestionrulesTwitterTwitterIngestionRuleIdVersionParams, options?: RequestOptions): Promise<Schemas.TwitterDataIngestionRuleVersionResponse> {
    return this.http.request<Schemas.TwitterDataIngestionRuleVersionResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}/versions/{dataIngestionRuleVersion}",
      pathParams: { topicId: params.topicId, twitterIngestionRuleId: params.twitterIngestionRuleId, dataIngestionRuleVersion: params.dataIngestionRuleVersion },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Retrieves historical tweet count for search terms, optional countries list and the current limit and usage for the organization.
   *
   * `POST /api/v2/socialmedia/twitter/historical/tweets`
   * OAuth Scopes: social-media, social-media:readonly
   * Permissions (ALL): socialmedia:twitterDataIngestionRule:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-twitter-historical-tweets
   */
  async postSocialmediaTwitterHistoricalTweets(params: SocialMedia_postSocialmediaTwitterHistoricalTweetsParams, options?: RequestOptions): Promise<Schemas.TwitterDataHistoricalTweetResponse> {
    return this.http.request<Schemas.TwitterDataHistoricalTweetResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/socialmedia/twitter/historical/tweets",
      body: params.body,
    });
  }

}
