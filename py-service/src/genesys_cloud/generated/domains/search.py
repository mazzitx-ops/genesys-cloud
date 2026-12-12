"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Search (search) — 23 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class SearchApi:
    """Synchronous Search API (23 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_conversations_customattributes_search(
        self,
        *,
        body: _schemas.ConversationCustomAttributesSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSearchResponse:
        """Search resources.

        POST /api/v2/conversations/customattributes/search
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-customattributes-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/customattributes/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_participants_attributes_search(
        self,
        *,
        body: _schemas.ConversationParticipantSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonCursorSearchResponse:
        """Search conversations

        POST /api/v2/conversations/participants/attributes/search
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:participant:attributesview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-participants-attributes-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/participants/attributes/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_documentation_gkn_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GKNDocumentationSearchResponse:
        """Search gkn documentation using the q64 value returned from a previous search

        GET /api/v2/documentation/gkn/search
        Query params: q64
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-documentation-gkn-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/documentation/gkn/search',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_documentation_gkn_search(
        self,
        *,
        body: _schemas.GKNDocumentationSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GKNDocumentationSearchResponse:
        """Search gkn documentation

        POST /api/v2/documentation/gkn/search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-documentation-gkn-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/documentation/gkn/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_documentation_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentationSearchResponse:
        """Search documentation using the q64 value returned from a previous search

        GET /api/v2/documentation/search
        Query params: q64
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-documentation-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/documentation/search',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_documentation_search(
        self,
        *,
        body: _schemas.DocumentationSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentationSearchResponse:
        """Search documentation

        POST /api/v2/documentation/search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-documentation-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/documentation/search',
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

    def get_locations_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationsSearchResponse:
        """Search locations using the q64 value returned from a previous search

        GET /api/v2/locations/search
        OAuth Scopes: locations, locations:readonly, search:readonly
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/locations/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_locations_search(
        self,
        *,
        body: _schemas.LocationSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationsSearchResponse:
        """Search locations

        POST /api/v2/locations/search
        OAuth Scopes: locations, locations:readonly, search:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-locations-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/locations/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonNodeSearchResponse:
        """Search using the q64 value returned from a previous search.

        GET /api/v2/search
        OAuth Scopes: search:readonly
        Permissions (ANY): directory:user:view
        Query params: q64, expand, profile
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_search(
        self,
        *,
        body: _schemas.SearchRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonNodeSearchResponse:
        """Search resources.

        POST /api/v2/search
        OAuth Scopes: search:readonly
        Permissions (ANY): directory:user:view, routing:skill:view
        Query params: profile
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/search',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_search_suggest(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonNodeSearchResponse:
        """Suggest resources using the q64 value returned from a previous suggest query.

        GET /api/v2/search/suggest
        OAuth Scopes: search:readonly
        Permissions (ANY): directory:user:view
        Query params: q64, expand, profile
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-search-suggest
        """
        return self._http.request(
            method='GET',
            path='/api/v2/search/suggest',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_search_suggest(
        self,
        *,
        body: _schemas.SuggestSearchRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonNodeSearchResponse:
        """Suggest resources.

        POST /api/v2/search/suggest
        OAuth Scopes: search:readonly
        Permissions (ANY): directory:user:view
        Query params: profile
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-search-suggest
        """
        return self._http.request(
            method='POST',
            path='/api/v2/search/suggest',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_transcripts_search(
        self,
        *,
        body: _schemas.TranscriptSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSearchResponse:
        """Search resources.

        POST /api/v2/speechandtextanalytics/transcripts/search
        OAuth Scopes: analytics, analytics:readonly, speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ANY): analytics:conversationDetail:view, analytics:transcriptcontent:search, recording:recording:view, recording:recordingSegment:view, speechAndTextAnalytics:data:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-transcripts-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/transcripts/search',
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

    def get_telephony_providers_edges_sites_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SitesSearchResponse:
        """Search sites using the q64 value returned from a previous search

        GET /api/v2/telephony/providers/edges/sites/search
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all, telephony:sites:view
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_sites_search(
        self,
        *,
        body: _schemas.SiteSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SitesSearchResponse:
        """Search sites

        POST /api/v2/telephony/providers/edges/sites/search
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all, telephony:sites:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-sites-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/sites/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_users_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersSearchResponse:
        """Search users using the q64 value returned from a previous search

        GET /api/v2/users/search
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Query params: q64, expand, integrationPresenceSource
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_users_search(
        self,
        *,
        body: _schemas.UserSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersSearchResponse:
        """Search users

        POST /api/v2/users/search
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_users_search_teams_assign(
        self,
        *,
        body: _schemas.UserSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersSearchResponse:
        """Search users assigned to teams

        POST /api/v2/users/search/teams/assign
        OAuth Scopes: groups, groups:readonly
        Permissions (ANY): groups:team:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-search-teams-assign
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/search/teams/assign',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailsSearchResponse:
        """Search voicemails using the q64 value returned from a previous search

        GET /api/v2/voicemail/search
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_voicemail_search(
        self,
        *,
        body: _schemas.VoicemailSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailsSearchResponse:
        """Search voicemails

        POST /api/v2/voicemail/search
        OAuth Scopes: voicemail, voicemail:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-voicemail-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/voicemail/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncSearchApi:
    """Asynchronous Search API (23 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_conversations_customattributes_search(
        self,
        *,
        body: _schemas.ConversationCustomAttributesSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSearchResponse:
        """Search resources.

        POST /api/v2/conversations/customattributes/search
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-customattributes-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/customattributes/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_participants_attributes_search(
        self,
        *,
        body: _schemas.ConversationParticipantSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonCursorSearchResponse:
        """Search conversations

        POST /api/v2/conversations/participants/attributes/search
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:participant:attributesview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-participants-attributes-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/participants/attributes/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_documentation_gkn_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GKNDocumentationSearchResponse:
        """Search gkn documentation using the q64 value returned from a previous search

        GET /api/v2/documentation/gkn/search
        Query params: q64
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-documentation-gkn-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/documentation/gkn/search',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_documentation_gkn_search(
        self,
        *,
        body: _schemas.GKNDocumentationSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GKNDocumentationSearchResponse:
        """Search gkn documentation

        POST /api/v2/documentation/gkn/search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-documentation-gkn-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/documentation/gkn/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_documentation_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentationSearchResponse:
        """Search documentation using the q64 value returned from a previous search

        GET /api/v2/documentation/search
        Query params: q64
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-documentation-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/documentation/search',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_documentation_search(
        self,
        *,
        body: _schemas.DocumentationSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentationSearchResponse:
        """Search documentation

        POST /api/v2/documentation/search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-documentation-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/documentation/search',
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

    async def get_locations_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationsSearchResponse:
        """Search locations using the q64 value returned from a previous search

        GET /api/v2/locations/search
        OAuth Scopes: locations, locations:readonly, search:readonly
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/locations/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_locations_search(
        self,
        *,
        body: _schemas.LocationSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationsSearchResponse:
        """Search locations

        POST /api/v2/locations/search
        OAuth Scopes: locations, locations:readonly, search:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-locations-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/locations/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonNodeSearchResponse:
        """Search using the q64 value returned from a previous search.

        GET /api/v2/search
        OAuth Scopes: search:readonly
        Permissions (ANY): directory:user:view
        Query params: q64, expand, profile
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_search(
        self,
        *,
        body: _schemas.SearchRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonNodeSearchResponse:
        """Search resources.

        POST /api/v2/search
        OAuth Scopes: search:readonly
        Permissions (ANY): directory:user:view, routing:skill:view
        Query params: profile
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/search',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_search_suggest(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonNodeSearchResponse:
        """Suggest resources using the q64 value returned from a previous suggest query.

        GET /api/v2/search/suggest
        OAuth Scopes: search:readonly
        Permissions (ANY): directory:user:view
        Query params: q64, expand, profile
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-search-suggest
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/search/suggest',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_search_suggest(
        self,
        *,
        body: _schemas.SuggestSearchRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonNodeSearchResponse:
        """Suggest resources.

        POST /api/v2/search/suggest
        OAuth Scopes: search:readonly
        Permissions (ANY): directory:user:view
        Query params: profile
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-search-suggest
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/search/suggest',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_transcripts_search(
        self,
        *,
        body: _schemas.TranscriptSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSearchResponse:
        """Search resources.

        POST /api/v2/speechandtextanalytics/transcripts/search
        OAuth Scopes: analytics, analytics:readonly, speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ANY): analytics:conversationDetail:view, analytics:transcriptcontent:search, recording:recording:view, recording:recordingSegment:view, speechAndTextAnalytics:data:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-transcripts-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/transcripts/search',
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

    async def get_telephony_providers_edges_sites_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SitesSearchResponse:
        """Search sites using the q64 value returned from a previous search

        GET /api/v2/telephony/providers/edges/sites/search
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all, telephony:sites:view
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_sites_search(
        self,
        *,
        body: _schemas.SiteSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SitesSearchResponse:
        """Search sites

        POST /api/v2/telephony/providers/edges/sites/search
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all, telephony:sites:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-sites-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/sites/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersSearchResponse:
        """Search users using the q64 value returned from a previous search

        GET /api/v2/users/search
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Query params: q64, expand, integrationPresenceSource
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_users_search(
        self,
        *,
        body: _schemas.UserSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersSearchResponse:
        """Search users

        POST /api/v2/users/search
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_users_search_teams_assign(
        self,
        *,
        body: _schemas.UserSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersSearchResponse:
        """Search users assigned to teams

        POST /api/v2/users/search/teams/assign
        OAuth Scopes: groups, groups:readonly
        Permissions (ANY): groups:team:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-search-teams-assign
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/search/teams/assign',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailsSearchResponse:
        """Search voicemails using the q64 value returned from a previous search

        GET /api/v2/voicemail/search
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_voicemail_search(
        self,
        *,
        body: _schemas.VoicemailSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailsSearchResponse:
        """Search voicemails

        POST /api/v2/voicemail/search
        OAuth Scopes: voicemail, voicemail:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-voicemail-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/voicemail/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['SearchApi', 'AsyncSearchApi']
