"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Greetings (greetings) — 19 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class GreetingsApi:
    """Synchronous Greetings API (19 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_greetings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEntityListing:
        """Gets an Organization's Greetings

        GET /api/v2/greetings
        OAuth Scopes: greetings, greetings:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/greetings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_greetings(
        self,
        *,
        body: _schemas.Greeting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Greeting:
        """Create a Greeting for an Organization

        POST /api/v2/greetings
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-greetings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/greetings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_greetings_defaults(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DefaultGreetingList:
        """Get an Organization's DefaultGreetingList

        GET /api/v2/greetings/defaults
        OAuth Scopes: greetings, greetings:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings-defaults
        """
        return self._http.request(
            method='GET',
            path='/api/v2/greetings/defaults',
            headers=headers,
            timeout=timeout,
        )

    def put_greetings_defaults(
        self,
        *,
        body: _schemas.DefaultGreetingList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DefaultGreetingList:
        """Update an Organization's DefaultGreetingList

        PUT /api/v2/greetings/defaults
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-greetings-defaults
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/greetings/defaults',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_greeting(
        self,
        *,
        greeting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Greeting:
        """Get a Greeting with the given GreetingId

        GET /api/v2/greetings/{greetingId}
        OAuth Scopes: greetings, greetings:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/greetings/{greetingId}',
            path_params={'greetingId': greeting_id},
            headers=headers,
            timeout=timeout,
        )

    def put_greeting(
        self,
        *,
        greeting_id: str,
        body: _schemas.Greeting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Greeting:
        """Updates the Greeting with the given GreetingId

        PUT /api/v2/greetings/{greetingId}
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-greetings--greetingId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/greetings/{greetingId}',
            path_params={'greetingId': greeting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_greeting(
        self,
        *,
        greeting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Deletes a Greeting with the given GreetingId

        DELETE /api/v2/greetings/{greetingId}
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-greetings--greetingId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/greetings/{greetingId}',
            path_params={'greetingId': greeting_id},
            headers=headers,
            timeout=timeout,
        )

    def get_greeting_downloads(
        self,
        *,
        greeting_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GreetingMediaInfo:
        """Download a organization greeting recording

        GET /api/v2/greetings/{greetingId}/downloads
        OAuth Scopes: greetings, greetings:readonly
        Permissions (ANY): greetings:greeting:download
        Query params: formatId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId--downloads
        """
        return self._http.request(
            method='GET',
            path='/api/v2/greetings/{greetingId}/downloads',
            path_params={'greetingId': greeting_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_greeting_groups_downloads(
        self,
        *,
        greeting_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GreetingMediaInfo:
        """Download a group greeting recording

        GET /api/v2/greetings/{greetingId}/groups/downloads
        OAuth Scopes: greetings, greetings:readonly
        Permissions (ANY): greetings:groupGreeting:download
        Query params: formatId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId--groups-downloads
        """
        return self._http.request(
            method='GET',
            path='/api/v2/greetings/{greetingId}/groups/downloads',
            path_params={'greetingId': greeting_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_greeting_media(
        self,
        *,
        greeting_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GreetingMediaInfo:
        """Get media playback URI for this greeting

        GET /api/v2/greetings/{greetingId}/media
        OAuth Scopes: greetings, greetings:readonly
        Query params: formatId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId--media
        """
        return self._http.request(
            method='GET',
            path='/api/v2/greetings/{greetingId}/media',
            path_params={'greetingId': greeting_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_greeting_users_downloads(
        self,
        *,
        greeting_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GreetingMediaInfo:
        """Download a user greeting recording

        GET /api/v2/greetings/{greetingId}/users/downloads
        OAuth Scopes: greetings, greetings:readonly
        Permissions (ANY): greetings:greeting:download
        Query params: formatId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId--users-downloads
        """
        return self._http.request(
            method='GET',
            path='/api/v2/greetings/{greetingId}/users/downloads',
            path_params={'greetingId': greeting_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_group_greetings(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GreetingListing:
        """Get a list of the Group's Greetings

        GET /api/v2/groups/{groupId}/greetings
        OAuth Scopes: greetings, greetings:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--greetings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/groups/{groupId}/greetings',
            path_params={'groupId': group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_group_greetings(
        self,
        *,
        group_id: str,
        body: _schemas.Greeting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Greeting:
        """Creates a Greeting for a Group

        POST /api/v2/groups/{groupId}/greetings
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-groups--groupId--greetings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/groups/{groupId}/greetings',
            path_params={'groupId': group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_group_greetings_defaults(
        self,
        *,
        group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DefaultGreetingList:
        """Grabs the list of Default Greetings given a Group's ID

        GET /api/v2/groups/{groupId}/greetings/defaults
        OAuth Scopes: greetings, greetings:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--greetings-defaults
        """
        return self._http.request(
            method='GET',
            path='/api/v2/groups/{groupId}/greetings/defaults',
            path_params={'groupId': group_id},
            headers=headers,
            timeout=timeout,
        )

    def put_group_greetings_defaults(
        self,
        *,
        group_id: str,
        body: _schemas.DefaultGreetingList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DefaultGreetingList:
        """Updates the DefaultGreetingList of the specified Group

        PUT /api/v2/groups/{groupId}/greetings/defaults
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-groups--groupId--greetings-defaults
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/groups/{groupId}/greetings/defaults',
            path_params={'groupId': group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_user_greetings(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEntityListing:
        """Get a list of the User's Greetings

        GET /api/v2/users/{userId}/greetings
        OAuth Scopes: greetings, greetings:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--greetings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/greetings',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_user_greetings(
        self,
        *,
        user_id: str,
        body: _schemas.Greeting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Greeting:
        """Creates a Greeting for a User

        POST /api/v2/users/{userId}/greetings
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--greetings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/greetings',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_user_greetings_defaults(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DefaultGreetingList:
        """Grabs the list of Default Greetings given a User's ID

        GET /api/v2/users/{userId}/greetings/defaults
        OAuth Scopes: greetings, greetings:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--greetings-defaults
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/greetings/defaults',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_user_greetings_defaults(
        self,
        *,
        user_id: str,
        body: _schemas.DefaultGreetingList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DefaultGreetingList:
        """Updates the DefaultGreetingList of the specified User

        PUT /api/v2/users/{userId}/greetings/defaults
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--greetings-defaults
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/greetings/defaults',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncGreetingsApi:
    """Asynchronous Greetings API (19 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_greetings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEntityListing:
        """Gets an Organization's Greetings

        GET /api/v2/greetings
        OAuth Scopes: greetings, greetings:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/greetings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_greetings(
        self,
        *,
        body: _schemas.Greeting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Greeting:
        """Create a Greeting for an Organization

        POST /api/v2/greetings
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-greetings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/greetings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_greetings_defaults(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DefaultGreetingList:
        """Get an Organization's DefaultGreetingList

        GET /api/v2/greetings/defaults
        OAuth Scopes: greetings, greetings:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings-defaults
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/greetings/defaults',
            headers=headers,
            timeout=timeout,
        )

    async def put_greetings_defaults(
        self,
        *,
        body: _schemas.DefaultGreetingList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DefaultGreetingList:
        """Update an Organization's DefaultGreetingList

        PUT /api/v2/greetings/defaults
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-greetings-defaults
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/greetings/defaults',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_greeting(
        self,
        *,
        greeting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Greeting:
        """Get a Greeting with the given GreetingId

        GET /api/v2/greetings/{greetingId}
        OAuth Scopes: greetings, greetings:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/greetings/{greetingId}',
            path_params={'greetingId': greeting_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_greeting(
        self,
        *,
        greeting_id: str,
        body: _schemas.Greeting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Greeting:
        """Updates the Greeting with the given GreetingId

        PUT /api/v2/greetings/{greetingId}
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-greetings--greetingId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/greetings/{greetingId}',
            path_params={'greetingId': greeting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_greeting(
        self,
        *,
        greeting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Deletes a Greeting with the given GreetingId

        DELETE /api/v2/greetings/{greetingId}
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-greetings--greetingId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/greetings/{greetingId}',
            path_params={'greetingId': greeting_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_greeting_downloads(
        self,
        *,
        greeting_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GreetingMediaInfo:
        """Download a organization greeting recording

        GET /api/v2/greetings/{greetingId}/downloads
        OAuth Scopes: greetings, greetings:readonly
        Permissions (ANY): greetings:greeting:download
        Query params: formatId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId--downloads
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/greetings/{greetingId}/downloads',
            path_params={'greetingId': greeting_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_greeting_groups_downloads(
        self,
        *,
        greeting_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GreetingMediaInfo:
        """Download a group greeting recording

        GET /api/v2/greetings/{greetingId}/groups/downloads
        OAuth Scopes: greetings, greetings:readonly
        Permissions (ANY): greetings:groupGreeting:download
        Query params: formatId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId--groups-downloads
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/greetings/{greetingId}/groups/downloads',
            path_params={'greetingId': greeting_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_greeting_media(
        self,
        *,
        greeting_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GreetingMediaInfo:
        """Get media playback URI for this greeting

        GET /api/v2/greetings/{greetingId}/media
        OAuth Scopes: greetings, greetings:readonly
        Query params: formatId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId--media
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/greetings/{greetingId}/media',
            path_params={'greetingId': greeting_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_greeting_users_downloads(
        self,
        *,
        greeting_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GreetingMediaInfo:
        """Download a user greeting recording

        GET /api/v2/greetings/{greetingId}/users/downloads
        OAuth Scopes: greetings, greetings:readonly
        Permissions (ANY): greetings:greeting:download
        Query params: formatId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-greetings--greetingId--users-downloads
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/greetings/{greetingId}/users/downloads',
            path_params={'greetingId': greeting_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_group_greetings(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GreetingListing:
        """Get a list of the Group's Greetings

        GET /api/v2/groups/{groupId}/greetings
        OAuth Scopes: greetings, greetings:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--greetings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/groups/{groupId}/greetings',
            path_params={'groupId': group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_group_greetings(
        self,
        *,
        group_id: str,
        body: _schemas.Greeting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Greeting:
        """Creates a Greeting for a Group

        POST /api/v2/groups/{groupId}/greetings
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-groups--groupId--greetings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/groups/{groupId}/greetings',
            path_params={'groupId': group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_group_greetings_defaults(
        self,
        *,
        group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DefaultGreetingList:
        """Grabs the list of Default Greetings given a Group's ID

        GET /api/v2/groups/{groupId}/greetings/defaults
        OAuth Scopes: greetings, greetings:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-groups--groupId--greetings-defaults
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/groups/{groupId}/greetings/defaults',
            path_params={'groupId': group_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_group_greetings_defaults(
        self,
        *,
        group_id: str,
        body: _schemas.DefaultGreetingList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DefaultGreetingList:
        """Updates the DefaultGreetingList of the specified Group

        PUT /api/v2/groups/{groupId}/greetings/defaults
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-groups--groupId--greetings-defaults
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/groups/{groupId}/greetings/defaults',
            path_params={'groupId': group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_user_greetings(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEntityListing:
        """Get a list of the User's Greetings

        GET /api/v2/users/{userId}/greetings
        OAuth Scopes: greetings, greetings:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--greetings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/greetings',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_user_greetings(
        self,
        *,
        user_id: str,
        body: _schemas.Greeting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Greeting:
        """Creates a Greeting for a User

        POST /api/v2/users/{userId}/greetings
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users--userId--greetings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/{userId}/greetings',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_user_greetings_defaults(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DefaultGreetingList:
        """Grabs the list of Default Greetings given a User's ID

        GET /api/v2/users/{userId}/greetings/defaults
        OAuth Scopes: greetings, greetings:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--greetings-defaults
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/greetings/defaults',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_user_greetings_defaults(
        self,
        *,
        user_id: str,
        body: _schemas.DefaultGreetingList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DefaultGreetingList:
        """Updates the DefaultGreetingList of the specified User

        PUT /api/v2/users/{userId}/greetings/defaults
        OAuth Scopes: greetings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--userId--greetings-defaults
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{userId}/greetings/defaults',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['GreetingsApi', 'AsyncGreetingsApi']
