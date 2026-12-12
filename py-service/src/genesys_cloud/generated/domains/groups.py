"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Groups (groups) — 14 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class GroupsApi:
    """Synchronous Groups API (14 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_fieldconfig(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FieldConfig:
        """Fetch field config for an entity type

        GET /api/v2/fieldconfig
        OAuth Scopes: users, users:readonly
        Query params: type
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fieldconfig
        """
        return self._http.request(
            method='GET',
            path='/api/v2/fieldconfig',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_groups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GroupEntityListing:
        """Get a group list

        GET /api/v2/groups
        OAuth Scopes: groups, groups:readonly
        Query params: pageSize, pageNumber, id, jabberId, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/groups',
            query=query,
            query_collection_formats={'id': 'multi', 'jabberId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_groups(
        self,
        *,
        body: _schemas.GroupCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Group:
        """Create a group

        POST /api/v2/groups
        OAuth Scopes: groups
        Permissions (ANY): directory:group:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-groups
        """
        return self._http.request(
            method='POST',
            path='/api/v2/groups',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_groups_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GroupsSearchResponse:
        """Search groups using the q64 value returned from a previous search

        GET /api/v2/groups/search
        OAuth Scopes: groups, groups:readonly
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/groups/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_groups_search(
        self,
        *,
        body: _schemas.GroupSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GroupsSearchResponse:
        """Search groups

        POST /api/v2/groups/search
        OAuth Scopes: groups
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-groups-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/groups/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_group(
        self,
        *,
        group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Group:
        """Get group

        GET /api/v2/groups/{groupId}
        OAuth Scopes: groups, groups:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/groups/{groupId}',
            path_params={'groupId': group_id},
            headers=headers,
            timeout=timeout,
        )

    def put_group(
        self,
        *,
        group_id: str,
        body: _schemas.GroupUpdate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Group:
        """Update group

        PUT /api/v2/groups/{groupId}
        OAuth Scopes: groups
        Permissions (ANY): directory:group:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-groups--groupId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/groups/{groupId}',
            path_params={'groupId': group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_group(
        self,
        *,
        group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete group

        DELETE /api/v2/groups/{groupId}
        OAuth Scopes: groups
        Permissions (ANY): directory:group:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-groups--groupId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/groups/{groupId}',
            path_params={'groupId': group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_group_individuals(
        self,
        *,
        group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserEntityListing:
        """Get all individuals associated with the group

        GET /api/v2/groups/{groupId}/individuals
        OAuth Scopes: groups, groups:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--individuals
        """
        return self._http.request(
            method='GET',
            path='/api/v2/groups/{groupId}/individuals',
            path_params={'groupId': group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_group_members(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserEntityListing:
        """Get group members, includes individuals, owners, and dynamically included people

        GET /api/v2/groups/{groupId}/members
        OAuth Scopes: groups, groups:readonly
        Query params: pageSize, pageNumber, sortOrder, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--members
        """
        return self._http.request(
            method='GET',
            path='/api/v2/groups/{groupId}/members',
            path_params={'groupId': group_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_group_members(
        self,
        *,
        group_id: str,
        body: _schemas.GroupMembersUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Add members

        POST /api/v2/groups/{groupId}/members
        OAuth Scopes: groups
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-groups--groupId--members
        """
        return self._http.request(
            method='POST',
            path='/api/v2/groups/{groupId}/members',
            path_params={'groupId': group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_group_members(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Remove members

        DELETE /api/v2/groups/{groupId}/members
        OAuth Scopes: groups
        Query params: ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-groups--groupId--members
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/groups/{groupId}/members',
            path_params={'groupId': group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_group_profile(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GroupProfile:
        """Get group profile

        GET /api/v2/groups/{groupId}/profile
        OAuth Scopes: groups, groups:readonly
        Query params: fields
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--profile
        """
        return self._http.request(
            method='GET',
            path='/api/v2/groups/{groupId}/profile',
            path_params={'groupId': group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_profiles_groups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GroupProfileEntityListing:
        """Get group profile listing

        GET /api/v2/profiles/groups
        OAuth Scopes: groups, groups:readonly
        Query params: pageSize, pageNumber, id, jabberId, sortOrder
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-profiles-groups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/profiles/groups',
            query=query,
            query_collection_formats={'id': 'multi', 'jabberId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

class AsyncGroupsApi:
    """Asynchronous Groups API (14 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_fieldconfig(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FieldConfig:
        """Fetch field config for an entity type

        GET /api/v2/fieldconfig
        OAuth Scopes: users, users:readonly
        Query params: type
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fieldconfig
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/fieldconfig',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_groups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GroupEntityListing:
        """Get a group list

        GET /api/v2/groups
        OAuth Scopes: groups, groups:readonly
        Query params: pageSize, pageNumber, id, jabberId, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/groups',
            query=query,
            query_collection_formats={'id': 'multi', 'jabberId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_groups(
        self,
        *,
        body: _schemas.GroupCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Group:
        """Create a group

        POST /api/v2/groups
        OAuth Scopes: groups
        Permissions (ANY): directory:group:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-groups
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/groups',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_groups_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GroupsSearchResponse:
        """Search groups using the q64 value returned from a previous search

        GET /api/v2/groups/search
        OAuth Scopes: groups, groups:readonly
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/groups/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_groups_search(
        self,
        *,
        body: _schemas.GroupSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GroupsSearchResponse:
        """Search groups

        POST /api/v2/groups/search
        OAuth Scopes: groups
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-groups-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/groups/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_group(
        self,
        *,
        group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Group:
        """Get group

        GET /api/v2/groups/{groupId}
        OAuth Scopes: groups, groups:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/groups/{groupId}',
            path_params={'groupId': group_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_group(
        self,
        *,
        group_id: str,
        body: _schemas.GroupUpdate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Group:
        """Update group

        PUT /api/v2/groups/{groupId}
        OAuth Scopes: groups
        Permissions (ANY): directory:group:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-groups--groupId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/groups/{groupId}',
            path_params={'groupId': group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_group(
        self,
        *,
        group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete group

        DELETE /api/v2/groups/{groupId}
        OAuth Scopes: groups
        Permissions (ANY): directory:group:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-groups--groupId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/groups/{groupId}',
            path_params={'groupId': group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_group_individuals(
        self,
        *,
        group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserEntityListing:
        """Get all individuals associated with the group

        GET /api/v2/groups/{groupId}/individuals
        OAuth Scopes: groups, groups:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--individuals
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/groups/{groupId}/individuals',
            path_params={'groupId': group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_group_members(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserEntityListing:
        """Get group members, includes individuals, owners, and dynamically included people

        GET /api/v2/groups/{groupId}/members
        OAuth Scopes: groups, groups:readonly
        Query params: pageSize, pageNumber, sortOrder, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--members
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/groups/{groupId}/members',
            path_params={'groupId': group_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_group_members(
        self,
        *,
        group_id: str,
        body: _schemas.GroupMembersUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Add members

        POST /api/v2/groups/{groupId}/members
        OAuth Scopes: groups
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-groups--groupId--members
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/groups/{groupId}/members',
            path_params={'groupId': group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_group_members(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Remove members

        DELETE /api/v2/groups/{groupId}/members
        OAuth Scopes: groups
        Query params: ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-groups--groupId--members
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/groups/{groupId}/members',
            path_params={'groupId': group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_group_profile(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GroupProfile:
        """Get group profile

        GET /api/v2/groups/{groupId}/profile
        OAuth Scopes: groups, groups:readonly
        Query params: fields
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--profile
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/groups/{groupId}/profile',
            path_params={'groupId': group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_profiles_groups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GroupProfileEntityListing:
        """Get group profile listing

        GET /api/v2/profiles/groups
        OAuth Scopes: groups, groups:readonly
        Query params: pageSize, pageNumber, id, jabberId, sortOrder
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-profiles-groups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/profiles/groups',
            query=query,
            query_collection_formats={'id': 'multi', 'jabberId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['GroupsApi', 'AsyncGroupsApi']
