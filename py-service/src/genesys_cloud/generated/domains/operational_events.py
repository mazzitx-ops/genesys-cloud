"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Operational Events (operational-events) — 4 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class OperationalEventsApi:
    """Synchronous Operational Events API (4 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_usage_events_aggregates_query(
        self,
        *,
        body: _schemas.EventAggregatesQueryRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EventAggregatesResponse:
        """Get aggregates for operational events in a timeframe.

        POST /api/v2/usage/events/aggregates/query
        OAuth Scopes: usage, usage:readonly
        Permissions (ALL): usage:events:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-events-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/usage/events/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_usage_events_definitions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EventDefinitionListing:
        """Get all operational event definitions

        GET /api/v2/usage/events/definitions
        OAuth Scopes: usage, usage:readonly
        Permissions (ALL): usage:events:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-events-definitions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/usage/events/definitions',
            headers=headers,
            timeout=timeout,
        )

    def get_usage_events_definition(
        self,
        *,
        event_definition_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EventDefinition:
        """Get an operational event definition by its id

        GET /api/v2/usage/events/definitions/{eventDefinitionId}
        OAuth Scopes: usage, usage:readonly
        Permissions (ALL): usage:events:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-events-definitions--eventDefinitionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/usage/events/definitions/{eventDefinitionId}',
            path_params={'eventDefinitionId': event_definition_id},
            headers=headers,
            timeout=timeout,
        )

    def post_usage_events_query(
        self,
        *,
        body: _schemas.EventQueryRequest | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EventQueryResponse:
        """Query operational events in a timeframe.

        POST /api/v2/usage/events/query
        OAuth Scopes: usage, usage:readonly
        Permissions (ALL): usage:events:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-events-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/usage/events/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncOperationalEventsApi:
    """Asynchronous Operational Events API (4 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_usage_events_aggregates_query(
        self,
        *,
        body: _schemas.EventAggregatesQueryRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EventAggregatesResponse:
        """Get aggregates for operational events in a timeframe.

        POST /api/v2/usage/events/aggregates/query
        OAuth Scopes: usage, usage:readonly
        Permissions (ALL): usage:events:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-events-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/usage/events/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_usage_events_definitions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EventDefinitionListing:
        """Get all operational event definitions

        GET /api/v2/usage/events/definitions
        OAuth Scopes: usage, usage:readonly
        Permissions (ALL): usage:events:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-events-definitions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/usage/events/definitions',
            headers=headers,
            timeout=timeout,
        )

    async def get_usage_events_definition(
        self,
        *,
        event_definition_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EventDefinition:
        """Get an operational event definition by its id

        GET /api/v2/usage/events/definitions/{eventDefinitionId}
        OAuth Scopes: usage, usage:readonly
        Permissions (ALL): usage:events:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-events-definitions--eventDefinitionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/usage/events/definitions/{eventDefinitionId}',
            path_params={'eventDefinitionId': event_definition_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_usage_events_query(
        self,
        *,
        body: _schemas.EventQueryRequest | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EventQueryResponse:
        """Query operational events in a timeframe.

        POST /api/v2/usage/events/query
        OAuth Scopes: usage, usage:readonly
        Permissions (ALL): usage:events:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-events-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/usage/events/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['OperationalEventsApi', 'AsyncOperationalEventsApi']
