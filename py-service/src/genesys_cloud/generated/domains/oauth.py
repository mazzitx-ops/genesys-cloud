"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: OAuth (oauth) — 13 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class OauthApi:
    """Synchronous OAuth API (13 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_oauth_authorizations(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthAuthorizationListing:
        """List clients that have been authorized, requested, or revoked by the resource owner

        GET /api/v2/oauth/authorizations
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:authorize
        Header params: Accept-Language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-authorizations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/oauth/authorizations',
            headers=headers,
            timeout=timeout,
        )

    def get_oauth_authorization(
        self,
        *,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthAuthorization:
        """Get a client that is authorized by the resource owner

        GET /api/v2/oauth/authorizations/{clientId}
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:authorize
        Header params: Accept-Language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-authorizations--clientId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/oauth/authorizations/{clientId}',
            path_params={'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    def get_oauth_clients(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthClientEntityListing:
        """The list of OAuth clients

        GET /api/v2/oauth/clients
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-clients
        """
        return self._http.request(
            method='GET',
            path='/api/v2/oauth/clients',
            headers=headers,
            timeout=timeout,
        )

    def post_oauth_clients(
        self,
        *,
        body: _schemas.OAuthClientRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthClient:
        """Create OAuth client

        POST /api/v2/oauth/clients
        OAuth Scopes: oauth
        Permissions (ANY): oauth:client:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-oauth-clients
        """
        return self._http.request(
            method='POST',
            path='/api/v2/oauth/clients',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_oauth_client(
        self,
        *,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthClient:
        """Get OAuth Client

        GET /api/v2/oauth/clients/{clientId}
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-clients--clientId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/oauth/clients/{clientId}',
            path_params={'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    def put_oauth_client(
        self,
        *,
        client_id: str,
        body: _schemas.OAuthClientRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthClient:
        """Update OAuth Client

        PUT /api/v2/oauth/clients/{clientId}
        OAuth Scopes: oauth
        Permissions (ANY): oauth:client:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-oauth-clients--clientId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/oauth/clients/{clientId}',
            path_params={'clientId': client_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_oauth_client(
        self,
        *,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete OAuth Client

        DELETE /api/v2/oauth/clients/{clientId}
        OAuth Scopes: oauth
        Permissions (ANY): oauth:client:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-oauth-clients--clientId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/oauth/clients/{clientId}',
            path_params={'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    def post_oauth_client_secret(
        self,
        *,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthClient:
        """Regenerate Client Secret

        POST /api/v2/oauth/clients/{clientId}/secret
        OAuth Scopes: oauth
        Permissions (ANY): oauth:client:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-oauth-clients--clientId--secret
        """
        return self._http.request(
            method='POST',
            path='/api/v2/oauth/clients/{clientId}/secret',
            path_params={'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    def post_oauth_client_usage_query(
        self,
        *,
        client_id: str,
        body: _schemas.ApiUsageClientQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsageExecutionResult:
        """Query for OAuth client API usage

        POST /api/v2/oauth/clients/{clientId}/usage/query
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:client:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-oauth-clients--clientId--usage-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/oauth/clients/{clientId}/usage/query',
            path_params={'clientId': client_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_oauth_client_usage_query_result(
        self,
        *,
        execution_id: str,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ApiUsageQueryResult:
        """Get the results of a usage query

        GET /api/v2/oauth/clients/{clientId}/usage/query/results/{executionId}
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:client:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-clients--clientId--usage-query-results--executionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/oauth/clients/{clientId}/usage/query/results/{executionId}',
            path_params={'executionId': execution_id, 'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    def get_oauth_client_usage_summary(
        self,
        *,
        client_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsageExecutionResult:
        """Get a summary of OAuth client API usage

        GET /api/v2/oauth/clients/{clientId}/usage/summary
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:client:view
        Query params: days
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-clients--clientId--usage-summary
        """
        return self._http.request(
            method='GET',
            path='/api/v2/oauth/clients/{clientId}/usage/summary',
            path_params={'clientId': client_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_oauth_scopes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthScopeListing:
        """The list of OAuth scopes

        GET /api/v2/oauth/scopes
        OAuth Scopes: oauth, oauth:readonly
        Header params: Accept-Language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-scopes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/oauth/scopes',
            headers=headers,
            timeout=timeout,
        )

    def get_oauth_scope(
        self,
        *,
        scope_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthScope:
        """An OAuth scope

        GET /api/v2/oauth/scopes/{scopeId}
        OAuth Scopes: oauth, oauth:readonly
        Header params: Accept-Language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-scopes--scopeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/oauth/scopes/{scopeId}',
            path_params={'scopeId': scope_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncOauthApi:
    """Asynchronous OAuth API (13 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_oauth_authorizations(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthAuthorizationListing:
        """List clients that have been authorized, requested, or revoked by the resource owner

        GET /api/v2/oauth/authorizations
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:authorize
        Header params: Accept-Language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-authorizations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/oauth/authorizations',
            headers=headers,
            timeout=timeout,
        )

    async def get_oauth_authorization(
        self,
        *,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthAuthorization:
        """Get a client that is authorized by the resource owner

        GET /api/v2/oauth/authorizations/{clientId}
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:authorize
        Header params: Accept-Language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-authorizations--clientId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/oauth/authorizations/{clientId}',
            path_params={'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_oauth_clients(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthClientEntityListing:
        """The list of OAuth clients

        GET /api/v2/oauth/clients
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-clients
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/oauth/clients',
            headers=headers,
            timeout=timeout,
        )

    async def post_oauth_clients(
        self,
        *,
        body: _schemas.OAuthClientRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthClient:
        """Create OAuth client

        POST /api/v2/oauth/clients
        OAuth Scopes: oauth
        Permissions (ANY): oauth:client:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-oauth-clients
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/oauth/clients',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_oauth_client(
        self,
        *,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthClient:
        """Get OAuth Client

        GET /api/v2/oauth/clients/{clientId}
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-clients--clientId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/oauth/clients/{clientId}',
            path_params={'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_oauth_client(
        self,
        *,
        client_id: str,
        body: _schemas.OAuthClientRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthClient:
        """Update OAuth Client

        PUT /api/v2/oauth/clients/{clientId}
        OAuth Scopes: oauth
        Permissions (ANY): oauth:client:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-oauth-clients--clientId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/oauth/clients/{clientId}',
            path_params={'clientId': client_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_oauth_client(
        self,
        *,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete OAuth Client

        DELETE /api/v2/oauth/clients/{clientId}
        OAuth Scopes: oauth
        Permissions (ANY): oauth:client:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-oauth-clients--clientId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/oauth/clients/{clientId}',
            path_params={'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_oauth_client_secret(
        self,
        *,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthClient:
        """Regenerate Client Secret

        POST /api/v2/oauth/clients/{clientId}/secret
        OAuth Scopes: oauth
        Permissions (ANY): oauth:client:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-oauth-clients--clientId--secret
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/oauth/clients/{clientId}/secret',
            path_params={'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_oauth_client_usage_query(
        self,
        *,
        client_id: str,
        body: _schemas.ApiUsageClientQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsageExecutionResult:
        """Query for OAuth client API usage

        POST /api/v2/oauth/clients/{clientId}/usage/query
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:client:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-oauth-clients--clientId--usage-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/oauth/clients/{clientId}/usage/query',
            path_params={'clientId': client_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_oauth_client_usage_query_result(
        self,
        *,
        execution_id: str,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ApiUsageQueryResult:
        """Get the results of a usage query

        GET /api/v2/oauth/clients/{clientId}/usage/query/results/{executionId}
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:client:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-clients--clientId--usage-query-results--executionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/oauth/clients/{clientId}/usage/query/results/{executionId}',
            path_params={'executionId': execution_id, 'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_oauth_client_usage_summary(
        self,
        *,
        client_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsageExecutionResult:
        """Get a summary of OAuth client API usage

        GET /api/v2/oauth/clients/{clientId}/usage/summary
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:client:view
        Query params: days
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-clients--clientId--usage-summary
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/oauth/clients/{clientId}/usage/summary',
            path_params={'clientId': client_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_oauth_scopes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthScopeListing:
        """The list of OAuth scopes

        GET /api/v2/oauth/scopes
        OAuth Scopes: oauth, oauth:readonly
        Header params: Accept-Language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-scopes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/oauth/scopes',
            headers=headers,
            timeout=timeout,
        )

    async def get_oauth_scope(
        self,
        *,
        scope_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthScope:
        """An OAuth scope

        GET /api/v2/oauth/scopes/{scopeId}
        OAuth Scopes: oauth, oauth:readonly
        Header params: Accept-Language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-oauth-scopes--scopeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/oauth/scopes/{scopeId}',
            path_params={'scopeId': scope_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['OauthApi', 'AsyncOauthApi']
