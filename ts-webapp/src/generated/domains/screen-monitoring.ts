/* eslint-disable */
// AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
// Domain: Screen Monitoring (screen-monitoring)
// Generated from gc-swagger/categories/*.json via `npm run generate`.

import type { CollectionFormat, GenesysHttpClient, QueryParamValue, RequestOptions } from "../../core/client.js";
import type * as Schemas from "../schemas.js";

export interface ScreenMonitoring_postConversationParticipantScreenmonitorsSessionsParams {
  /** Conversation ID */
  conversationId: string;
  /** Participant ID */
  participantId: string;
}

export interface ScreenMonitoring_getConversationParticipantScreenmonitorsSessionParams {
  /** Conversation ID */
  conversationId: string;
  /** Participant ID */
  participantId: string;
  /** Screen Monitoring ID */
  screenMonitoringId: string;
}

export interface ScreenMonitoring_deleteConversationParticipantScreenmonitorsSessionParams {
  /** Conversation ID */
  conversationId: string;
  /** Participant ID */
  participantId: string;
  /** Screen Monitoring ID */
  screenMonitoringId: string;
}

export interface ScreenMonitoring_postScreenmonitorsSessionsUsersDetailsParams {
  /** List of target user IDs */
  body: string[];
}

export interface ScreenMonitoring_putScreenmonitorsSettingsParams {
  /** Screen Monitor settings */
  body: Schemas.ScreenMonitorSettings;
}

export interface ScreenMonitoring_getScreenmonitorsUserSessionsParams {
  /** User ID */
  userId: string;
}

export interface ScreenMonitoring_postUserScreenmonitorsSessionsParams {
  /** User ID */
  userId: string;
}

export interface ScreenMonitoring_getUserScreenmonitorsSessionParams {
  /** User ID */
  userId: string;
  /** Screen Monitoring ID */
  screenMonitoringId: string;
}

export interface ScreenMonitoring_deleteUserScreenmonitorsSessionParams {
  /** User ID */
  userId: string;
  /** Screen Monitoring ID */
  screenMonitoringId: string;
}

/**
 * Screen Monitoring API (11 operations).
 * Real-time screen monitoring
 */
export class ScreenMonitoringApi {
  constructor(private readonly http: GenesysHttpClient) {}

