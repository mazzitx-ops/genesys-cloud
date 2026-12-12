"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Dependencies (dependencies) — 3 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class DependenciesApi:
    """Synchronous Dependencies API (3 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_dependencies_type_entity_type_id_entity_id_connections_requiredby(
        self,
        *,
        entity_type: _t.Literal['Integration', 'DataAction', 'Credential'],
        entity_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyEntityListing:
        """Get entities that require the given entity

        GET /api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requiredby
        OAuth Scopes: dependencies:readonly
        Permissions (ANY): dependencies:dependency:view
        Query params: pageSize, beforeSourceType, beforeSourceId, afterSourceType, afterSourceId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dependencies-type--entityType--id--entityId--connections-requiredby
        """
        return self._http.request(
            method='GET',
            path='/api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requiredby',
            path_params={'entityType': entity_type, 'entityId': entity_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_dependencies_type_entity_type_id_entity_id_connections_requiredbycounts(
        self,
        *,
        entity_type: _t.Literal['Integration', 'DataAction', 'Credential'],
        entity_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyCount:
        """An estimated count of entities that depend on this entity, including indirect dependencies.

        GET /api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requiredbycounts
        OAuth Scopes: dependencies:readonly
        Permissions (ANY): dependencies:dependency:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dependencies-type--entityType--id--entityId--connections-requiredbycounts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requiredbycounts',
            path_params={'entityType': entity_type, 'entityId': entity_id},
            headers=headers,
            timeout=timeout,
        )

    def get_dependencies_type_entity_type_id_entity_id_connections_requires(
        self,
        *,
        entity_type: _t.Literal['Integration', 'DataAction', 'Credential'],
        entity_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyEntityListing:
        """Get entities that the given entity requires

        GET /api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requires
        OAuth Scopes: dependencies:readonly
        Permissions (ANY): dependencies:dependency:view
        Query params: pageSize, beforeSourceType, beforeSourceId, afterSourceType, afterSourceId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dependencies-type--entityType--id--entityId--connections-requires
        """
        return self._http.request(
            method='GET',
            path='/api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requires',
            path_params={'entityType': entity_type, 'entityId': entity_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncDependenciesApi:
    """Asynchronous Dependencies API (3 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_dependencies_type_entity_type_id_entity_id_connections_requiredby(
        self,
        *,
        entity_type: _t.Literal['Integration', 'DataAction', 'Credential'],
        entity_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyEntityListing:
        """Get entities that require the given entity

        GET /api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requiredby
        OAuth Scopes: dependencies:readonly
        Permissions (ANY): dependencies:dependency:view
        Query params: pageSize, beforeSourceType, beforeSourceId, afterSourceType, afterSourceId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dependencies-type--entityType--id--entityId--connections-requiredby
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requiredby',
            path_params={'entityType': entity_type, 'entityId': entity_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_dependencies_type_entity_type_id_entity_id_connections_requiredbycounts(
        self,
        *,
        entity_type: _t.Literal['Integration', 'DataAction', 'Credential'],
        entity_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyCount:
        """An estimated count of entities that depend on this entity, including indirect dependencies.

        GET /api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requiredbycounts
        OAuth Scopes: dependencies:readonly
        Permissions (ANY): dependencies:dependency:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dependencies-type--entityType--id--entityId--connections-requiredbycounts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requiredbycounts',
            path_params={'entityType': entity_type, 'entityId': entity_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_dependencies_type_entity_type_id_entity_id_connections_requires(
        self,
        *,
        entity_type: _t.Literal['Integration', 'DataAction', 'Credential'],
        entity_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyEntityListing:
        """Get entities that the given entity requires

        GET /api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requires
        OAuth Scopes: dependencies:readonly
        Permissions (ANY): dependencies:dependency:view
        Query params: pageSize, beforeSourceType, beforeSourceId, afterSourceType, afterSourceId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dependencies-type--entityType--id--entityId--connections-requires
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/dependencies/type/{entityType}/id/{entityId}/connections/requires',
            path_params={'entityType': entity_type, 'entityId': entity_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['DependenciesApi', 'AsyncDependenciesApi']
