"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Screen Monitoring (screen-monitoring) — 11 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class ScreenMonitoringApi:
    """Synchronous Screen Monitoring API (11 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_conversation_participant_screenmonitors_sessions(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StartScreenMonitorResponseBody:
        """Start a conversation-level screen monitoring session.

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions
        OAuth Scopes: screen-monitoring
        Permissions (ANY): realtimeMonitor:screen:monitorConversation
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--screenmonitors-sessions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_participant_screenmonitors_session(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        screen_monitoring_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringSession:
        """Get a conversation-level screen monitoring session object using the supplied screenMonitoringId.

        GET /api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions/{screenMonitoringId}
        OAuth Scopes: screen-monitoring, screen-monitoring:readonly
        Permissions (ANY): realtimeMonitor:screen:monitorConversation
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--screenmonitors-sessions--screenMonitoringId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions/{screenMonitoringId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'screenMonitoringId': screen_monitoring_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_conversation_participant_screenmonitors_session(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        screen_monitoring_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Stop a conversation-level screen monitoring session.

        DELETE /api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions/{screenMonitoringId}
        OAuth Scopes: screen-monitoring
        Permissions (ANY): realtimeMonitor:screen:monitorConversation
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--participants--participantId--screenmonitors-sessions--screenMonitoringId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions/{screenMonitoringId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'screenMonitoringId': screen_monitoring_id},
            headers=headers,
            timeout=timeout,
        )

    def get_screenmonitors_sessions_details(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringDetails:
        """Get the details of all screen monitoring sessions for the current organization.

        GET /api/v2/screenmonitors/sessions/details
        OAuth Scopes: screen-monitoring, screen-monitoring:readonly
        Permissions (ANY): realtimeMonitor:screenSession:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-screenmonitors-sessions-details
        """
        return self._http.request(
            method='GET',
            path='/api/v2/screenmonitors/sessions/details',
            headers=headers,
            timeout=timeout,
        )

    def post_screenmonitors_sessions_users_details(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringUserDetailsEntityListing:
        """Get screen monitor session details for one or more users.

        POST /api/v2/screenmonitors/sessions/users/details
        OAuth Scopes: screen-monitoring, screen-monitoring:readonly
        Permissions (ANY): realtimeMonitor:screenSession:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-screenmonitors-sessions-users-details
        """
        return self._http.request(
            method='POST',
            path='/api/v2/screenmonitors/sessions/users/details',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_screenmonitors_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitorSettings:
        """Get the Screen Monitor Settings for the Organization

        GET /api/v2/screenmonitors/settings
        OAuth Scopes: screen-monitoring, screen-monitoring:readonly
        Permissions (ANY): realtimeMonitor:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-screenmonitors-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/screenmonitors/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_screenmonitors_settings(
        self,
        *,
        body: _schemas.ScreenMonitorSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the Screen Monitor Settings for the Organization

        PUT /api/v2/screenmonitors/settings
        OAuth Scopes: screen-monitoring
        Permissions (ANY): realtimeMonitor:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-screenmonitors-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/screenmonitors/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_screenmonitors_user_sessions(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringSessionEntityListing:
        """Get all screen monitoring sessions for the supplied userId.

        GET /api/v2/screenmonitors/users/{userId}/sessions
        OAuth Scopes: screen-monitoring, screen-monitoring:readonly
        Permissions (ANY): realtimeMonitor:screen:monitorAgent, realtimeMonitor:screen:monitorConversation
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-screenmonitors-users--userId--sessions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/screenmonitors/users/{userId}/sessions',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def post_user_screenmonitors_sessions(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StartScreenMonitorResponseBody:
        """Start an agent-level screen monitoring session.

        POST /api/v2/users/{userId}/screenmonitors/sessions
        OAuth Scopes: screen-monitoring
        Permissions (ANY): realtimeMonitor:screen:monitorAgent
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--screenmonitors-sessions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/screenmonitors/sessions',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_user_screenmonitors_session(
        self,
        *,
        user_id: str,
        screen_monitoring_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringSession:
        """Get an agent-level screen monitoring session object using the supplied screenMonitoringId.

        GET /api/v2/users/{userId}/screenmonitors/sessions/{screenMonitoringId}
        OAuth Scopes: screen-monitoring, screen-monitoring:readonly
        Permissions (ANY): realtimeMonitor:screen:monitorAgent
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--screenmonitors-sessions--screenMonitoringId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/screenmonitors/sessions/{screenMonitoringId}',
            path_params={'userId': user_id, 'screenMonitoringId': screen_monitoring_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_user_screenmonitors_session(
        self,
        *,
        user_id: str,
        screen_monitoring_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Stop an agent-level screen monitoring session.

        DELETE /api/v2/users/{userId}/screenmonitors/sessions/{screenMonitoringId}
        OAuth Scopes: screen-monitoring
        Permissions (ANY): realtimeMonitor:screen:monitorAgent
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--screenmonitors-sessions--screenMonitoringId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/screenmonitors/sessions/{screenMonitoringId}',
            path_params={'userId': user_id, 'screenMonitoringId': screen_monitoring_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncScreenMonitoringApi:
    """Asynchronous Screen Monitoring API (11 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_conversation_participant_screenmonitors_sessions(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StartScreenMonitorResponseBody:
        """Start a conversation-level screen monitoring session.

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions
        OAuth Scopes: screen-monitoring
        Permissions (ANY): realtimeMonitor:screen:monitorConversation
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--screenmonitors-sessions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_participant_screenmonitors_session(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        screen_monitoring_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringSession:
        """Get a conversation-level screen monitoring session object using the supplied screenMonitoringId.

        GET /api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions/{screenMonitoringId}
        OAuth Scopes: screen-monitoring, screen-monitoring:readonly
        Permissions (ANY): realtimeMonitor:screen:monitorConversation
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--screenmonitors-sessions--screenMonitoringId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions/{screenMonitoringId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'screenMonitoringId': screen_monitoring_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversation_participant_screenmonitors_session(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        screen_monitoring_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Stop a conversation-level screen monitoring session.

        DELETE /api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions/{screenMonitoringId}
        OAuth Scopes: screen-monitoring
        Permissions (ANY): realtimeMonitor:screen:monitorConversation
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--participants--participantId--screenmonitors-sessions--screenMonitoringId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/screenmonitors/sessions/{screenMonitoringId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'screenMonitoringId': screen_monitoring_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_screenmonitors_sessions_details(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringDetails:
        """Get the details of all screen monitoring sessions for the current organization.

        GET /api/v2/screenmonitors/sessions/details
        OAuth Scopes: screen-monitoring, screen-monitoring:readonly
        Permissions (ANY): realtimeMonitor:screenSession:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-screenmonitors-sessions-details
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/screenmonitors/sessions/details',
            headers=headers,
            timeout=timeout,
        )

    async def post_screenmonitors_sessions_users_details(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringUserDetailsEntityListing:
        """Get screen monitor session details for one or more users.

        POST /api/v2/screenmonitors/sessions/users/details
        OAuth Scopes: screen-monitoring, screen-monitoring:readonly
        Permissions (ANY): realtimeMonitor:screenSession:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-screenmonitors-sessions-users-details
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/screenmonitors/sessions/users/details',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_screenmonitors_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitorSettings:
        """Get the Screen Monitor Settings for the Organization

        GET /api/v2/screenmonitors/settings
        OAuth Scopes: screen-monitoring, screen-monitoring:readonly
        Permissions (ANY): realtimeMonitor:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-screenmonitors-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/screenmonitors/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_screenmonitors_settings(
        self,
        *,
        body: _schemas.ScreenMonitorSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the Screen Monitor Settings for the Organization

        PUT /api/v2/screenmonitors/settings
        OAuth Scopes: screen-monitoring
        Permissions (ANY): realtimeMonitor:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-screenmonitors-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/screenmonitors/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_screenmonitors_user_sessions(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringSessionEntityListing:
        """Get all screen monitoring sessions for the supplied userId.

        GET /api/v2/screenmonitors/users/{userId}/sessions
        OAuth Scopes: screen-monitoring, screen-monitoring:readonly
        Permissions (ANY): realtimeMonitor:screen:monitorAgent, realtimeMonitor:screen:monitorConversation
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-screenmonitors-users--userId--sessions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/screenmonitors/users/{userId}/sessions',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_user_screenmonitors_sessions(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StartScreenMonitorResponseBody:
        """Start an agent-level screen monitoring session.

        POST /api/v2/users/{userId}/screenmonitors/sessions
        OAuth Scopes: screen-monitoring
        Permissions (ANY): realtimeMonitor:screen:monitorAgent
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--screenmonitors-sessions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/screenmonitors/sessions',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_screenmonitors_session(
        self,
        *,
        user_id: str,
        screen_monitoring_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringSession:
        """Get an agent-level screen monitoring session object using the supplied screenMonitoringId.

        GET /api/v2/users/{userId}/screenmonitors/sessions/{screenMonitoringId}
        OAuth Scopes: screen-monitoring, screen-monitoring:readonly
        Permissions (ANY): realtimeMonitor:screen:monitorAgent
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--screenmonitors-sessions--screenMonitoringId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/screenmonitors/sessions/{screenMonitoringId}',
            path_params={'userId': user_id, 'screenMonitoringId': screen_monitoring_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_user_screenmonitors_session(
        self,
        *,
        user_id: str,
        screen_monitoring_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Stop an agent-level screen monitoring session.

        DELETE /api/v2/users/{userId}/screenmonitors/sessions/{screenMonitoringId}
        OAuth Scopes: screen-monitoring
        Permissions (ANY): realtimeMonitor:screen:monitorAgent
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users--userId--screenmonitors-sessions--screenMonitoringId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/{userId}/screenmonitors/sessions/{screenMonitoringId}',
            path_params={'userId': user_id, 'screenMonitoringId': screen_monitoring_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['ScreenMonitoringApi', 'AsyncScreenMonitoringApi']
