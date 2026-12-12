"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Suggest (suggest) — 4 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class SuggestApi:
    """Synchronous Suggest API (4 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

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

class AsyncSuggestApi:
    """Asynchronous Suggest API (4 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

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

__all__ = ['SuggestApi', 'AsyncSuggestApi']
