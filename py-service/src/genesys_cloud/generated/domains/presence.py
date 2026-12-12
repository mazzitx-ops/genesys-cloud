"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Presence (presence) — 27 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class PresenceApi:
    """Synchronous Presence API (27 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_presence_definitions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresenceDefinitionEntityListing:
        """Get a list of Presence Definitions. View permission enforcement only applies to presence definitions assigned to a division

        GET /api/v2/presence/definitions
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:presenceDefinition:view
        Query params: deactivated, divisionId, localeCode
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-definitions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/presence/definitions',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_presence_definitions(
        self,
        *,
        body: _schemas.OrganizationPresenceDefinition | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresenceDefinition:
        """Create a Presence Definition

        POST /api/v2/presence/definitions
        OAuth Scopes: presence
        Permissions (ALL): presence:presenceDefinition:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-presence-definitions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/presence/definitions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_presence_definition(
        self,
        *,
        definition_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresenceDefinition:
        """Get a Presence Definition

        GET /api/v2/presence/definitions/{definitionId}
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:presenceDefinition:view
        Query params: localeCode
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-definitions--definitionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/presence/definitions/{definitionId}',
            path_params={'definitionId': definition_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_presence_definition(
        self,
        *,
        definition_id: str,
        body: _schemas.OrganizationPresenceDefinition | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresenceDefinition:
        """Update a Presence Definition

        PUT /api/v2/presence/definitions/{definitionId}
        OAuth Scopes: presence
        Permissions (ALL): presence:presenceDefinition:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presence-definitions--definitionId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/presence/definitions/{definitionId}',
            path_params={'definitionId': definition_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_presence_definition(
        self,
        *,
        definition_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Presence Definition

        DELETE /api/v2/presence/definitions/{definitionId}
        OAuth Scopes: presence
        Permissions (ANY): presence:presenceDefinition:delete, presence:presenceDefinition:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-presence-definitions--definitionId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/presence/definitions/{definitionId}',
            path_params={'definitionId': definition_id},
            headers=headers,
            timeout=timeout,
        )

    def get_presence_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PresenceSettings:
        """Get the presence settings

        GET /api/v2/presence/settings
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/presence/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_presence_settings(
        self,
        *,
        body: _schemas.PresenceSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PresenceSettings:
        """Update the presence settings

        PUT /api/v2/presence/settings
        OAuth Scopes: presence
        Permissions (ALL): presence:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presence-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/presence/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_presence_sources(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SourceEntityListing:
        """Get a list of Presence Sources

        GET /api/v2/presence/sources
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:source:view
        Query params: deactivated
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-sources
        """
        return self._http.request(
            method='GET',
            path='/api/v2/presence/sources',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_presence_sources(
        self,
        *,
        body: _schemas.Source | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Source:
        """Create a Presence Source

        POST /api/v2/presence/sources
        OAuth Scopes: presence
        Permissions (ALL): presence:source:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-presence-sources
        """
        return self._http.request(
            method='POST',
            path='/api/v2/presence/sources',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_presence_source(
        self,
        *,
        source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Source:
        """Get a Presence Source

        GET /api/v2/presence/sources/{sourceId}
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:source:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-sources--sourceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/presence/sources/{sourceId}',
            path_params={'sourceId': source_id},
            headers=headers,
            timeout=timeout,
        )

    def put_presence_source(
        self,
        *,
        source_id: str,
        body: _schemas.Source | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Source:
        """Update a Presence Source

        PUT /api/v2/presence/sources/{sourceId}
        OAuth Scopes: presence
        Permissions (ALL): presence:source:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presence-sources--sourceId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/presence/sources/{sourceId}',
            path_params={'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_presence_source(
        self,
        *,
        source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Presence Source

        DELETE /api/v2/presence/sources/{sourceId}
        OAuth Scopes: presence
        Permissions (ANY): presence:source:delete, presence:source:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-presence-sources--sourceId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/presence/sources/{sourceId}',
            path_params={'sourceId': source_id},
            headers=headers,
            timeout=timeout,
        )

    def get_presence_user_primarysource(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserPrimarySource:
        """Get a user's Primary Presence Source

        GET /api/v2/presence/users/{userId}/primarysource
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:userPrimarySource:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-users--userId--primarysource
        """
        return self._http.request(
            method='GET',
            path='/api/v2/presence/users/{userId}/primarysource',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_presence_user_primarysource(
        self,
        *,
        user_id: str,
        body: _schemas.UserPrimarySource | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserPrimarySource:
        """Update a user's Primary Presence Source

        PUT /api/v2/presence/users/{userId}/primarysource
        OAuth Scopes: presence
        Permissions (ALL): presence:userPrimarySource:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presence-users--userId--primarysource
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/presence/users/{userId}/primarysource',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_presencedefinitions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresenceEntityListing:
        """Get an Organization's list of Presence Definitions. Apps should migrate to use GET /api/v2/presence/definitions instead

        GET /api/v2/presencedefinitions
        OAuth Scopes: presence, presence:readonly
        Query params: pageNumber, pageSize, deleted, localeCode
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presencedefinitions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/presencedefinitions',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_presencedefinitions(
        self,
        *,
        body: _schemas.OrganizationPresence | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresence:
        """Create a Presence Definition. Apps should migrate to use POST /api/v2/presence/definitions instead

        POST /api/v2/presencedefinitions
        OAuth Scopes: presence
        Permissions (ALL): presence:presenceDefinition:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-presencedefinitions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/presencedefinitions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_presencedefinition(
        self,
        *,
        presence_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresence:
        """Get a Presence Definition. Apps should migrate to use GET /api/v2/presence/definitions/{definitionId} instead

        GET /api/v2/presencedefinitions/{presenceId}
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:presenceDefinition:view
        Query params: localeCode
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presencedefinitions--presenceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/presencedefinitions/{presenceId}',
            path_params={'presenceId': presence_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_presencedefinition(
        self,
        *,
        presence_id: str,
        body: _schemas.OrganizationPresence | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresence:
        """Update a Presence Definition. Apps should migrate to use PUT /api/v2/presence/definitions/{definitionId} instead)

        PUT /api/v2/presencedefinitions/{presenceId}
        OAuth Scopes: presence
        Permissions (ALL): presence:presenceDefinition:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presencedefinitions--presenceId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/presencedefinitions/{presenceId}',
            path_params={'presenceId': presence_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_presencedefinition(
        self,
        *,
        presence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete a Presence Definition. Apps should migrate to use DELETE /api/v2/presence/definitions/{definitionId} instead

        DELETE /api/v2/presencedefinitions/{presenceId}
        OAuth Scopes: presence
        Permissions (ALL): presence:presenceDefinition:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-presencedefinitions--presenceId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/presencedefinitions/{presenceId}',
            path_params={'presenceId': presence_id},
            headers=headers,
            timeout=timeout,
        )

    def get_systempresences(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.SystemPresence]:
        """Get the list of SystemPresences

        GET /api/v2/systempresences
        OAuth Scopes: presence, presence:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-systempresences
        """
        return self._http.request(
            method='GET',
            path='/api/v2/systempresences',
            headers=headers,
            timeout=timeout,
        )

    def put_users_presences_bulk(
        self,
        *,
        body: list[_schemas.MutableUserPresence] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.UserPresence]:
        """Update bulk user Presences

        PUT /api/v2/users/presences/bulk
        OAuth Scopes: presence, presence:readonly
        Permissions (ANY): presence:userPresence:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-presences-bulk
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/presences/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_users_presences_purecloud_bulk(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.UcUserPresence]:
        """Get bulk user presences for a Genesys Cloud (PURECLOUD) presence source

        GET /api/v2/users/presences/purecloud/bulk
        OAuth Scopes: presence, presence:readonly
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-presences-purecloud-bulk
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/presences/purecloud/bulk',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_users_presence_bulk(
        self,
        *,
        source_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.UcUserPresence]:
        """Get bulk user presences for a single presence source

        GET /api/v2/users/presences/{sourceId}/bulk
        OAuth Scopes: presence, presence:readonly
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-presences--sourceId--bulk
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/presences/{sourceId}/bulk',
            path_params={'sourceId': source_id},
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_user_presences_purecloud(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserPresence:
        """Get a user's Genesys Cloud presence.

        GET /api/v2/users/{userId}/presences/purecloud
        OAuth Scopes: presence, presence:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--presences-purecloud
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/presences/purecloud',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_user_presences_purecloud(
        self,
        *,
        user_id: str,
        body: _schemas.UserPresence | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserPresence:
        """Patch a Genesys Cloud user's presence

        PATCH /api/v2/users/{userId}/presences/purecloud
        OAuth Scopes: presence
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--presences-purecloud
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/presences/purecloud',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_user_presence(
        self,
        *,
        user_id: str,
        source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserPresence:
        """Get a user's Presence

        GET /api/v2/users/{userId}/presences/{sourceId}
        OAuth Scopes: presence, presence:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--presences--sourceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/presences/{sourceId}',
            path_params={'userId': user_id, 'sourceId': source_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_user_presence(
        self,
        *,
        user_id: str,
        source_id: str,
        body: _schemas.UserPresence | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserPresence:
        """Patch a user's Presence

        PATCH /api/v2/users/{userId}/presences/{sourceId}
        OAuth Scopes: presence
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--presences--sourceId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/presences/{sourceId}',
            path_params={'userId': user_id, 'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncPresenceApi:
    """Asynchronous Presence API (27 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_presence_definitions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresenceDefinitionEntityListing:
        """Get a list of Presence Definitions. View permission enforcement only applies to presence definitions assigned to a division

        GET /api/v2/presence/definitions
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:presenceDefinition:view
        Query params: deactivated, divisionId, localeCode
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-definitions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/presence/definitions',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_presence_definitions(
        self,
        *,
        body: _schemas.OrganizationPresenceDefinition | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresenceDefinition:
        """Create a Presence Definition

        POST /api/v2/presence/definitions
        OAuth Scopes: presence
        Permissions (ALL): presence:presenceDefinition:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-presence-definitions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/presence/definitions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_presence_definition(
        self,
        *,
        definition_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresenceDefinition:
        """Get a Presence Definition

        GET /api/v2/presence/definitions/{definitionId}
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:presenceDefinition:view
        Query params: localeCode
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-definitions--definitionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/presence/definitions/{definitionId}',
            path_params={'definitionId': definition_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_presence_definition(
        self,
        *,
        definition_id: str,
        body: _schemas.OrganizationPresenceDefinition | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresenceDefinition:
        """Update a Presence Definition

        PUT /api/v2/presence/definitions/{definitionId}
        OAuth Scopes: presence
        Permissions (ALL): presence:presenceDefinition:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presence-definitions--definitionId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/presence/definitions/{definitionId}',
            path_params={'definitionId': definition_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_presence_definition(
        self,
        *,
        definition_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Presence Definition

        DELETE /api/v2/presence/definitions/{definitionId}
        OAuth Scopes: presence
        Permissions (ANY): presence:presenceDefinition:delete, presence:presenceDefinition:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-presence-definitions--definitionId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/presence/definitions/{definitionId}',
            path_params={'definitionId': definition_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_presence_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PresenceSettings:
        """Get the presence settings

        GET /api/v2/presence/settings
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/presence/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_presence_settings(
        self,
        *,
        body: _schemas.PresenceSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PresenceSettings:
        """Update the presence settings

        PUT /api/v2/presence/settings
        OAuth Scopes: presence
        Permissions (ALL): presence:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presence-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/presence/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_presence_sources(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SourceEntityListing:
        """Get a list of Presence Sources

        GET /api/v2/presence/sources
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:source:view
        Query params: deactivated
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-sources
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/presence/sources',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_presence_sources(
        self,
        *,
        body: _schemas.Source | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Source:
        """Create a Presence Source

        POST /api/v2/presence/sources
        OAuth Scopes: presence
        Permissions (ALL): presence:source:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-presence-sources
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/presence/sources',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_presence_source(
        self,
        *,
        source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Source:
        """Get a Presence Source

        GET /api/v2/presence/sources/{sourceId}
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:source:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-sources--sourceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/presence/sources/{sourceId}',
            path_params={'sourceId': source_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_presence_source(
        self,
        *,
        source_id: str,
        body: _schemas.Source | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Source:
        """Update a Presence Source

        PUT /api/v2/presence/sources/{sourceId}
        OAuth Scopes: presence
        Permissions (ALL): presence:source:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presence-sources--sourceId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/presence/sources/{sourceId}',
            path_params={'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_presence_source(
        self,
        *,
        source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Presence Source

        DELETE /api/v2/presence/sources/{sourceId}
        OAuth Scopes: presence
        Permissions (ANY): presence:source:delete, presence:source:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-presence-sources--sourceId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/presence/sources/{sourceId}',
            path_params={'sourceId': source_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_presence_user_primarysource(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserPrimarySource:
        """Get a user's Primary Presence Source

        GET /api/v2/presence/users/{userId}/primarysource
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:userPrimarySource:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presence-users--userId--primarysource
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/presence/users/{userId}/primarysource',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_presence_user_primarysource(
        self,
        *,
        user_id: str,
        body: _schemas.UserPrimarySource | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserPrimarySource:
        """Update a user's Primary Presence Source

        PUT /api/v2/presence/users/{userId}/primarysource
        OAuth Scopes: presence
        Permissions (ALL): presence:userPrimarySource:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presence-users--userId--primarysource
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/presence/users/{userId}/primarysource',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_presencedefinitions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresenceEntityListing:
        """Get an Organization's list of Presence Definitions. Apps should migrate to use GET /api/v2/presence/definitions instead

        GET /api/v2/presencedefinitions
        OAuth Scopes: presence, presence:readonly
        Query params: pageNumber, pageSize, deleted, localeCode
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presencedefinitions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/presencedefinitions',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_presencedefinitions(
        self,
        *,
        body: _schemas.OrganizationPresence | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresence:
        """Create a Presence Definition. Apps should migrate to use POST /api/v2/presence/definitions instead

        POST /api/v2/presencedefinitions
        OAuth Scopes: presence
        Permissions (ALL): presence:presenceDefinition:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-presencedefinitions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/presencedefinitions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_presencedefinition(
        self,
        *,
        presence_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresence:
        """Get a Presence Definition. Apps should migrate to use GET /api/v2/presence/definitions/{definitionId} instead

        GET /api/v2/presencedefinitions/{presenceId}
        OAuth Scopes: presence, presence:readonly
        Permissions (ALL): presence:presenceDefinition:view
        Query params: localeCode
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-presencedefinitions--presenceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/presencedefinitions/{presenceId}',
            path_params={'presenceId': presence_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_presencedefinition(
        self,
        *,
        presence_id: str,
        body: _schemas.OrganizationPresence | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPresence:
        """Update a Presence Definition. Apps should migrate to use PUT /api/v2/presence/definitions/{definitionId} instead)

        PUT /api/v2/presencedefinitions/{presenceId}
        OAuth Scopes: presence
        Permissions (ALL): presence:presenceDefinition:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-presencedefinitions--presenceId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/presencedefinitions/{presenceId}',
            path_params={'presenceId': presence_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_presencedefinition(
        self,
        *,
        presence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete a Presence Definition. Apps should migrate to use DELETE /api/v2/presence/definitions/{definitionId} instead

        DELETE /api/v2/presencedefinitions/{presenceId}
        OAuth Scopes: presence
        Permissions (ALL): presence:presenceDefinition:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-presencedefinitions--presenceId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/presencedefinitions/{presenceId}',
            path_params={'presenceId': presence_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_systempresences(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.SystemPresence]:
        """Get the list of SystemPresences

        GET /api/v2/systempresences
        OAuth Scopes: presence, presence:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-systempresences
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/systempresences',
            headers=headers,
            timeout=timeout,
        )

    async def put_users_presences_bulk(
        self,
        *,
        body: list[_schemas.MutableUserPresence] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.UserPresence]:
        """Update bulk user Presences

        PUT /api/v2/users/presences/bulk
        OAuth Scopes: presence, presence:readonly
        Permissions (ANY): presence:userPresence:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-presences-bulk
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/presences/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_presences_purecloud_bulk(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.UcUserPresence]:
        """Get bulk user presences for a Genesys Cloud (PURECLOUD) presence source

        GET /api/v2/users/presences/purecloud/bulk
        OAuth Scopes: presence, presence:readonly
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-presences-purecloud-bulk
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/presences/purecloud/bulk',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_users_presence_bulk(
        self,
        *,
        source_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.UcUserPresence]:
        """Get bulk user presences for a single presence source

        GET /api/v2/users/presences/{sourceId}/bulk
        OAuth Scopes: presence, presence:readonly
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-presences--sourceId--bulk
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/presences/{sourceId}/bulk',
            path_params={'sourceId': source_id},
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_presences_purecloud(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserPresence:
        """Get a user's Genesys Cloud presence.

        GET /api/v2/users/{userId}/presences/purecloud
        OAuth Scopes: presence, presence:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--presences-purecloud
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/presences/purecloud',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_user_presences_purecloud(
        self,
        *,
        user_id: str,
        body: _schemas.UserPresence | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserPresence:
        """Patch a Genesys Cloud user's presence

        PATCH /api/v2/users/{userId}/presences/purecloud
        OAuth Scopes: presence
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--presences-purecloud
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/presences/purecloud',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_user_presence(
        self,
        *,
        user_id: str,
        source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserPresence:
        """Get a user's Presence

        GET /api/v2/users/{userId}/presences/{sourceId}
        OAuth Scopes: presence, presence:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--presences--sourceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/presences/{sourceId}',
            path_params={'userId': user_id, 'sourceId': source_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_user_presence(
        self,
        *,
        user_id: str,
        source_id: str,
        body: _schemas.UserPresence | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserPresence:
        """Patch a user's Presence

        PATCH /api/v2/users/{userId}/presences/{sourceId}
        OAuth Scopes: presence
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--presences--sourceId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/presences/{sourceId}',
            path_params={'userId': user_id, 'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['PresenceApi', 'AsyncPresenceApi']
