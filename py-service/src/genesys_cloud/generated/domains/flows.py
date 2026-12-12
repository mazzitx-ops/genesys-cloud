"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Flows (flows) — 7 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class FlowsApi:
    """Synchronous Flows API (7 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_analytics_flows_activity_query(
        self,
        *,
        body: _schemas.FlowActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowActivityResponse:
        """Query for flow activity observations

        POST /api/v2/analytics/flows/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-activity-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/flows/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_flows_aggregates_jobs(
        self,
        *,
        body: _schemas.FlowAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for flow aggregates asynchronously

        POST /api/v2/analytics/flows/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/flows/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_flows_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for Flow aggregates

        GET /api/v2/analytics/flows/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-flows-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/flows/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_flows_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for flow aggregates

        DELETE /api/v2/analytics/flows/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:flowAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-flows-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/flows/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_flows_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/flows/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-flows-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/flows/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_flows_aggregates_query(
        self,
        *,
        body: _schemas.FlowAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowAggregateQueryResponse:
        """Query for flow aggregates

        POST /api/v2/analytics/flows/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/flows/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_flows_observations_query(
        self,
        *,
        body: _schemas.FlowObservationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowObservationQueryResponse:
        """Query for flow observations

        POST /api/v2/analytics/flows/observations/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowObservation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-observations-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/flows/observations/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncFlowsApi:
    """Asynchronous Flows API (7 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_analytics_flows_activity_query(
        self,
        *,
        body: _schemas.FlowActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowActivityResponse:
        """Query for flow activity observations

        POST /api/v2/analytics/flows/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-activity-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/flows/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_flows_aggregates_jobs(
        self,
        *,
        body: _schemas.FlowAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for flow aggregates asynchronously

        POST /api/v2/analytics/flows/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/flows/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_flows_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for Flow aggregates

        GET /api/v2/analytics/flows/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-flows-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/flows/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_flows_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for flow aggregates

        DELETE /api/v2/analytics/flows/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:flowAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-flows-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/flows/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_flows_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/flows/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-flows-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/flows/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_flows_aggregates_query(
        self,
        *,
        body: _schemas.FlowAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowAggregateQueryResponse:
        """Query for flow aggregates

        POST /api/v2/analytics/flows/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/flows/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_flows_observations_query(
        self,
        *,
        body: _schemas.FlowObservationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowObservationQueryResponse:
        """Query for flow observations

        POST /api/v2/analytics/flows/observations/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowObservation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flows-observations-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/flows/observations/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['FlowsApi', 'AsyncFlowsApi']
