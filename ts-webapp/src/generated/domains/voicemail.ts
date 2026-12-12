/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Voicemail (voicemail)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Voicemail_getVoicemailGroupMailboxParams {
  /** groupId */
  groupId: string;
}

export interface Voicemail_getVoicemailGroupMessagesParams {
  /** Group ID */
  groupId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Voicemail_getVoicemailGroupPolicyParams {
  /** Group ID */
  groupId: string;
}

export interface Voicemail_patchVoicemailGroupPolicyParams {
  /** Group ID */
  groupId: string;
  /** The group's voicemail policy */
  body: Schemas.VoicemailGroupPolicy;
}

export interface Voicemail_getVoicemailMeMessagesParams {
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Voicemail_patchVoicemailMePolicyParams {
  /** The user's voicemail policy */
  body: Schemas.VoicemailUserPolicy;
}

export interface Voicemail_getVoicemailMessagesParams {
  query?: {
    /** An optional comma separated list of VoicemailMessage ids */
    ids?: string;
    /** If the caller is a known user, which fields, if any, to expand */
    expand?: ("callerUser.routingStatus" | "callerUser.primaryPresence" | "callerUser.conversationSummary" | "callerUser.outOfOffice" | "callerUser.geolocation" | "conversations" | "transcription")[];
  };
}

export interface Voicemail_postVoicemailMessagesParams {
  body?: Schemas.CopyVoicemailMessage;
}

export interface Voicemail_getVoicemailMessageParams {
  /** Message ID */
  messageId: string;
  query?: {
    /** If the caller is a known user, which fields, if any, to expand */
    expand?: ("callerUser.routingStatus" | "callerUser.primaryPresence" | "callerUser.conversationSummary" | "callerUser.outOfOffice" | "callerUser.geolocation" | "conversations" | "transcription")[];
  };
}

export interface Voicemail_putVoicemailMessageParams {
  /** Message ID */
  messageId: string;
  /** VoicemailMessage */
  body: Schemas.VoicemailMessage;
}

export interface Voicemail_patchVoicemailMessageParams {
  /** Message ID */
  messageId: string;
  /** VoicemailMessage */
  body: Schemas.VoicemailMessage;
}

export interface Voicemail_deleteVoicemailMessageParams {
  /** Message ID */
  messageId: string;
}

export interface Voicemail_getVoicemailMessageMediaParams {
  /** Message ID */
  messageId: string;
  query?: {
    /** The desired media format. */
    formatId?: "WAV" | "WEBM" | "WAV_ULAW" | "OGG_VORBIS" | "OGG_OPUS" | "MP3" | "NONE";
  };
}

export interface Voicemail_putVoicemailPolicyParams {
  /** Policy */
  body: Schemas.VoicemailOrganizationPolicy;
}

export interface Voicemail_getVoicemailQueueMessagesParams {
  /** Queue ID */
  queueId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

export interface Voicemail_getVoicemailSearchParams {
  query: {
    /** q64 */
    q64: string;
    /** expand */
    expand?: string[];
  };
}

export interface Voicemail_postVoicemailSearchParams {
  /** Search request options */
  body: Schemas.VoicemailSearchRequest;
}

export interface Voicemail_getVoicemailUserpolicyParams {
  /** User ID */
  userId: string;
}

export interface Voicemail_putVoicemailUserpolicyParams {
  /** User ID */
  userId: string;
  /** The user's voicemail policy */
  body: Schemas.VoicemailUserPolicy;
}

export interface Voicemail_patchVoicemailUserpolicyParams {
  /** User ID */
  userId: string;
  /** The user's voicemail policy */
  body: Schemas.VoicemailUserPolicy;
}

export interface Voicemail_getVoicemailUserMailboxParams {
  /** userId */
  userId: string;
}

export interface Voicemail_getVoicemailUserMessagesParams {
  /** User ID */
  userId: string;
  query?: {
    /** Page size */
    pageSize?: number;
    /** Page number */
    pageNumber?: number;
  };
}

/**
 * Voicemail API (27 operations).
 * Mailbox, messages, policy
 * @see https://developer.genesys.cloud/commdigital/voicemail/
 */
export class VoicemailApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get the group's mailbox information
   *
   * `GET /api/v2/voicemail/groups/{groupId}/mailbox`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-groups--groupId--mailbox
   */
  async getVoicemailGroupMailbox(params: Voicemail_getVoicemailGroupMailboxParams, options?: RequestOptions): Promise<Schemas.VoicemailMailboxInfo> {
    return this.http.request<Schemas.VoicemailMailboxInfo>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/groups/{groupId}/mailbox",
      pathParams: { groupId: params.groupId },
    });
  }

