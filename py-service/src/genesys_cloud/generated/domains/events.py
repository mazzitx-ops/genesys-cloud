"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Events (events) — 4 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class EventsApi:
    """Synchronous Events API (4 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_events_conversations(
        self,
        *,
        body: _schemas.BatchConversationEventRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BatchEventResponse:
        """Publish Conversation Batch Events

        POST /api/v2/events/conversations
        OAuth Scopes: conversations
        Permissions (ANY): conversation:conversation:inject
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-events-conversations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/events/conversations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_events_routing_customkpiattributions(
        self,
        *,
        body: _schemas.BatchPredictiveRoutingCustomKpiAttributionEventRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BatchEventResponse:
        """Publish Predictive Routing Custom Kpi Attribution Batch Events

        POST /api/v2/events/routing/customkpiattributions
        OAuth Scopes: routing
        Permissions (ANY): routing:customKpiAttribution:inject
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-events-routing-customkpiattributions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/events/routing/customkpiattributions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_events_users_presence(
        self,
        *,
        body: _schemas.BatchUserPresenceEventRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BatchEventResponse:
        """Publish User Presence Status Batch Events

        POST /api/v2/events/users/presence
        OAuth Scopes: presence
        Permissions (ANY): presence:userPresence:inject
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-events-users-presence
        """
        return self._http.request(
            method='POST',
            path='/api/v2/events/users/presence',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_events_users_routingstatus(
        self,
        *,
        body: _schemas.BatchUserRoutingStatusEventRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BatchEventResponse:
        """Publish Agent Routing Status Batch Events

        POST /api/v2/events/users/routingstatus
        OAuth Scopes: routing
        Permissions (ANY): routing:routingstatus:inject
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-events-users-routingstatus
        """
        return self._http.request(
            method='POST',
            path='/api/v2/events/users/routingstatus',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncEventsApi:
    """Asynchronous Events API (4 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_events_conversations(
        self,
        *,
        body: _schemas.BatchConversationEventRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BatchEventResponse:
        """Publish Conversation Batch Events

        POST /api/v2/events/conversations
        OAuth Scopes: conversations
        Permissions (ANY): conversation:conversation:inject
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-events-conversations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/events/conversations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_events_routing_customkpiattributions(
        self,
        *,
        body: _schemas.BatchPredictiveRoutingCustomKpiAttributionEventRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BatchEventResponse:
        """Publish Predictive Routing Custom Kpi Attribution Batch Events

        POST /api/v2/events/routing/customkpiattributions
        OAuth Scopes: routing
        Permissions (ANY): routing:customKpiAttribution:inject
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-events-routing-customkpiattributions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/events/routing/customkpiattributions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_events_users_presence(
        self,
        *,
        body: _schemas.BatchUserPresenceEventRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BatchEventResponse:
        """Publish User Presence Status Batch Events

        POST /api/v2/events/users/presence
        OAuth Scopes: presence
        Permissions (ANY): presence:userPresence:inject
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-events-users-presence
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/events/users/presence',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_events_users_routingstatus(
        self,
        *,
        body: _schemas.BatchUserRoutingStatusEventRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BatchEventResponse:
        """Publish Agent Routing Status Batch Events

        POST /api/v2/events/users/routingstatus
        OAuth Scopes: routing
        Permissions (ANY): routing:routingstatus:inject
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-events-users-routingstatus
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/events/users/routingstatus',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['EventsApi', 'AsyncEventsApi']
