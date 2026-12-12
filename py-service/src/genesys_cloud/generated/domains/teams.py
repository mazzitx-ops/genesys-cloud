"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Teams (teams) — 10 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class TeamsApi:
    """Synchronous Teams API (10 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_analytics_teams_activity_query(
        self,
        *,
        body: _schemas.TeamActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TeamActivityResponse:
        """Query for team activity observations

        POST /api/v2/analytics/teams/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:teamObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-teams-activity-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/teams/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_teams(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TeamEntityListing:
        """Get Team listing

        GET /api/v2/teams
        OAuth Scopes: groups, groups:readonly
        Permissions (ANY): groups:team:view
        Query params: pageSize, name, after, before, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-teams
        """
        return self._http.request(
            method='GET',
            path='/api/v2/teams',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_teams(
        self,
        *,
        body: _schemas.Team | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Team:
        """Create a team

        POST /api/v2/teams
        OAuth Scopes: groups
        Permissions (ANY): groups:team:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-teams
        """
        return self._http.request(
            method='POST',
            path='/api/v2/teams',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_teams_search(
        self,
        *,
        body: _schemas.TeamSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TeamsSearchResponse:
        """Search resources.

        POST /api/v2/teams/search
        OAuth Scopes: groups, groups:readonly
        Permissions (ANY): groups:team:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-teams-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/teams/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_team(
        self,
        *,
        team_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Team:
        """Get team

        GET /api/v2/teams/{teamId}
        OAuth Scopes: groups, groups:readonly
        Permissions (ANY): groups:team:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-teams--teamId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/teams/{teamId}',
            path_params={'teamId': team_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_team(
        self,
        *,
        team_id: str,
        body: _schemas.Team | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Team:
        """Update team

        PATCH /api/v2/teams/{teamId}
        OAuth Scopes: groups
        Permissions (ANY): groups:team:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-teams--teamId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/teams/{teamId}',
            path_params={'teamId': team_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_team(
        self,
        *,
        team_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete team

        DELETE /api/v2/teams/{teamId}
        OAuth Scopes: groups
        Permissions (ANY): groups:team:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-teams--teamId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/teams/{teamId}',
            path_params={'teamId': team_id},
            headers=headers,
            timeout=timeout,
        )

    def get_team_members(
        self,
        *,
        team_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TeamMemberEntityListing:
        """Get team membership

        GET /api/v2/teams/{teamId}/members
        OAuth Scopes: groups, groups:readonly
        Permissions (ANY): groups:team:view
        Query params: pageSize, before, after, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-teams--teamId--members
        """
        return self._http.request(
            method='GET',
            path='/api/v2/teams/{teamId}/members',
            path_params={'teamId': team_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_team_members(
        self,
        *,
        team_id: str,
        body: _schemas.TeamMembers | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TeamMemberAddListingResponse:
        """Add team members

        POST /api/v2/teams/{teamId}/members
        OAuth Scopes: groups
        Permissions (ANY): groups:team:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-teams--teamId--members
        """
        return self._http.request(
            method='POST',
            path='/api/v2/teams/{teamId}/members',
            path_params={'teamId': team_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_team_members(
        self,
        *,
        team_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete team members

        DELETE /api/v2/teams/{teamId}/members
        OAuth Scopes: groups
        Permissions (ANY): groups:team:assign
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-teams--teamId--members
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/teams/{teamId}/members',
            path_params={'teamId': team_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncTeamsApi:
    """Asynchronous Teams API (10 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_analytics_teams_activity_query(
        self,
        *,
        body: _schemas.TeamActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TeamActivityResponse:
        """Query for team activity observations

        POST /api/v2/analytics/teams/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:teamObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-teams-activity-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/teams/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_teams(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TeamEntityListing:
        """Get Team listing

        GET /api/v2/teams
        OAuth Scopes: groups, groups:readonly
        Permissions (ANY): groups:team:view
        Query params: pageSize, name, after, before, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-teams
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/teams',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_teams(
        self,
        *,
        body: _schemas.Team | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Team:
        """Create a team

        POST /api/v2/teams
        OAuth Scopes: groups
        Permissions (ANY): groups:team:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-teams
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/teams',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_teams_search(
        self,
        *,
        body: _schemas.TeamSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TeamsSearchResponse:
        """Search resources.

        POST /api/v2/teams/search
        OAuth Scopes: groups, groups:readonly
        Permissions (ANY): groups:team:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-teams-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/teams/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_team(
        self,
        *,
        team_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Team:
        """Get team

        GET /api/v2/teams/{teamId}
        OAuth Scopes: groups, groups:readonly
        Permissions (ANY): groups:team:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-teams--teamId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/teams/{teamId}',
            path_params={'teamId': team_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_team(
        self,
        *,
        team_id: str,
        body: _schemas.Team | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Team:
        """Update team

        PATCH /api/v2/teams/{teamId}
        OAuth Scopes: groups
        Permissions (ANY): groups:team:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-teams--teamId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/teams/{teamId}',
            path_params={'teamId': team_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_team(
        self,
        *,
        team_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete team

        DELETE /api/v2/teams/{teamId}
        OAuth Scopes: groups
        Permissions (ANY): groups:team:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-teams--teamId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/teams/{teamId}',
            path_params={'teamId': team_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_team_members(
        self,
        *,
        team_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TeamMemberEntityListing:
        """Get team membership

        GET /api/v2/teams/{teamId}/members
        OAuth Scopes: groups, groups:readonly
        Permissions (ANY): groups:team:view
        Query params: pageSize, before, after, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-teams--teamId--members
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/teams/{teamId}/members',
            path_params={'teamId': team_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_team_members(
        self,
        *,
        team_id: str,
        body: _schemas.TeamMembers | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TeamMemberAddListingResponse:
        """Add team members

        POST /api/v2/teams/{teamId}/members
        OAuth Scopes: groups
        Permissions (ANY): groups:team:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-teams--teamId--members
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/teams/{teamId}/members',
            path_params={'teamId': team_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_team_members(
        self,
        *,
        team_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete team members

        DELETE /api/v2/teams/{teamId}/members
        OAuth Scopes: groups
        Permissions (ANY): groups:team:assign
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-teams--teamId--members
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/teams/{teamId}/members',
            path_params={'teamId': team_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['TeamsApi', 'AsyncTeamsApi']