  /**
   * List voicemail messages
   *
   * `GET /api/v2/voicemail/groups/{groupId}/messages`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-groups--groupId--messages
   */
  async getVoicemailGroupMessages(params: Voicemail_getVoicemailGroupMessagesParams, options?: RequestOptions): Promise<Schemas.VoicemailMessageEntityListing> {
    return this.http.request<Schemas.VoicemailMessageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/groups/{groupId}/messages",
      pathParams: { groupId: params.groupId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a group's voicemail policy
   *
   * `GET /api/v2/voicemail/groups/{groupId}/policy`
   * OAuth Scopes: voicemail, voicemail:readonly
   * Permissions (ANY): voicemail:groupPolicy:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-groups--groupId--policy
   */
  async getVoicemailGroupPolicy(params: Voicemail_getVoicemailGroupPolicyParams, options?: RequestOptions): Promise<Schemas.VoicemailGroupPolicy> {
    return this.http.request<Schemas.VoicemailGroupPolicy>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/groups/{groupId}/policy",
      pathParams: { groupId: params.groupId },
    });
  }

  /**
   * Update a group's voicemail policy
   *
   * `PATCH /api/v2/voicemail/groups/{groupId}/policy`
   * OAuth Scopes: voicemail
   * Permissions (ANY): voicemail:groupPolicy:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-voicemail-groups--groupId--policy
   */
  async patchVoicemailGroupPolicy(params: Voicemail_patchVoicemailGroupPolicyParams, options?: RequestOptions): Promise<Schemas.VoicemailGroupPolicy> {
    return this.http.request<Schemas.VoicemailGroupPolicy>({
      ...options,
      method: "PATCH",
      path: "/api/v2/voicemail/groups/{groupId}/policy",
      pathParams: { groupId: params.groupId },
      body: params.body,
    });
  }

