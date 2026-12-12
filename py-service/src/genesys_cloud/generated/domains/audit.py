"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Audit (audit) — 7 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class AuditApi:
    """Synchronous Audit API (7 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_audits_query(
        self,
        *,
        body: _schemas.AuditQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryExecutionStatusResponse:
        """Create audit query execution

        POST /api/v2/audits/query
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-audits-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/audits/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_audits_query_realtime(
        self,
        *,
        body: _schemas.AuditRealtimeQueryRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditRealtimeQueryResultsResponse:
        """This endpoint will only retrieve 14 days worth of audits for certain services. Please use /query to get a full list and older audits.

        POST /api/v2/audits/query/realtime
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-audits-query-realtime
        """
        return self._http.request(
            method='POST',
            path='/api/v2/audits/query/realtime',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_audits_query_realtime_related(
        self,
        *,
        body: _schemas.AuditRealtimeRelatedRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditRealtimeRelatedResultsResponse:
        """Often a single action results in multiple audits. The endpoint retrieves all audits created by the same action as the given audit id.

        POST /api/v2/audits/query/realtime/related
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-audits-query-realtime-related
        """
        return self._http.request(
            method='POST',
            path='/api/v2/audits/query/realtime/related',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_audits_query_realtime_servicemapping(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryServiceMapping:
        """Get service mapping information used in realtime audits.

        GET /api/v2/audits/query/realtime/servicemapping
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-audits-query-realtime-servicemapping
        """
        return self._http.request(
            method='GET',
            path='/api/v2/audits/query/realtime/servicemapping',
            headers=headers,
            timeout=timeout,
        )

    def get_audits_query_servicemapping(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryServiceMapping:
        """Get service mapping information used in audits.

        GET /api/v2/audits/query/servicemapping
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-audits-query-servicemapping
        """
        return self._http.request(
            method='GET',
            path='/api/v2/audits/query/servicemapping',
            headers=headers,
            timeout=timeout,
        )

    def get_audits_query_transaction_id(
        self,
        *,
        transaction_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryExecutionStatusResponse:
        """Get status of audit query execution

        GET /api/v2/audits/query/{transactionId}
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-audits-query--transactionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/audits/query/{transactionId}',
            path_params={'transactionId': transaction_id},
            headers=headers,
            timeout=timeout,
        )

    def get_audits_query_transaction_id_results(
        self,
        *,
        transaction_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryExecutionResultsResponse:
        """Get results of audit query

        GET /api/v2/audits/query/{transactionId}/results
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Query params: cursor, pageSize, expand, allowRedirect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-audits-query--transactionId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/audits/query/{transactionId}/results',
            path_params={'transactionId': transaction_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

class AsyncAuditApi:
    """Asynchronous Audit API (7 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_audits_query(
        self,
        *,
        body: _schemas.AuditQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryExecutionStatusResponse:
        """Create audit query execution

        POST /api/v2/audits/query
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-audits-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/audits/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_audits_query_realtime(
        self,
        *,
        body: _schemas.AuditRealtimeQueryRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditRealtimeQueryResultsResponse:
        """This endpoint will only retrieve 14 days worth of audits for certain services. Please use /query to get a full list and older audits.

        POST /api/v2/audits/query/realtime
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-audits-query-realtime
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/audits/query/realtime',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_audits_query_realtime_related(
        self,
        *,
        body: _schemas.AuditRealtimeRelatedRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditRealtimeRelatedResultsResponse:
        """Often a single action results in multiple audits. The endpoint retrieves all audits created by the same action as the given audit id.

        POST /api/v2/audits/query/realtime/related
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-audits-query-realtime-related
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/audits/query/realtime/related',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_audits_query_realtime_servicemapping(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryServiceMapping:
        """Get service mapping information used in realtime audits.

        GET /api/v2/audits/query/realtime/servicemapping
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-audits-query-realtime-servicemapping
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/audits/query/realtime/servicemapping',
            headers=headers,
            timeout=timeout,
        )

    async def get_audits_query_servicemapping(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryServiceMapping:
        """Get service mapping information used in audits.

        GET /api/v2/audits/query/servicemapping
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-audits-query-servicemapping
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/audits/query/servicemapping',
            headers=headers,
            timeout=timeout,
        )

    async def get_audits_query_transaction_id(
        self,
        *,
        transaction_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryExecutionStatusResponse:
        """Get status of audit query execution

        GET /api/v2/audits/query/{transactionId}
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-audits-query--transactionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/audits/query/{transactionId}',
            path_params={'transactionId': transaction_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_audits_query_transaction_id_results(
        self,
        *,
        transaction_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryExecutionResultsResponse:
        """Get results of audit query

        GET /api/v2/audits/query/{transactionId}/results
        OAuth Scopes: audits:readonly
        Permissions (ALL): audits:audit:view
        Query params: cursor, pageSize, expand, allowRedirect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-audits-query--transactionId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/audits/query/{transactionId}/results',
            path_params={'transactionId': transaction_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['AuditApi', 'AsyncAuditApi']
