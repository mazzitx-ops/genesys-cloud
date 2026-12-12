/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Chat (chat)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Chat_getChatsMessageParams {
  /** messageId */
  messageId: string;
}

export interface Chat_putChatsMessageReactionsParams {
  /** messageId */
  messageId: string;
  /** reactionUpdate */
  body: Schemas.ChatReactionUpdate;
}

export interface Chat_postChatsRoomsParams {
  /** Room properties */
  body: Schemas.CreateRoomRequest;
}

export interface Chat_getChatsRoomParams {
  /** roomJid */
  roomJid: string;
}

export interface Chat_patchChatsRoomParams {
  /** roomJid */
  roomJid: string;
  /** Room properties */
  body: Schemas.RoomUpdateRequest;
}

export interface Chat_getChatsRoomMessagesParams {
  /** roomJid */
  roomJid: string;
  query?: {
    /** The maximum number of messages to retrieve */
    limit?: string;
    /** The cutoff date for messages to retrieve */
    before?: string;
    /** The beginning date for messages to retrieve */
    after?: string;
    /** Whether to exclude metadata for messages */
    excludeMetadata?: boolean;
  };
}

export interface Chat_postChatsRoomMessagesParams {
  /** roomId */
  roomJid: string;
  /** messageBody */
  body: Schemas.SendMessageBody;
}

export interface Chat_postChatsRoomMessagesPinsParams {
  /** roomJid */
  roomJid: string;
  /** Pinned Message Ids */
  body: Schemas.PinnedMessageRequest;
}

export interface Chat_deleteChatsRoomMessagesPinParams {
  /** roomJid */
  roomJid: string;
  /** pinnedMessageId */
  pinnedMessageId: string;
}

export interface Chat_getChatsRoomMessageParams {
  /** roomJid */
  roomJid: string;
  /** messageIds, comma separated */
  messageIds: string;
}

export interface Chat_patchChatsRoomMessageParams {
  /** roomId */
  roomJid: string;
  /** messageId */
  messageId: string;
  /** messageBody */
  body: Schemas.SendMessageBody;
}

export interface Chat_deleteChatsRoomMessageParams {
  /** roomId */
  roomJid: string;
  /** messageId */
  messageId: string;
}

export interface Chat_getChatsRoomParticipantsParams {
  /** roomJid */
  roomJid: string;
  query?: {
    /** Whether to get users to notify */
    notify?: boolean;
  };
}

export interface Chat_getChatsRoomParticipantParams {
  /** roomJid */
  roomJid: string;
  /** participantJid */
  participantJid: string;
}

export interface Chat_postChatsRoomParticipantParams {
  /** roomJid */
  roomJid: string;
  /** userId */
  userId: string;
}

export interface Chat_deleteChatsRoomParticipantParams {
  /** roomJid */
  roomJid: string;
  /** userId */
  userId: string;
}

export interface Chat_putChatsSettingsParams {
  /** Chat */
  body: Schemas.ChatSettings;
}

export interface Chat_patchChatsSettingsParams {
  /** Chat */
  body: Schemas.ChatSettings;
}

export interface Chat_getChatsThreadMessagesParams {
  /** threadId */
  threadId: string;
  query?: {
    /** The maximum number of messages to retrieve */
    limit?: string;
    /** The cutoff date for messages to retrieve */
    before?: string;
    /** The beginning date for messages to retrieve */
    after?: string;
    /** Whether to exclude metadata for messages */
    excludeMetadata?: boolean;
  };
}

export interface Chat_postChatsUsersMeSettingsParams {
  body: Schemas.UserChatSettingsPost;
}

export interface Chat_patchChatsUsersMeSettingsParams {
  body: Schemas.UserSettingsForChat;
}

export interface Chat_getChatsUserParams {
  /** userId */
  userId: string;
}

export interface Chat_getChatsUserMessagesParams {
  /** userId */
  userId: string;
  query?: {
    /** The maximum number of messages to retrieve */
    limit?: string;
    /** The cutoff date for messages to retrieve */
    before?: string;
    /** The beginning date for messages to retrieve */
    after?: string;
    /** Whether to exclude metadata for messages */
    excludeMetadata?: boolean;
  };
}

export interface Chat_postChatsUserMessagesParams {
  /** userId */
  userId: string;
  /** message body */
  body: Schemas.SendMessageBody;
}