  /**
   * Get the current user's mailbox information
   *
   * `GET /api/v2/voicemail/mailbox`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-mailbox
   */
  async getVoicemailMailbox(options?: RequestOptions): Promise<Schemas.VoicemailMailboxInfo> {
    return this.http.request<Schemas.VoicemailMailboxInfo>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/mailbox",
    });
  }

  /**
   * Get the current user's mailbox information
   *
   * `GET /api/v2/voicemail/me/mailbox`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-me-mailbox
   */
  async getVoicemailMeMailbox(options?: RequestOptions): Promise<Schemas.VoicemailMailboxInfo> {
    return this.http.request<Schemas.VoicemailMailboxInfo>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/me/mailbox",
    });
  }

  /**
   * List voicemail messages
   *
   * `GET /api/v2/voicemail/me/messages`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-me-messages
   */
  async getVoicemailMeMessages(params: Voicemail_getVoicemailMeMessagesParams = {}, options?: RequestOptions): Promise<Schemas.VoicemailMessageEntityListing> {
    return this.http.request<Schemas.VoicemailMessageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/me/messages",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get the current user's voicemail policy
   *
   * `GET /api/v2/voicemail/me/policy`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-me-policy
   */
  async getVoicemailMePolicy(options?: RequestOptions): Promise<Schemas.VoicemailUserPolicy> {
    return this.http.request<Schemas.VoicemailUserPolicy>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/me/policy",
    });
  }

  /**
   * Update the current user's voicemail policy
   *
   * `PATCH /api/v2/voicemail/me/policy`
   * OAuth Scopes: voicemail
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-voicemail-me-policy
   */
  async patchVoicemailMePolicy(params: Voicemail_patchVoicemailMePolicyParams, options?: RequestOptions): Promise<Schemas.VoicemailUserPolicy> {
    return this.http.request<Schemas.VoicemailUserPolicy>({
      ...options,
      method: "PATCH",
      path: "/api/v2/voicemail/me/policy",
      body: params.body,
    });
  }

  /**
   * List voicemail messages
   *
   * `GET /api/v2/voicemail/messages`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-messages
   */
  async getVoicemailMessages(params: Voicemail_getVoicemailMessagesParams = {}, options?: RequestOptions): Promise<Schemas.VoicemailMessageEntityListing> {
    return this.http.request<Schemas.VoicemailMessageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/messages",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Copy a voicemail message to a user or group
   *
   * `POST /api/v2/voicemail/messages`
   * OAuth Scopes: voicemail
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-voicemail-messages
   */
  async postVoicemailMessages(params: Voicemail_postVoicemailMessagesParams = {}, options?: RequestOptions): Promise<Schemas.VoicemailMessage> {
    return this.http.request<Schemas.VoicemailMessage>({
      ...options,
      method: "POST",
      path: "/api/v2/voicemail/messages",
      body: params.body,
    });
  }

  /**
   * Delete all voicemail messages
   *
   * `DELETE /api/v2/voicemail/messages`
   * OAuth Scopes: voicemail
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-voicemail-messages
   */
  async deleteVoicemailMessages(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/voicemail/messages",
    });
  }

  /**
   * Get a voicemail message
   *
   * `GET /api/v2/voicemail/messages/{messageId}`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-messages--messageId-
   */
  async getVoicemailMessage(params: Voicemail_getVoicemailMessageParams, options?: RequestOptions): Promise<Schemas.VoicemailMessage> {
    return this.http.request<Schemas.VoicemailMessage>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/messages/{messageId}",
      pathParams: { messageId: params.messageId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Update a voicemail message
   *
   * A user voicemail can only be modified by its associated user. A group voicemail can only be modified by a user that is a member of the group. A queue voicemail can only be modified by a participant of the conversation the voicemail is associated with.
   *
   * `PUT /api/v2/voicemail/messages/{messageId}`
   * OAuth Scopes: voicemail
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-voicemail-messages--messageId-
   */
  async putVoicemailMessage(params: Voicemail_putVoicemailMessageParams, options?: RequestOptions): Promise<Schemas.VoicemailMessage> {
    return this.http.request<Schemas.VoicemailMessage>({
      ...options,
      method: "PUT",
      path: "/api/v2/voicemail/messages/{messageId}",
      pathParams: { messageId: params.messageId },
      body: params.body,
    });
  }

  /**
   * Update a voicemail message
   *
   * A user voicemail can only be modified by its associated user. A group voicemail can only be modified by a user that is a member of the group. A queue voicemail can only be modified by a participant of the conversation the voicemail is associated with.
   *
   * `PATCH /api/v2/voicemail/messages/{messageId}`
   * OAuth Scopes: voicemail
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-voicemail-messages--messageId-
   */
  async patchVoicemailMessage(params: Voicemail_patchVoicemailMessageParams, options?: RequestOptions): Promise<Schemas.VoicemailMessage> {
    return this.http.request<Schemas.VoicemailMessage>({
      ...options,
      method: "PATCH",
      path: "/api/v2/voicemail/messages/{messageId}",
      pathParams: { messageId: params.messageId },
      body: params.body,
    });
  }

  /**
   * Delete a voicemail message.
   *
   * A user voicemail can only be deleted by its associated user. A group voicemail can only be deleted by a user that is a member of the group. A queue voicemail can only be deleted by a user with the acd voicemail delete permission.
   *
   * `DELETE /api/v2/voicemail/messages/{messageId}`
   * OAuth Scopes: voicemail
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-voicemail-messages--messageId-
   */
  async deleteVoicemailMessage(params: Voicemail_deleteVoicemailMessageParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/voicemail/messages/{messageId}",
      pathParams: { messageId: params.messageId },
    });
  }

  /**
   * Get media playback URI for this voicemail message
   *
   * API should migrate to use GET api/v2/voicemail/messages/{messageId}/downloads
   *
   * `GET /api/v2/voicemail/messages/{messageId}/media`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-messages--messageId--media
   */
  async getVoicemailMessageMedia(params: Voicemail_getVoicemailMessageMediaParams, options?: RequestOptions): Promise<Schemas.VoicemailMediaInfo> {
    return this.http.request<Schemas.VoicemailMediaInfo>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/messages/{messageId}/media",
      pathParams: { messageId: params.messageId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a policy
   *
   * `GET /api/v2/voicemail/policy`
   * OAuth Scopes: voicemail, voicemail:readonly
   * Permissions (ALL): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-policy
   */
  async getVoicemailPolicy(options?: RequestOptions): Promise<Schemas.VoicemailOrganizationPolicy> {
    return this.http.request<Schemas.VoicemailOrganizationPolicy>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/policy",
    });
  }

  /**
   * Update a policy
   *
   * `PUT /api/v2/voicemail/policy`
   * OAuth Scopes: voicemail
   * Permissions (ALL): telephony:plugin:all
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-voicemail-policy
   */
  async putVoicemailPolicy(params: Voicemail_putVoicemailPolicyParams, options?: RequestOptions): Promise<Schemas.VoicemailOrganizationPolicy> {
    return this.http.request<Schemas.VoicemailOrganizationPolicy>({
      ...options,
      method: "PUT",
      path: "/api/v2/voicemail/policy",
      body: params.body,
    });
  }

  /**
   * List voicemail messages
   *
   * `GET /api/v2/voicemail/queues/{queueId}/messages`
   * OAuth Scopes: voicemail, voicemail:readonly
   * Permissions (ANY): voicemail:acdvoicemail:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-queues--queueId--messages
   */
  async getVoicemailQueueMessages(params: Voicemail_getVoicemailQueueMessagesParams, options?: RequestOptions): Promise<Schemas.VoicemailMessageEntityListing> {
    return this.http.request<Schemas.VoicemailMessageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/queues/{queueId}/messages",
      pathParams: { queueId: params.queueId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Search voicemails using the q64 value returned from a previous search
   *
   * `GET /api/v2/voicemail/search`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-search
   */
  async getVoicemailSearch(params: Voicemail_getVoicemailSearchParams, options?: RequestOptions): Promise<Schemas.VoicemailsSearchResponse> {
    return this.http.request<Schemas.VoicemailsSearchResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/search",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * Search voicemails
   *
   * `POST /api/v2/voicemail/search`
   * OAuth Scopes: voicemail, voicemail:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-voicemail-search
   */
  async postVoicemailSearch(params: Voicemail_postVoicemailSearchParams, options?: RequestOptions): Promise<Schemas.VoicemailsSearchResponse> {
    return this.http.request<Schemas.VoicemailsSearchResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/voicemail/search",
      body: params.body,
    });
  }

  /**
   * Get a user's voicemail policy
   *
   * `GET /api/v2/voicemail/userpolicies/{userId}`
   * OAuth Scopes: voicemail, voicemail:readonly
   * Permissions (ANY): telephony:plugin:all, voicemail:userPolicy:viewOther
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-userpolicies--userId-
   */
  async getVoicemailUserpolicy(params: Voicemail_getVoicemailUserpolicyParams, options?: RequestOptions): Promise<Schemas.VoicemailUserPolicy> {
    return this.http.request<Schemas.VoicemailUserPolicy>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/userpolicies/{userId}",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update a user's voicemail policy
   *
   * `PUT /api/v2/voicemail/userpolicies/{userId}`
   * OAuth Scopes: voicemail
   * Permissions (ANY): telephony:plugin:all, voicemail:userPolicy:viewOther
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-voicemail-userpolicies--userId-
   */
  async putVoicemailUserpolicy(params: Voicemail_putVoicemailUserpolicyParams, options?: RequestOptions): Promise<Schemas.VoicemailUserPolicy> {
    return this.http.request<Schemas.VoicemailUserPolicy>({
      ...options,
      method: "PUT",
      path: "/api/v2/voicemail/userpolicies/{userId}",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Update a user's voicemail policy
   *
   * `PATCH /api/v2/voicemail/userpolicies/{userId}`
   * OAuth Scopes: voicemail
   * Permissions (ANY): telephony:plugin:all, voicemail:userPolicy:viewOther
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-voicemail-userpolicies--userId-
   */
  async patchVoicemailUserpolicy(params: Voicemail_patchVoicemailUserpolicyParams, options?: RequestOptions): Promise<Schemas.VoicemailUserPolicy> {
    return this.http.request<Schemas.VoicemailUserPolicy>({
      ...options,
      method: "PATCH",
      path: "/api/v2/voicemail/userpolicies/{userId}",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Get a user's mailbox information
   *
   * `GET /api/v2/voicemail/users/{userId}/mailbox`
   * OAuth Scopes: voicemail, voicemail:readonly
   * Permissions (ANY): voicemail:mailbox:viewOther
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-users--userId--mailbox
   */
  async getVoicemailUserMailbox(params: Voicemail_getVoicemailUserMailboxParams, options?: RequestOptions): Promise<Schemas.VoicemailMailboxInfo> {
    return this.http.request<Schemas.VoicemailMailboxInfo>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/users/{userId}/mailbox",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * List voicemail messages
   *
   * `GET /api/v2/voicemail/users/{userId}/messages`
   * OAuth Scopes: voicemail, voicemail:readonly
   * Permissions (ANY): voicemail:voicemail:viewOther
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-users--userId--messages
   */
  async getVoicemailUserMessages(params: Voicemail_getVoicemailUserMessagesParams, options?: RequestOptions): Promise<Schemas.VoicemailMessageEntityListing> {
    return this.http.request<Schemas.VoicemailMessageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/voicemail/users/{userId}/messages",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

}
