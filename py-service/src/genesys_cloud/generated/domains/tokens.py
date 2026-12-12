"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Tokens (tokens) — 6 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class TokensApi:
    """Synchronous Tokens API (6 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_tokens_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TokenInfo:
        """Fetch information about the current token

        GET /api/v2/tokens/me
        OAuth Scopes: user-basic-info
        Query params: preserveIdleTTL
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-tokens-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/tokens/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def delete_tokens_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete auth token used to make the request.

        DELETE /api/v2/tokens/me
        OAuth Scopes: user-basic-info
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-tokens-me
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/tokens/me',
            headers=headers,
            timeout=timeout,
        )

    def head_tokens_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Verify user token

        HEAD /api/v2/tokens/me
        OAuth Scopes: user-basic-info
        Docs: https://developer.genesys.cloud/devapps/api-explorer#head-api-v2-tokens-me
        """
        return self._http.request(
            method='HEAD',
            path='/api/v2/tokens/me',
            headers=headers,
            timeout=timeout,
        )

    def get_tokens_timeout(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdleTokenTimeout:
        """Get the current Idle Token Timeout Value

        GET /api/v2/tokens/timeout
        OAuth Scopes: authorization, authorization:readonly, organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-tokens-timeout
        """
        return self._http.request(
            method='GET',
            path='/api/v2/tokens/timeout',
            headers=headers,
            timeout=timeout,
        )

    def put_tokens_timeout(
        self,
        *,
        body: _schemas.IdleTokenTimeout | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdleTokenTimeout:
        """Update or Enable/Disable the Idle Token Timeout

        PUT /api/v2/tokens/timeout
        OAuth Scopes: authorization
        Permissions (ANY): directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-tokens-timeout
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/tokens/timeout',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_token(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete all auth tokens for the specified user.

        DELETE /api/v2/tokens/{userId}
        OAuth Scopes: user-basic-info
        Permissions (ANY): oauth:token:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-tokens--userId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/tokens/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncTokensApi:
    """Asynchronous Tokens API (6 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_tokens_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TokenInfo:
        """Fetch information about the current token

        GET /api/v2/tokens/me
        OAuth Scopes: user-basic-info
        Query params: preserveIdleTTL
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-tokens-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/tokens/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def delete_tokens_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete auth token used to make the request.

        DELETE /api/v2/tokens/me
        OAuth Scopes: user-basic-info
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-tokens-me
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/tokens/me',
            headers=headers,
            timeout=timeout,
        )

    async def head_tokens_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Verify user token

        HEAD /api/v2/tokens/me
        OAuth Scopes: user-basic-info
        Docs: https://developer.genesys.cloud/devapps/api-explorer#head-api-v2-tokens-me
        """
        return await self._http.request(
            method='HEAD',
            path='/api/v2/tokens/me',
            headers=headers,
            timeout=timeout,
        )

    async def get_tokens_timeout(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdleTokenTimeout:
        """Get the current Idle Token Timeout Value

        GET /api/v2/tokens/timeout
        OAuth Scopes: authorization, authorization:readonly, organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-tokens-timeout
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/tokens/timeout',
            headers=headers,
            timeout=timeout,
        )

    async def put_tokens_timeout(
        self,
        *,
        body: _schemas.IdleTokenTimeout | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdleTokenTimeout:
        """Update or Enable/Disable the Idle Token Timeout

        PUT /api/v2/tokens/timeout
        OAuth Scopes: authorization
        Permissions (ANY): directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-tokens-timeout
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/tokens/timeout',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_token(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete all auth tokens for the specified user.

        DELETE /api/v2/tokens/{userId}
        OAuth Scopes: user-basic-info
        Permissions (ANY): oauth:token:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-tokens--userId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/tokens/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['TokensApi', 'AsyncTokensApi']