export interface Chat_postChatsUserMessagesPinsParams {
  /** userId */
  userId: string;
  /** Pinned Message Ids */
  body: Schemas.PinnedMessageRequest;
}

export interface Chat_deleteChatsUserMessagesPinParams {
  /** userId */
  userId: string;
  /** pinnedMessageId */
  pinnedMessageId: string;
}

export interface Chat_getChatsUserMessageParams {
  /** userId */
  userId: string;
  /** messageIds, comma separated */
  messageIds: string;
}

export interface Chat_patchChatsUserMessageParams {
  /** userId */
  userId: string;
  /** messageId */
  messageId: string;
  /** message body */
  body: Schemas.SendMessageBody;
}

export interface Chat_deleteChatsUserMessageParams {
  /** userId */
  userId: string;
  /** messageId */
  messageId: string;
}

export interface Chat_getChatsUserSettingsParams {
  /** User ID */
  userId: string;
}

export interface Chat_patchChatsUserSettingsParams {
  /** User ID */
  userId: string;
  body: Schemas.ChatUserSettings;
}

/** Chat API (34 operations). */
export class ChatApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get a message
   *
   * `GET /api/v2/chats/messages/{messageId}`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:1on1Message:view, chat:chat:access, chat:room:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-messages--messageId-
   */
  async getChatsMessage(params: Chat_getChatsMessageParams, options?: RequestOptions): Promise<Schemas.ChatMessageResponse> {
    return this.http.request<Schemas.ChatMessageResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/messages/{messageId}",
      pathParams: { messageId: params.messageId },
    });
  }

  /**
   * Update reactions to a message
   *
   * `PUT /api/v2/chats/messages/{messageId}/reactions`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:chat:access, chat:reactions:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-chats-messages--messageId--reactions
   */
  async putChatsMessageReactions(params: Chat_putChatsMessageReactionsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PUT",
      path: "/api/v2/chats/messages/{messageId}/reactions",
      pathParams: { messageId: params.messageId },
      body: params.body,
    });
  }

  /**
   * Create an adhoc room
   *
   * `POST /api/v2/chats/rooms`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:chat:access, chat:room:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-rooms
   */
  async postChatsRooms(params: Chat_postChatsRoomsParams, options?: RequestOptions): Promise<Schemas.CreateRoomResponse> {
    return this.http.request<Schemas.CreateRoomResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/chats/rooms",
      body: params.body,
    });
  }

  /**
   * Get a room
   *
   * `GET /api/v2/chats/rooms/{roomJid}`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:chat:access, chat:room:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid-
   */
  async getChatsRoom(params: Chat_getChatsRoomParams, options?: RequestOptions): Promise<Schemas.Room> {
    return this.http.request<Schemas.Room>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/rooms/{roomJid}",
      pathParams: { roomJid: params.roomJid },
    });
  }

  /**
   * Set properties for a room
   *
   * `PATCH /api/v2/chats/rooms/{roomJid}`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:chat:access, chat:room:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-rooms--roomJid-
   */
  async patchChatsRoom(params: Chat_patchChatsRoomParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PATCH",
      path: "/api/v2/chats/rooms/{roomJid}",
      pathParams: { roomJid: params.roomJid },
      body: params.body,
    });
  }

  /**
   * Get a room's message history
   *
   * `GET /api/v2/chats/rooms/{roomJid}/messages`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:chat:access, chat:room:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid--messages
   */
  async getChatsRoomMessages(params: Chat_getChatsRoomMessagesParams, options?: RequestOptions): Promise<Schemas.ChatMessageEntityListing> {
    return this.http.request<Schemas.ChatMessageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/rooms/{roomJid}/messages",
      pathParams: { roomJid: params.roomJid },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Send a message to a room
   *
   * `POST /api/v2/chats/rooms/{roomJid}/messages`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:chat:access, chat:roomMessage:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-rooms--roomJid--messages
   */
  async postChatsRoomMessages(params: Chat_postChatsRoomMessagesParams, options?: RequestOptions): Promise<Schemas.ChatSendMessageResponse> {
    return this.http.request<Schemas.ChatSendMessageResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/chats/rooms/{roomJid}/messages",
      pathParams: { roomJid: params.roomJid },
      body: params.body,
    });
  }

  /**
   * Add pinned messages for a room, up to a maximum of 5 pinned messages
   *
   * `POST /api/v2/chats/rooms/{roomJid}/messages/pins`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:chat:access, chat:room:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-rooms--roomJid--messages-pins
   */
  async postChatsRoomMessagesPins(params: Chat_postChatsRoomMessagesPinsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/chats/rooms/{roomJid}/messages/pins",
      pathParams: { roomJid: params.roomJid },
      body: params.body,
    });
  }

  /**
   * Remove a pinned message from a room
   *
   * `DELETE /api/v2/chats/rooms/{roomJid}/messages/pins/{pinnedMessageId}`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:chat:access, chat:room:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-rooms--roomJid--messages-pins--pinnedMessageId-
   */
  async deleteChatsRoomMessagesPin(params: Chat_deleteChatsRoomMessagesPinParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/chats/rooms/{roomJid}/messages/pins/{pinnedMessageId}",
      pathParams: { roomJid: params.roomJid, pinnedMessageId: params.pinnedMessageId },
    });
  }

  /**
   * Get messages by id(s) from a room
   *
   * `GET /api/v2/chats/rooms/{roomJid}/messages/{messageIds}`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:chat:access, chat:room:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid--messages--messageIds-
   */
  async getChatsRoomMessage(params: Chat_getChatsRoomMessageParams, options?: RequestOptions): Promise<Schemas.ChatMessageEntityListing> {
    return this.http.request<Schemas.ChatMessageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/rooms/{roomJid}/messages/{messageIds}",
      pathParams: { roomJid: params.roomJid, messageIds: params.messageIds },
    });
  }

  /**
   * Edit a message in a room
   *
   * `PATCH /api/v2/chats/rooms/{roomJid}/messages/{messageId}`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:chat:access, chat:roomMessage:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-rooms--roomJid--messages--messageId-
   */
  async patchChatsRoomMessage(params: Chat_patchChatsRoomMessageParams, options?: RequestOptions): Promise<Schemas.ChatSendMessageResponse> {
    return this.http.request<Schemas.ChatSendMessageResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/chats/rooms/{roomJid}/messages/{messageId}",
      pathParams: { roomJid: params.roomJid, messageId: params.messageId },
      body: params.body,
    });
  }

  /**
   * Delete a message in a room
   *
   * `DELETE /api/v2/chats/rooms/{roomJid}/messages/{messageId}`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:chat:access, chat:roomMessage:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-rooms--roomJid--messages--messageId-
   */
  async deleteChatsRoomMessage(params: Chat_deleteChatsRoomMessageParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/chats/rooms/{roomJid}/messages/{messageId}",
      pathParams: { roomJid: params.roomJid, messageId: params.messageId },
    });
  }

  /**
   * Get room participants in a room
   *
   * `GET /api/v2/chats/rooms/{roomJid}/participants`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:chat:access, chat:room:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid--participants
   */
  async getChatsRoomParticipants(params: Chat_getChatsRoomParticipantsParams, options?: RequestOptions): Promise<Schemas.RoomParticipantsResponse> {
    return this.http.request<Schemas.RoomParticipantsResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/rooms/{roomJid}/participants",
      pathParams: { roomJid: params.roomJid },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a room participant
   *
   * `GET /api/v2/chats/rooms/{roomJid}/participants/{participantJid}`
   * OAuth Scopes: organization, organization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid--participants--participantJid-
   */
  async getChatsRoomParticipant(params: Chat_getChatsRoomParticipantParams, options?: RequestOptions): Promise<Schemas.RoomParticipant> {
    return this.http.request<Schemas.RoomParticipant>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/rooms/{roomJid}/participants/{participantJid}",
      pathParams: { roomJid: params.roomJid, participantJid: params.participantJid },
    });
  }

  /**
   * Join a room
   *
   * `POST /api/v2/chats/rooms/{roomJid}/participants/{userId}`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:chat:access, chat:participant:add
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-rooms--roomJid--participants--userId-
   */
  async postChatsRoomParticipant(params: Chat_postChatsRoomParticipantParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/chats/rooms/{roomJid}/participants/{userId}",
      pathParams: { roomJid: params.roomJid, userId: params.userId },
    });
  }

  /**
   * Remove a user from a room.
   *
   * `DELETE /api/v2/chats/rooms/{roomJid}/participants/{userId}`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:chat:access, chat:participant:delete
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-rooms--roomJid--participants--userId-
   */
  async deleteChatsRoomParticipant(params: Chat_deleteChatsRoomParticipantParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/chats/rooms/{roomJid}/participants/{userId}",
      pathParams: { roomJid: params.roomJid, userId: params.userId },
    });
  }

  /**
   * Get Chat Settings.
   *
   * `GET /api/v2/chats/settings`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:setting:edit, chat:setting:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-settings
   */
  async getChatsSettings(options?: RequestOptions): Promise<Schemas.ChatSettings> {
    return this.http.request<Schemas.ChatSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/settings",
    });
  }

  /**
   * Update Chat Settings.
   *
   * `PUT /api/v2/chats/settings`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:setting:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-chats-settings
   */
  async putChatsSettings(params: Chat_putChatsSettingsParams, options?: RequestOptions): Promise<Schemas.ChatSettings> {
    return this.http.request<Schemas.ChatSettings>({
      ...options,
      method: "PUT",
      path: "/api/v2/chats/settings",
      body: params.body,
    });
  }

  /**
   * Patch Chat Settings.
   *
   * `PATCH /api/v2/chats/settings`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:setting:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-settings
   */
  async patchChatsSettings(params: Chat_patchChatsSettingsParams, options?: RequestOptions): Promise<Schemas.ChatSettings> {
    return this.http.request<Schemas.ChatSettings>({
      ...options,
      method: "PATCH",
      path: "/api/v2/chats/settings",
      body: params.body,
    });
  }

  /**
   * Get history by thread
   *
   * `GET /api/v2/chats/threads/{threadId}/messages`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:chat:access, chat:room:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-threads--threadId--messages
   */
  async getChatsThreadMessages(params: Chat_getChatsThreadMessagesParams, options?: RequestOptions): Promise<Schemas.ChatMessageEntityListing> {
    return this.http.request<Schemas.ChatMessageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/threads/{threadId}/messages",
      pathParams: { threadId: params.threadId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Get a user's chat settings
   *
   * `GET /api/v2/chats/users/me/settings`
   * OAuth Scopes: organization, organization:readonly
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users-me-settings
   */
  async getChatsUsersMeSettings(options?: RequestOptions): Promise<Schemas.UserSettingsForChat> {
    return this.http.request<Schemas.UserSettingsForChat>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/users/me/settings",
    });
  }

  /**
   * Create a user's chat settings
   *
   * `POST /api/v2/chats/users/me/settings`
   * OAuth Scopes: organization
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-users-me-settings
   */
  async postChatsUsersMeSettings(params: Chat_postChatsUsersMeSettingsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/chats/users/me/settings",
      body: params.body,
    });
  }

  /**
   * Update a user's chat settings
   *
   * `PATCH /api/v2/chats/users/me/settings`
   * OAuth Scopes: organization
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-users-me-settings
   */
  async patchChatsUsersMeSettings(params: Chat_patchChatsUsersMeSettingsParams, options?: RequestOptions): Promise<Schemas.UserSettingsForChat> {
    return this.http.request<Schemas.UserSettingsForChat>({
      ...options,
      method: "PATCH",
      path: "/api/v2/chats/users/me/settings",
      body: params.body,
    });
  }

  /**
   * Delete a user's chat settings
   *
   * `DELETE /api/v2/chats/users/me/settings`
   * OAuth Scopes: organization
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-users-me-settings
   */
  async deleteChatsUsersMeSettings(options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/chats/users/me/settings",
    });
  }

  /**
   * Get information for a 1on1
   *
   * `GET /api/v2/chats/users/{userId}`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:1on1:view, chat:chat:access
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users--userId-
   */
  async getChatsUser(params: Chat_getChatsUserParams, options?: RequestOptions): Promise<Schemas.OneOnOne> {
    return this.http.request<Schemas.OneOnOne>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/users/{userId}",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Get 1on1 History between a user
   *
   * `GET /api/v2/chats/users/{userId}/messages`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:1on1Message:view, chat:chat:access
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users--userId--messages
   */
  async getChatsUserMessages(params: Chat_getChatsUserMessagesParams, options?: RequestOptions): Promise<Schemas.ChatMessageResponse> {
    return this.http.request<Schemas.ChatMessageResponse>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/users/{userId}/messages",
      pathParams: { userId: params.userId },
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Send a message to a user
   *
   * `POST /api/v2/chats/users/{userId}/messages`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:1on1Message:add, chat:chat:access
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-users--userId--messages
   */
  async postChatsUserMessages(params: Chat_postChatsUserMessagesParams, options?: RequestOptions): Promise<Schemas.ChatSendMessageResponse> {
    return this.http.request<Schemas.ChatSendMessageResponse>({
      ...options,
      method: "POST",
      path: "/api/v2/chats/users/{userId}/messages",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Add pinned messages for a 1on1, up to a maximum of 5 pinned messages
   *
   * `POST /api/v2/chats/users/{userId}/messages/pins`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:1on1:edit, chat:chat:access
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-users--userId--messages-pins
   */
  async postChatsUserMessagesPins(params: Chat_postChatsUserMessagesPinsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "POST",
      path: "/api/v2/chats/users/{userId}/messages/pins",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

  /**
   * Remove a pinned message from a 1on1
   *
   * `DELETE /api/v2/chats/users/{userId}/messages/pins/{pinnedMessageId}`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:1on1:edit, chat:chat:access
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-users--userId--messages-pins--pinnedMessageId-
   */
  async deleteChatsUserMessagesPin(params: Chat_deleteChatsUserMessagesPinParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/chats/users/{userId}/messages/pins/{pinnedMessageId}",
      pathParams: { userId: params.userId, pinnedMessageId: params.pinnedMessageId },
    });
  }

  /**
   * Get messages by id(s) from a 1on1
   *
   * `GET /api/v2/chats/users/{userId}/messages/{messageIds}`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:1on1Message:view, chat:chat:access
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users--userId--messages--messageIds-
   */
  async getChatsUserMessage(params: Chat_getChatsUserMessageParams, options?: RequestOptions): Promise<Schemas.ChatMessageEntityListing> {
    return this.http.request<Schemas.ChatMessageEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/users/{userId}/messages/{messageIds}",
      pathParams: { userId: params.userId, messageIds: params.messageIds },
    });
  }

  /**
   * Edit a message to a user
   *
   * `PATCH /api/v2/chats/users/{userId}/messages/{messageId}`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:1on1Message:view, chat:chat:access
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-users--userId--messages--messageId-
   */
  async patchChatsUserMessage(params: Chat_patchChatsUserMessageParams, options?: RequestOptions): Promise<Schemas.ChatSendMessageResponse> {
    return this.http.request<Schemas.ChatSendMessageResponse>({
      ...options,
      method: "PATCH",
      path: "/api/v2/chats/users/{userId}/messages/{messageId}",
      pathParams: { userId: params.userId, messageId: params.messageId },
      body: params.body,
    });
  }

  /**
   * Delete a message to a user
   *
   * `DELETE /api/v2/chats/users/{userId}/messages/{messageId}`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:1on1Message:delete, chat:chat:access
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-users--userId--messages--messageId-
   */
  async deleteChatsUserMessage(params: Chat_deleteChatsUserMessageParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/chats/users/{userId}/messages/{messageId}",
      pathParams: { userId: params.userId, messageId: params.messageId },
    });
  }

  /**
   * Get a user's chat settings
   *
   * `GET /api/v2/chats/users/{userId}/settings`
   * OAuth Scopes: organization, organization:readonly
   * Permissions (ANY): chat:setting:view, chat:usersettings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users--userId--settings
   */
  async getChatsUserSettings(params: Chat_getChatsUserSettingsParams, options?: RequestOptions): Promise<Schemas.ChatUserSettings> {
    return this.http.request<Schemas.ChatUserSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/chats/users/{userId}/settings",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Update a user's chat settings
   *
   * `PATCH /api/v2/chats/users/{userId}/settings`
   * OAuth Scopes: organization
   * Permissions (ANY): chat:setting:edit, chat:usersettings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-users--userId--settings
   */
  async patchChatsUserSettings(params: Chat_patchChatsUserSettingsParams, options?: RequestOptions): Promise<Schemas.ChatUserSettings> {
    return this.http.request<Schemas.ChatUserSettings>({
      ...options,
      method: "PATCH",
      path: "/api/v2/chats/users/{userId}/settings",
      pathParams: { userId: params.userId },
      body: params.body,
    });
  }

}