  /**
   * Start a conversation-level screen monitoring session.
   *
   * `POST /api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions`
   * OAuth Scopes: screen-monitoring
   * Permissions (ANY): realtimeMonitor:screen:monitorConversation
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--screenmonitors-sessions
   */
  async postConversationParticipantScreenmonitorsSessions(params: ScreenMonitoring_postConversationParticipantScreenmonitorsSessionsParams, options?: RequestOptions): Promise<Schemas.StartScreenMonitorResponseBody> {
    return this.http.request<Schemas.StartScreenMonitorResponseBody>({
      ...options,
      method: "POST",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId },
    });
  }

  /**
   * Get a conversation-level screen monitoring session object using the supplied screenMonitoringId.
   *
   * `GET /api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions/{screenMonitoringId}`
   * OAuth Scopes: screen-monitoring, screen-monitoring:readonly
   * Permissions (ANY): realtimeMonitor:screen:monitorConversation
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--screenmonitors-sessions--screenMonitoringId-
   */
  async getConversationParticipantScreenmonitorsSession(params: ScreenMonitoring_getConversationParticipantScreenmonitorsSessionParams, options?: RequestOptions): Promise<Schemas.ScreenMonitoringSession> {
    return this.http.request<Schemas.ScreenMonitoringSession>({
      ...options,
      method: "GET",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions/{screenMonitoringId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, screenMonitoringId: params.screenMonitoringId },
    });
  }

  /**
   * Stop a conversation-level screen monitoring session.
   *
   * `DELETE /api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions/{screenMonitoringId}`
   * OAuth Scopes: screen-monitoring
   * Permissions (ANY): realtimeMonitor:screen:monitorConversation
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--participants--participantId--screenmonitors-sessions--screenMonitoringId-
   */
  async deleteConversationParticipantScreenmonitorsSession(params: ScreenMonitoring_deleteConversationParticipantScreenmonitorsSessionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions/{screenMonitoringId}",
      pathParams: { conversationId: params.conversationId, participantId: params.participantId, screenMonitoringId: params.screenMonitoringId },
    });
  }

  /**
   * Get the details of all screen monitoring sessions for the current organization.
   *
   * `GET /api/v2/screenmonitors/sessions/details`
   * OAuth Scopes: screen-monitoring, screen-monitoring:readonly
   * Permissions (ANY): realtimeMonitor:screenSession:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-screenmonitors-sessions-details
   */
  async getScreenmonitorsSessionsDetails(options?: RequestOptions): Promise<Schemas.ScreenMonitoringDetails> {
    return this.http.request<Schemas.ScreenMonitoringDetails>({
      ...options,
      method: "GET",
      path: "/api/v2/screenmonitors/sessions/details",
    });
  }

  /**
   * Get screen monitor session details for one or more users.
   *
   * `POST /api/v2/screenmonitors/sessions/users/details`
   * OAuth Scopes: screen-monitoring, screen-monitoring:readonly
   * Permissions (ANY): realtimeMonitor:screenSession:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-screenmonitors-sessions-users-details
   */
  async postScreenmonitorsSessionsUsersDetails(params: ScreenMonitoring_postScreenmonitorsSessionsUsersDetailsParams, options?: RequestOptions): Promise<Schemas.ScreenMonitoringUserDetailsEntityListing> {
    return this.http.request<Schemas.ScreenMonitoringUserDetailsEntityListing>({
      ...options,
      method: "POST",
      path: "/api/v2/screenmonitors/sessions/users/details",
      body: params.body,
    });
  }

  /**
   * Get the Screen Monitor Settings for the Organization
   *
   * `GET /api/v2/screenmonitors/settings`
   * OAuth Scopes: screen-monitoring, screen-monitoring:readonly
   * Permissions (ANY): realtimeMonitor:settings:view
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-screenmonitors-settings
   */
  async getScreenmonitorsSettings(options?: RequestOptions): Promise<Schemas.ScreenMonitorSettings> {
    return this.http.request<Schemas.ScreenMonitorSettings>({
      ...options,
      method: "GET",
      path: "/api/v2/screenmonitors/settings",
    });
  }

  /**
   * Update the Screen Monitor Settings for the Organization
   *
   * `PUT /api/v2/screenmonitors/settings`
   * OAuth Scopes: screen-monitoring
   * Permissions (ANY): realtimeMonitor:settings:edit
   * @see https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-screenmonitors-settings
   */
  async putScreenmonitorsSettings(params: ScreenMonitoring_putScreenmonitorsSettingsParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "PUT",
      path: "/api/v2/screenmonitors/settings",
      body: params.body,
    });
  }

  /**
   * Get all screen monitoring sessions for the supplied userId.
   *
   * `GET /api/v2/screenmonitors/users/{userId}/sessions`
   * OAuth Scopes: screen-monitoring, screen-monitoring:readonly
   * Permissions (ANY): realtimeMonitor:screen:monitorAgent, realtimeMonitor:screen:monitorConversation
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-screenmonitors-users--userId--sessions
   */
  async getScreenmonitorsUserSessions(params: ScreenMonitoring_getScreenmonitorsUserSessionsParams, options?: RequestOptions): Promise<Schemas.ScreenMonitoringSessionEntityListing> {
    return this.http.request<Schemas.ScreenMonitoringSessionEntityListing>({
      ...options,
      method: "GET",
      path: "/api/v2/screenmonitors/users/{userId}/sessions",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Start an agent-level screen monitoring session.
   *
   * `POST /api/v2/users/{userId}/screenmonitors/sessions`
   * OAuth Scopes: screen-monitoring
   * Permissions (ANY): realtimeMonitor:screen:monitorAgent
   * @see https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--screenmonitors-sessions
   */
  async postUserScreenmonitorsSessions(params: ScreenMonitoring_postUserScreenmonitorsSessionsParams, options?: RequestOptions): Promise<Schemas.StartScreenMonitorResponseBody> {
    return this.http.request<Schemas.StartScreenMonitorResponseBody>({
      ...options,
      method: "POST",
      path: "/api/v2/users/{userId}/screenmonitors/sessions",
      pathParams: { userId: params.userId },
    });
  }

  /**
   * Get an agent-level screen monitoring session object using the supplied screenMonitoringId.
   *
   * `GET /api/v2/users/{userId}/screenmonitors/sessions/{screenMonitoringId}`
   * OAuth Scopes: screen-monitoring, screen-monitoring:readonly
   * Permissions (ANY): realtimeMonitor:screen:monitorAgent
   * @see https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--screenmonitors-sessions--screenMonitoringId-
   */
  async getUserScreenmonitorsSession(params: ScreenMonitoring_getUserScreenmonitorsSessionParams, options?: RequestOptions): Promise<Schemas.ScreenMonitoringSession> {
    return this.http.request<Schemas.ScreenMonitoringSession>({
      ...options,
      method: "GET",
      path: "/api/v2/users/{userId}/screenmonitors/sessions/{screenMonitoringId}",
      pathParams: { userId: params.userId, screenMonitoringId: params.screenMonitoringId },
    });
  }

  /**
   * Stop an agent-level screen monitoring session.
   *
   * `DELETE /api/v2/users/{userId}/screenmonitors/sessions/{screenMonitoringId}`
   * OAuth Scopes: screen-monitoring
   * Permissions (ANY): realtimeMonitor:screen:monitorAgent
   * @see https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--screenmonitors-sessions--screenMonitoringId-
   */
  async deleteUserScreenmonitorsSession(params: ScreenMonitoring_deleteUserScreenmonitorsSessionParams, options?: RequestOptions): Promise<void> {
    return this.http.request<void>({
      ...options,
      method: "DELETE",
      path: "/api/v2/users/{userId}/screenmonitors/sessions/{screenMonitoringId}",
      pathParams: { userId: params.userId, screenMonitoringId: params.screenMonitoringId },
    });
  }

}
