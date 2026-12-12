/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Notifications (notifications)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface Notifications_getNotificationsAvailabletopicsParams {
  query?: {
    /** Which fields, if any, to expand */
    expand?: ("description" | "enforced" | "schema" | "visibility" | "transports" | "publicApiTemplateUriPaths" | "requiresPermissions" | "permissionDetails" | "topicParameters")[];
    /** Whether or not to include Preview topics */
    includePreview?: boolean;
  };
}

export interface Notifications_getNotificationsChannelsParams {
  query?: {
    /** Show user's channels for this specific token or across all tokens for this user and app.  Channel Ids for other access tokens will not be shown, but will be presented to show their existence. */
    includechannels?: "token" | "oauthclient";
  };
}

export interface Notifications_headNotificationsChannelParams {
  /** Channel ID */
  channelId: string;
}

export interface Notifications_getNotificationsChannelSubscriptionsParams {
  /** Channel ID */
  channelId: string;
}

export interface Notifications_postNotificationsChannelSubscriptionsParams {
  /** Channel ID */
  channelId: string;
  /** Body */
  body: Schemas.ChannelTopic[];
  query?: {
    /** Optionally prevent throwing of errors for failed permissions checks. */
    ignoreErrors?: boolean;
  };
}

export interface Notifications_putNotificationsChannelSubscriptionsParams {
  /** Channel ID */
  channelId: string;
  /** Body */
  body: Schemas.ChannelTopic[];
  query?: {
    /** Optionally prevent throwing of errors for failed permissions checks. */
    ignoreErrors?: boolean;
  };
}

export interface Notifications_deleteNotificationsChannelSubscriptionsParams {
  /** Channel ID */
  channelId: string;
}

/**
 * Notifications API (8 operations).
 * Channels, subscriptions, topics, mobile push registration
 * @see https://developer.genesys.cloud/notificationsalerts/notifications/notifications-apis
 */
export class NotificationsApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Get available notification topics.
   *
   * `GET /api/v2/notifications/availabletopics`
   * OAuth Scopes: notifications
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-notifications-availabletopics
   */
  async getNotificationsAvailabletopics(params: Notifications_getNotificationsAvailabletopicsParams = {}, options?: RequestOptions): Promise<Schemas.AvailableTopicEntityListing> {
    return this.http.request<Schemas.AvailableTopicEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/notifications/availabletopics",
      query: params.query as Record<string, QueryParamValue> | undefined,
      queryCollectionFormats: { expand: "multi" } as Record<string, CollectionFormat>,
    });
  }

  /**
   * The list of existing channels
   *
   * `GET /api/v2/notifications/channels`
   * OAuth Scopes: notifications
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-notifications-channels
   */
  async getNotificationsChannels(params: Notifications_getNotificationsChannelsParams = {}, options?: RequestOptions): Promise<Schemas.ChannelEntityListing> {
    return this.http.request<Schemas.ChannelEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/notifications/channels",
      query: params.query as Record<string, QueryParamValue> | undefined,
    });
  }

  /**
   * Create a new channel
   *
   * There is a limit of 20 channels per user/app combination. Creating a 21st channel will remove the channel with oldest last used date. Channels without an active connection will be removed first.
   *
   * `POST /api/v2/notifications/channels`
   * OAuth Scopes: notifications
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-notifications-channels
   */
  async postNotificationsChannels(options?: RequestOptions): Promise<Schemas.Channel> {
    return this.http.request<Schemas.Channel>({
      ...options,
      method: "POST",
      path: "/api/v2/notifications/channels",
    });
  }

  /**
   * Verify a channel still exists and is valid
   *
   * Returns a 200 OK if channel exists, and a 404 Not Found if it doesn't
   *
   * `HEAD /api/v2/notifications/channels/{channelId}`
   * OAuth Scopes: notifications
   * @see https://developer.genesys.cloud/devapps/api-explorer#head-api-v2-notifications-channels--channelId-
   */
  async headNotificationsChannel(params: Notifications_headNotificationsChannelParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "HEAD",
      path: "/api/v2/notifications/channels/{channelId}",
      pathParams: { channelId: params.channelId },
    });
  }

  /**
   * The list of all subscriptions for this channel
   *
   * `GET /api/v2/notifications/channels/{channelId}/subscriptions`
   * OAuth Scopes: notifications
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-notifications-channels--channelId--subscriptions
   */
  async getNotificationsChannelSubscriptions(params: Notifications_getNotificationsChannelSubscriptionsParams, options?: RequestOptions): Promise<Schemas.ChannelTopicEntityListing> {
    return this.http.request<Schemas.ChannelTopicEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/notifications/channels/{channelId}/subscriptions",
      pathParams: { channelId: params.channelId },
    });
  }

  /**
   * Add a list of subscriptions to the existing list of subscriptions
   *
   * `POST /api/v2/notifications/channels/{channelId}/subscriptions`
   * OAuth Scopes: notifications
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-notifications-channels--channelId--subscriptions
   */
  async postNotificationsChannelSubscriptions(params: Notifications_postNotificationsChannelSubscriptionsParams, options?: RequestOptions): Promise<Schemas.ChannelTopicEntityListing> {
    return this.http.request<Schemas.ChannelTopicEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/notifications/channels/{channelId}/subscriptions",
      pathParams: { channelId: params.channelId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Replace the current list of subscriptions with a new list.
   *
   * `PUT /api/v2/notifications/channels/{channelId}/subscriptions`
   * OAuth Scopes: notifications
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-notifications-channels--channelId--subscriptions
   */
  async putNotificationsChannelSubscriptions(params: Notifications_putNotificationsChannelSubscriptionsParams, options?: RequestOptions): Promise<Schemas.ChannelTopicEntityListing> {
    return this.http.request<Schemas.ChannelTopicEntityListing>({
      ...options,
      method: "PUT",
      path: "/api/v2/notifications/channels/{channelId}/subscriptions",
      pathParams: { channelId: params.channelId },
      query: params.query as Record<string, QueryParamValue> | undefined,
      body: params.body,
    });
  }

  /**
   * Remove all subscriptions
   *
   * `DELETE /api/v2/notifications/channels/{channelId}/subscriptions`
   * OAuth Scopes: notifications
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-notifications-channels--channelId--subscriptions
   */
  async deleteNotificationsChannelSubscriptions(params: Notifications_deleteNotificationsChannelSubscriptionsParams, options?: RequestOptions): Promise<unknown> {
    return this.http.request<unknown>({
      ...options,
      method: "DELETE",
      path: "/api/v2/notifications/channels/{channelId}/subscriptions",
      pathParams: { channelId: params.channelId },
    });
  }

}
