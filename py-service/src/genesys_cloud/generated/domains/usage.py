"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Usage (usage) — 11 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class UsageApi:
    """Synchronous Usage API (11 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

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

    def post_usage_aggregates_query_jobs(
        self,
        *,
        body: _schemas.OrganizationPublicApiUsageQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationUsageQueryResponse:
        """Query your organization's public api usage.

        POST /api/v2/usage/aggregates/query/jobs
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): usage:organization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-aggregates-query-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/usage/aggregates/query/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_usage_aggregates_query_job(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPublicApiUsageResultsResponse:
        """Get the status and results of the usage query

        GET /api/v2/usage/aggregates/query/jobs/{jobId}
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): usage:organization:view
        Query params: pageSize, after
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-aggregates-query-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/usage/aggregates/query/jobs/{jobId}',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_usage_client_client_id_aggregates_query_jobs(
        self,
        *,
        client_id: str,
        body: _schemas.ClientPublicApiUsageQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClientUsageQueryResponse:
        """Query your client's public api usage.

        POST /api/v2/usage/client/{clientId}/aggregates/query/jobs
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): usage:client:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-client--clientId--aggregates-query-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/usage/client/{clientId}/aggregates/query/jobs',
            path_params={'clientId': client_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_usage_client_client_id_aggregates_query_job(
        self,
        *,
        client_id: str,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClientPublicApiUsageResultsResponse:
        """Get the status and results of the usage query

        GET /api/v2/usage/client/{clientId}/aggregates/query/jobs/{jobId}
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): usage:client:view
        Query params: pageSize, after
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-client--clientId--aggregates-query-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/usage/client/{clientId}/aggregates/query/jobs/{jobId}',
            path_params={'clientId': client_id, 'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_usage_query(
        self,
        *,
        body: _schemas.ApiUsageOrganizationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsageExecutionResult:
        """Query organization API Usage -

        POST /api/v2/usage/query
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:organization:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/usage/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_usage_query_execution_id_results(
        self,
        *,
        execution_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ApiUsageQueryResult:
        """Get the results of a usage query

        GET /api/v2/usage/query/{executionId}/results
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:organization:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-query--executionId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/usage/query/{executionId}/results',
            path_params={'executionId': execution_id},
            headers=headers,
            timeout=timeout,
        )

    def post_usage_simplesearch(
        self,
        *,
        body: _schemas.ApiUsageSimpleSearch | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsageExecutionResult:
        """Search organization API Usage

        POST /api/v2/usage/simplesearch
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:simpleSearch:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-simplesearch
        """
        return self._http.request(
            method='POST',
            path='/api/v2/usage/simplesearch',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_usage_simplesearch_execution_id_results(
        self,
        *,
        execution_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ApiUsageQueryResult:
        """Get the results of a usage search. Number of records to be returned is limited to 20,000 results.

        GET /api/v2/usage/simplesearch/{executionId}/results
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:simpleSearch:view
        Query params: after, pageSize
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-simplesearch--executionId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/usage/simplesearch/{executionId}/results',
            path_params={'executionId': execution_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncUsageApi:
    """Asynchronous Usage API (11 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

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

    async def post_usage_aggregates_query_jobs(
        self,
        *,
        body: _schemas.OrganizationPublicApiUsageQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationUsageQueryResponse:
        """Query your organization's public api usage.

        POST /api/v2/usage/aggregates/query/jobs
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): usage:organization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-aggregates-query-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/usage/aggregates/query/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_usage_aggregates_query_job(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationPublicApiUsageResultsResponse:
        """Get the status and results of the usage query

        GET /api/v2/usage/aggregates/query/jobs/{jobId}
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): usage:organization:view
        Query params: pageSize, after
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-aggregates-query-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/usage/aggregates/query/jobs/{jobId}',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_usage_client_client_id_aggregates_query_jobs(
        self,
        *,
        client_id: str,
        body: _schemas.ClientPublicApiUsageQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClientUsageQueryResponse:
        """Query your client's public api usage.

        POST /api/v2/usage/client/{clientId}/aggregates/query/jobs
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): usage:client:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-client--clientId--aggregates-query-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/usage/client/{clientId}/aggregates/query/jobs',
            path_params={'clientId': client_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_usage_client_client_id_aggregates_query_job(
        self,
        *,
        client_id: str,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClientPublicApiUsageResultsResponse:
        """Get the status and results of the usage query

        GET /api/v2/usage/client/{clientId}/aggregates/query/jobs/{jobId}
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): usage:client:view
        Query params: pageSize, after
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-client--clientId--aggregates-query-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/usage/client/{clientId}/aggregates/query/jobs/{jobId}',
            path_params={'clientId': client_id, 'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_usage_query(
        self,
        *,
        body: _schemas.ApiUsageOrganizationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsageExecutionResult:
        """Query organization API Usage -

        POST /api/v2/usage/query
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:organization:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/usage/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_usage_query_execution_id_results(
        self,
        *,
        execution_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ApiUsageQueryResult:
        """Get the results of a usage query

        GET /api/v2/usage/query/{executionId}/results
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:organization:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-query--executionId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/usage/query/{executionId}/results',
            path_params={'executionId': execution_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_usage_simplesearch(
        self,
        *,
        body: _schemas.ApiUsageSimpleSearch | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsageExecutionResult:
        """Search organization API Usage

        POST /api/v2/usage/simplesearch
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:simpleSearch:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-usage-simplesearch
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/usage/simplesearch',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_usage_simplesearch_execution_id_results(
        self,
        *,
        execution_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ApiUsageQueryResult:
        """Get the results of a usage search. Number of records to be returned is limited to 20,000 results.

        GET /api/v2/usage/simplesearch/{executionId}/results
        OAuth Scopes: oauth, oauth:readonly
        Permissions (ANY): oauth:client:view, usage:simpleSearch:view
        Query params: after, pageSize
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-usage-simplesearch--executionId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/usage/simplesearch/{executionId}/results',
            path_params={'executionId': execution_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['UsageApi', 'AsyncUsageApi']
