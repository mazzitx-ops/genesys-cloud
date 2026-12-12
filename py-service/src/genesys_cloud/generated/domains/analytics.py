"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Analytics (analytics) — 143 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class AnalyticsApi:
    """Synchronous Analytics API (143 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_analytics_actions_aggregates_jobs(
        self,
        *,
        body: _schemas.ActionAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for action aggregates asynchronously

        POST /api/v2/analytics/actions/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-actions-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/actions/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_actions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for action aggregates

        GET /api/v2/analytics/actions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-actions-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/actions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_actions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for action aggregates

        DELETE /api/v2/analytics/actions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-actions-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/actions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_actions_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/actions/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-actions-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/actions/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_actions_aggregates_query(
        self,
        *,
        body: _schemas.ActionAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionAggregateQueryResponse:
        """Query for action aggregates

        POST /api/v2/analytics/actions/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-actions-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/actions/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_agentcopilots_aggregates_jobs(
        self,
        *,
        body: _schemas.AgentCopilotAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for agent copilot aggregates asynchronously

        POST /api/v2/analytics/agentcopilots/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentCopilotAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agentcopilots-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/agentcopilots/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_agentcopilots_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for agent copilot aggregates

        GET /api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentCopilotAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agentcopilots-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_agentcopilots_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for agent copilot aggregates

        DELETE /api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:agentCopilotAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-agentcopilots-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_agentcopilots_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentCopilotAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentCopilotAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agentcopilots-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_agentcopilots_aggregates_query(
        self,
        *,
        body: _schemas.AgentCopilotAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentCopilotAggregateQueryResponse:
        """Query for agent copilot aggregates

        POST /api/v2/analytics/agentcopilots/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentCopilotAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agentcopilots-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/agentcopilots/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_agenticvirtualagents_aggregates_jobs(
        self,
        *,
        body: _schemas.AgenticVirtualAgentAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for agentic virtual agent aggregates asynchronously

        POST /api/v2/analytics/agenticvirtualagents/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agenticvirtualagents-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/agenticvirtualagents/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_agenticvirtualagents_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for agentic virtual agent aggregates

        GET /api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agenticvirtualagents-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_agenticvirtualagents_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for agentic virtual agent aggregates

        DELETE /api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-agenticvirtualagents-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_agenticvirtualagents_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentAsyncAggregateQueryResponse:
        """Fetch a page of results for an async agentic virtual agent aggregates query

        GET /api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agenticvirtualagents-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_agenticvirtualagents_aggregates_query(
        self,
        *,
        body: _schemas.AgenticVirtualAgentAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentAggregateQueryResponse:
        """Query for agentic virtual agent aggregates

        POST /api/v2/analytics/agenticvirtualagents/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agenticvirtualagents-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/agenticvirtualagents/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_agents_status_counts(
        self,
        *,
        body: _schemas.AgentStateCountsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsAgentStateCountsResponse:
        """Count agents by different groupings

        POST /api/v2/analytics/agents/status/counts
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentState:view
        Query params: groupBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agents-status-counts
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/agents/status/counts',
            query=query,
            query_collection_formats={'groupBy': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_agents_status_query(
        self,
        *,
        body: _schemas.AgentStateQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsAgentStateQueryResponse:
        """Retrieve the top 50 agents matching the query filters

        POST /api/v2/analytics/agents/status/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentState:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agents-status-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/agents/status/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_agent_status(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsAgentStateAgentResponse:
        """Get an agent and their active sessions by user ID

        GET /api/v2/analytics/agents/{userId}/status
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentState:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agents--userId--status
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/agents/{userId}/status',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_botflow_divisions_reportingturns(
        self,
        *,
        bot_flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReportingTurnsResponse:
        """Get Reporting Turns (division aware).

        GET /api/v2/analytics/botflows/{botFlowId}/divisions/reportingturns
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botFlowDivisionAwareReportingTurn:view
        Query params: after, pageSize, interval, actionId, sessionId, language, askActionResults
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-botflows--botFlowId--divisions-reportingturns
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/botflows/{botFlowId}/divisions/reportingturns',
            path_params={'botFlowId': bot_flow_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_botflow_reportingturns(
        self,
        *,
        bot_flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReportingTurnsResponse:
        """Get Reporting Turns.

        GET /api/v2/analytics/botflows/{botFlowId}/reportingturns
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botFlowReportingTurn:view
        Query params: after, pageSize, interval, actionId, sessionId, language, askActionResults
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-botflows--botFlowId--reportingturns
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/botflows/{botFlowId}/reportingturns',
            path_params={'botFlowId': bot_flow_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_botflow_sessions(
        self,
        *,
        bot_flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SessionsResponse:
        """Get Bot Flow Sessions.

        GET /api/v2/analytics/botflows/{botFlowId}/sessions
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botFlowSession:view
        Query params: after, pageSize, interval, botResultCategories, endLanguage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-botflows--botFlowId--sessions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/botflows/{botFlowId}/sessions',
            path_params={'botFlowId': bot_flow_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_bots_aggregates_jobs(
        self,
        *,
        body: _schemas.BotAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for bot aggregates asynchronously

        POST /api/v2/analytics/bots/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-bots-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/bots/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_bots_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for bot aggregates

        GET /api/v2/analytics/bots/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-bots-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/bots/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_bots_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for bot aggregates

        DELETE /api/v2/analytics/bots/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:botAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-bots-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/bots/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_bots_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/bots/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-bots-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/bots/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_bots_aggregates_query(
        self,
        *,
        body: _schemas.BotAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotAggregateQueryResponse:
        """Query for bot aggregates

        POST /api/v2/analytics/bots/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-bots-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/bots/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_casemanagement_aggregates_jobs(
        self,
        *,
        body: _schemas.CaseManagementAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for case management aggregates asynchronously

        POST /api/v2/analytics/casemanagement/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:caseManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-casemanagement-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/casemanagement/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_casemanagement_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for case management aggregates

        GET /api/v2/analytics/casemanagement/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:caseManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-casemanagement-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/casemanagement/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_casemanagement_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for case management aggregates

        DELETE /api/v2/analytics/casemanagement/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:caseManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-casemanagement-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/casemanagement/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_casemanagement_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseManagementAsyncAggregateQueryResponse:
        """Fetch a page of results for an async case management query

        GET /api/v2/analytics/casemanagement/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:caseManagementAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-casemanagement-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/casemanagement/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_casemanagement_aggregates_query(
        self,
        *,
        body: _schemas.CaseManagementAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseManagementAggregateQueryResponse:
        """Query for case management aggregates

        POST /api/v2/analytics/casemanagement/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:caseManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-casemanagement-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/casemanagement/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_conversations_activity_query(
        self,
        *,
        body: _schemas.ConversationActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationActivityResponse:
        """Query for conversation activity observations

        POST /api/v2/analytics/conversations/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:queueObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-activity-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_conversations_aggregates_jobs(
        self,
        *,
        body: _schemas.ConversationAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for conversation aggregates asynchronously

        POST /api/v2/analytics/conversations/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversations_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for conversation aggregates

        GET /api/v2/analytics/conversations/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_conversations_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for conversation aggregates

        DELETE /api/v2/analytics/conversations/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-conversations-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/conversations/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversations_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/conversations/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_conversations_aggregates_query(
        self,
        *,
        body: _schemas.ConversationAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationAggregateQueryResponse:
        """Query for conversation aggregates

        POST /api/v2/analytics/conversations/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversations_details(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationWithoutAttributesMultiGetResponse:
        """Gets multiple conversations by id

        GET /api/v2/analytics/conversations/details
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_conversations_details_jobs(
        self,
        *,
        body: _schemas.AsyncConversationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for conversation details asynchronously

        POST /api/v2/analytics/conversations/details/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view, externalContacts:conversation:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-details-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/details/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversations_details_jobs_availability(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataAvailabilityResponse:
        """Lookup the datalake availability date and time

        GET /api/v2/analytics/conversations/details/jobs/availability
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs-availability
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details/jobs/availability',
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversations_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for conversation details

        GET /api/v2/analytics/conversations/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_conversations_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async details job

        DELETE /api/v2/analytics/conversations/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-conversations-details-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/conversations/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversations_details_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationAsyncQueryResponse:
        """Fetch a page of results for an async details job

        GET /api/v2/analytics/conversations/details/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Query params: cursor, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_conversations_details_query(
        self,
        *,
        body: _schemas.ConversationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationQueryResponse:
        """Query for conversation details

        POST /api/v2/analytics/conversations/details/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view, externalContacts:conversation:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-details-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/details/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversation_details(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationWithoutAttributes:
        """Get a conversation by id

        GET /api/v2/analytics/conversations/{conversationId}/details
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations--conversationId--details
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/{conversationId}/details',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_conversation_details_properties(
        self,
        *,
        conversation_id: str,
        body: _schemas.PropertyIndexRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PropertyIndexRequest:
        """Index conversation properties

        POST /api/v2/analytics/conversations/{conversationId}/details/properties
        OAuth Scopes: analytics
        Permissions (ANY): analytics:conversationProperties:index
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations--conversationId--details-properties
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/{conversationId}/details/properties',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_copilots_aggregates_jobs(
        self,
        *,
        body: _schemas.CopilotAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for copilot aggregates asynchronously

        POST /api/v2/analytics/copilots/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:copilotsAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-copilots-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/copilots/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_copilots_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for copilot aggregates

        GET /api/v2/analytics/copilots/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:copilotsAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-copilots-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/copilots/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_copilots_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for copilot aggregates

        DELETE /api/v2/analytics/copilots/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:copilotsAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-copilots-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/copilots/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_copilots_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CopilotAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/copilots/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:copilotsAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-copilots-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/copilots/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_copilots_aggregates_query(
        self,
        *,
        body: _schemas.CopilotAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CopilotAggregateQueryResponse:
        """Query for copilot aggregates

        POST /api/v2/analytics/copilots/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:copilotsAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-copilots-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/copilots/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_dataextraction_downloads_bulk(
        self,
        *,
        body: _schemas.DownloadServiceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataExtractionFileUrlListing:
        """Get download URLs for analytics data warehouse files

        POST /api/v2/analytics/dataextraction/downloads/bulk
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:datawarehouse:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-dataextraction-downloads-bulk
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/dataextraction/downloads/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_dataextraction_downloads_metadata(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataExtractionFileSchemaListing:
        """Get metadata on files available for extraction

        GET /api/v2/analytics/dataextraction/downloads/metadata
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:datawarehouse:view
        Query params: before, after, pageSize, dataSchema, dateStart, dateEnd
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-dataextraction-downloads-metadata
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/dataextraction/downloads/metadata',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_dataextraction_download(
        self,
        *,
        download_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Get analytics data warehouse file download

        GET /api/v2/analytics/dataextraction/downloads/{downloadId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:datawarehouse:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-dataextraction-downloads--downloadId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/dataextraction/downloads/{downloadId}',
            path_params={'downloadId': download_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_dataretention_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsDataRetentionResponse:
        """Get analytics data retention setting

        GET /api/v2/analytics/dataretention/settings
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:dataRetention:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-dataretention-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/dataretention/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_analytics_dataretention_settings(
        self,
        *,
        body: _schemas.UpdateAnalyticsDataRetentionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsDataRetentionResponse:
        """Update analytics data retention setting

        PUT /api/v2/analytics/dataretention/settings
        OAuth Scopes: analytics
        Permissions (ANY): analytics:dataRetention:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-analytics-dataretention-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/analytics/dataretention/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_evaluations_aggregates_jobs(
        self,
        *,
        body: _schemas.EvaluationAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for evaluation aggregates asynchronously

        POST /api/v2/analytics/evaluations/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:evaluationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-evaluations-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/evaluations/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_evaluations_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for evaluation aggregates

        GET /api/v2/analytics/evaluations/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:evaluationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-evaluations-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/evaluations/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_evaluations_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for evaluation aggregates

        DELETE /api/v2/analytics/evaluations/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:evaluationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-evaluations-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/evaluations/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_evaluations_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/evaluations/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:evaluationAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-evaluations-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/evaluations/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_evaluations_aggregates_query(
        self,
        *,
        body: _schemas.EvaluationAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationAggregateQueryResponse:
        """Query for evaluation aggregates

        POST /api/v2/analytics/evaluations/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:evaluationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-evaluations-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/evaluations/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_flowexecutions_aggregates_jobs(
        self,
        *,
        body: _schemas.FlowExecutionAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for flow execution aggregates asynchronously

        POST /api/v2/analytics/flowexecutions/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowExecutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flowexecutions-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/flowexecutions/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_flowexecutions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for flow execution aggregates

        GET /api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowExecutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-flowexecutions-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_flowexecutions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for flow execution aggregates

        DELETE /api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:flowExecutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-flowexecutions-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_flowexecutions_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowExecutionAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowExecutionAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-flowexecutions-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_flowexecutions_aggregates_query(
        self,
        *,
        body: _schemas.FlowExecutionAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowExecutionAggregateQueryResponse:
        """Query for flow execution aggregates

        POST /api/v2/analytics/flowexecutions/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowExecutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flowexecutions-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/flowexecutions/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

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

    def post_analytics_journeys_aggregates_jobs(
        self,
        *,
        body: _schemas.JourneyAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for journey aggregates asynchronously

        POST /api/v2/analytics/journeys/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-journeys-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/journeys/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_journeys_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for journey aggregates

        GET /api/v2/analytics/journeys/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-journeys-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/journeys/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_journeys_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for journey aggregates

        DELETE /api/v2/analytics/journeys/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-journeys-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/journeys/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_journeys_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/journeys/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-journeys-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/journeys/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_journeys_aggregates_query(
        self,
        *,
        body: _schemas.JourneyAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyAggregateQueryResponse:
        """Query for journey aggregates

        POST /api/v2/analytics/journeys/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-journeys-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/journeys/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_knowledge_aggregates_jobs(
        self,
        *,
        body: _schemas.KnowledgeAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for knowledge aggregates asynchronously

        POST /api/v2/analytics/knowledge/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:knowledgeAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-knowledge-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/knowledge/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_knowledge_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for knowledge aggregates

        GET /api/v2/analytics/knowledge/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:knowledgeAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-knowledge-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/knowledge/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_knowledge_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for knowledge aggregates

        DELETE /api/v2/analytics/knowledge/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:knowledgeAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-knowledge-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/knowledge/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_knowledge_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/knowledge/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:knowledgeAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-knowledge-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/knowledge/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_knowledge_aggregates_query(
        self,
        *,
        body: _schemas.KnowledgeAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeAggregateQueryResponse:
        """Query for knowledge aggregates

        POST /api/v2/analytics/knowledge/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:knowledgeAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-knowledge-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/knowledge/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_kpiattributions_aggregates_jobs(
        self,
        *,
        body: _schemas.KpiAttributionAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for KPI attribution aggregates asynchronously

        POST /api/v2/analytics/kpiattributions/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:customKpiAttributionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-kpiattributions-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/kpiattributions/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_kpiattributions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for KPI attribution aggregates

        GET /api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:customKpiAttributionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-kpiattributions-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_kpiattributions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for KPI attribution aggregates

        DELETE /api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:customKpiAttributionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-kpiattributions-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_kpiattributions_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KpiAttributionAsyncAggregateQueryResponse:
        """Fetch a page of results for an async KPI attribution aggregates query

        GET /api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:customKpiAttributionAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-kpiattributions-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_kpiattributions_aggregates_query(
        self,
        *,
        body: _schemas.KpiAttributionAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KpiAttributionAggregateQueryResponse:
        """Query for KPI attribution aggregates

        POST /api/v2/analytics/kpiattributions/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:customKpiAttributionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-kpiattributions-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/kpiattributions/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_queues_observations_query(
        self,
        *,
        body: _schemas.QueueObservationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueObservationQueryResponse:
        """Query for queue observations

        POST /api/v2/analytics/queues/observations/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:queueObservation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-queues-observations-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/queues/observations/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_ratelimits_aggregates_query(
        self,
        *,
        body: _schemas.RateLimitAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RateLimitAggregateQueryResponse:
        """Query for limits rate limit aggregates. Data populated when limits reach 90% of the maximum. Not a source of truth for limits hit but a best effort estimate.

        POST /api/v2/analytics/ratelimits/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:rateLimitAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-ratelimits-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/ratelimits/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_reporting_dashboards_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DashboardUserListing:
        """Get dashboards summary for users in a org

        GET /api/v2/analytics/reporting/dashboards/users
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dashboardConfigurations:view
        Query params: sortBy, pageNumber, pageSize, id, state, deletedOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-dashboards-users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/dashboards/users',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_reporting_dashboards_users_bulk_remove(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk soft delete dashboards owned by other user(s)

        POST /api/v2/analytics/reporting/dashboards/users/bulk/remove
        OAuth Scopes: analytics
        Permissions (ANY): analytics:dashboardConfigurations:deleteActive, analytics:dashboardConfigurations:deleteInactive
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-reporting-dashboards-users-bulk-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/reporting/dashboards/users/bulk/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_reporting_dashboards_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DashboardUser:
        """Get dashboards summary for a user

        GET /api/v2/analytics/reporting/dashboards/users/{userId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dashboardConfigurations:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-dashboards-users--userId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/dashboards/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_reporting_exports(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReportingExportJobListing:
        """Get all view export requests for a user

        GET /api/v2/analytics/reporting/exports
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dataExport:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-exports
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/exports',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_reporting_exports(
        self,
        *,
        body: _schemas.ReportingExportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReportingExportJobResponse:
        """Generate a view export request

        POST /api/v2/analytics/reporting/exports
        OAuth Scopes: analytics
        Permissions (ALL): analytics:dataExport:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-reporting-exports
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/reporting/exports',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_reporting_exports_metadata(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReportingExportMetadataJobListing:
        """Get all export metadata

        GET /api/v2/analytics/reporting/exports/metadata
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dataExport:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-exports-metadata
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/exports/metadata',
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_reporting_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsReportingSettings:
        """Get AnalyticsReportingSettings for an organization

        GET /api/v2/analytics/reporting/settings
        OAuth Scopes: analytics, analytics:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/settings',
            headers=headers,
            timeout=timeout,
        )

    def patch_analytics_reporting_settings(
        self,
        *,
        body: _schemas.AnalyticsReportingSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsReportingSettings:
        """Patch AnalyticsReportingSettings values for an organization

        PATCH /api/v2/analytics/reporting/settings
        OAuth Scopes: analytics
        Permissions (ANY): analytics:reportingSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-analytics-reporting-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/analytics/reporting/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_reporting_settings_dashboards_bulk_remove(
        self,
        *,
        body: _schemas.DashboardConfigurationBulkRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk soft delete dashboard configurations

        POST /api/v2/analytics/reporting/settings/dashboards/bulk/remove
        OAuth Scopes: analytics
        Permissions (ALL): analytics:dashboardConfigurations:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-reporting-settings-dashboards-bulk-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/reporting/settings/dashboards/bulk/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_reporting_settings_dashboards_query(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DashboardConfigurationListing:
        """Get list of dashboard configurations

        GET /api/v2/analytics/reporting/settings/dashboards/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dashboardConfigurations:view
        Query params: name, dashboardType, dashboardState, dashboardAccessFilter, sortBy, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-settings-dashboards-query
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/settings/dashboards/query',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_reporting_settings_dashboards_query(
        self,
        *,
        body: _schemas.DashboardConfigurationQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DashboardConfigurationListing:
        """Query dashboard configurations

        POST /api/v2/analytics/reporting/settings/dashboards/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dashboardConfigurations:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-reporting-settings-dashboards-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/reporting/settings/dashboards/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_reporting_settings_user_dashboards(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DashboardConfigurationListing:
        """Get list of dashboards for an user

        GET /api/v2/analytics/reporting/settings/users/{userId}/dashboards
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dashboardConfigurations:viewPrivate
        Query params: sortBy, pageNumber, pageSize, publicOnly, favoriteOnly, deletedOnly, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-settings-users--userId--dashboards
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/settings/users/{userId}/dashboards',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_resolutions_aggregates_jobs(
        self,
        *,
        body: _schemas.ResolutionAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for resolution aggregates asynchronously

        POST /api/v2/analytics/resolutions/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:resolutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-resolutions-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/resolutions/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_resolutions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for resolution aggregates

        GET /api/v2/analytics/resolutions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:resolutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-resolutions-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/resolutions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_resolutions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for resolution aggregates

        DELETE /api/v2/analytics/resolutions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:resolutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-resolutions-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/resolutions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_resolutions_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResolutionAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/resolutions/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:resolutionAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-resolutions-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/resolutions/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_resolutions_aggregates_query(
        self,
        *,
        body: _schemas.ResolutionAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResolutionAggregateQueryResponse:
        """Query for resolution aggregates

        POST /api/v2/analytics/resolutions/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:resolutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-resolutions-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/resolutions/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_routing_activity_query(
        self,
        *,
        body: _schemas.RoutingActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingActivityResponse:
        """Query for user activity observations

        POST /api/v2/analytics/routing/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:queueObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-routing-activity-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/routing/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_summaries_aggregates_jobs(
        self,
        *,
        body: _schemas.SummaryAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for summary aggregates asynchronously

        POST /api/v2/analytics/summaries/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:summaryAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-summaries-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/summaries/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_summaries_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for summary aggregates

        GET /api/v2/analytics/summaries/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:summaryAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-summaries-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/summaries/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_summaries_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for summary aggregates

        DELETE /api/v2/analytics/summaries/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:summaryAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-summaries-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/summaries/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_summaries_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummaryAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/summaries/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:summaryAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-summaries-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/summaries/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_summaries_aggregates_query(
        self,
        *,
        body: _schemas.SummaryAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummaryAggregateQueryResponse:
        """Query for summary aggregates

        POST /api/v2/analytics/summaries/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:summaryAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-summaries-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/summaries/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_surveys_aggregates_jobs(
        self,
        *,
        body: _schemas.SurveyAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for survey aggregates asynchronously

        POST /api/v2/analytics/surveys/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:surveyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-surveys-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/surveys/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_surveys_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for survey aggregates

        GET /api/v2/analytics/surveys/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:surveyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-surveys-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/surveys/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_surveys_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for survey aggregates

        DELETE /api/v2/analytics/surveys/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:surveyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-surveys-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/surveys/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_surveys_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/surveys/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:surveyAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-surveys-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/surveys/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_surveys_aggregates_query(
        self,
        *,
        body: _schemas.SurveyAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyAggregateQueryResponse:
        """Query for survey aggregates

        POST /api/v2/analytics/surveys/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:surveyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-surveys-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/surveys/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_taskmanagement_aggregates_jobs(
        self,
        *,
        body: _schemas.TaskManagementAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for task management aggregates asynchronously

        POST /api/v2/analytics/taskmanagement/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:taskManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-taskmanagement-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/taskmanagement/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_taskmanagement_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for task management aggregates

        GET /api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:taskManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-taskmanagement-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_taskmanagement_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for task management aggregates

        DELETE /api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:taskManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-taskmanagement-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_taskmanagement_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TaskManagementAsyncAggregateQueryResponse:
        """Fetch a page of results for an async task management query

        GET /api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:taskManagementAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-taskmanagement-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_taskmanagement_aggregates_query(
        self,
        *,
        body: _schemas.TaskManagementAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TaskManagementAggregateQueryResponse:
        """Query for task management aggregates

        POST /api/v2/analytics/taskmanagement/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:taskManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-taskmanagement-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/taskmanagement/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_taskmanagement_metrics_query(
        self,
        *,
        body: _schemas.TaskManagementObservationQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TaskManagementObservationQueryResponse:
        """Query for task management observations

        POST /api/v2/analytics/taskmanagement/metrics/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:taskManagementObservation:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-taskmanagement-metrics-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/taskmanagement/metrics/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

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

    def post_analytics_transcripts_aggregates_jobs(
        self,
        *,
        body: _schemas.TranscriptAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for transcript aggregates asynchronously

        POST /api/v2/analytics/transcripts/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-transcripts-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/transcripts/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_transcripts_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for transcript aggregates

        GET /api/v2/analytics/transcripts/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-transcripts-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/transcripts/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_transcripts_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for transcript aggregates

        DELETE /api/v2/analytics/transcripts/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-transcripts-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/transcripts/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_transcripts_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/transcripts/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-transcripts-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/transcripts/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_transcripts_aggregates_query(
        self,
        *,
        body: _schemas.TranscriptAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptAggregateQueryResponse:
        """Query for transcript aggregates

        POST /api/v2/analytics/transcripts/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-transcripts-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/transcripts/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_users_activity_query(
        self,
        *,
        body: _schemas.UserActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserActivityResponse:
        """Query for user activity observations

        POST /api/v2/analytics/users/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-activity-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/users/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_users_aggregates_jobs(
        self,
        *,
        body: _schemas.UserAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for user aggregates asynchronously

        POST /api/v2/analytics/users/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/users/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_users_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for user aggregates

        GET /api/v2/analytics/users/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/users/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_users_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for user aggregates

        DELETE /api/v2/analytics/users/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-users-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/users/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_users_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/users/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/users/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_users_aggregates_query(
        self,
        *,
        body: _schemas.UserAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAggregateQueryResponse:
        """Query for user aggregates

        POST /api/v2/analytics/users/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/users/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_users_details_jobs(
        self,
        *,
        body: _schemas.AsyncUserDetailsQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for user details asynchronously

        POST /api/v2/analytics/users/details/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-details-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/users/details/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_users_details_jobs_availability(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataAvailabilityResponse:
        """Lookup the datalake availability date and time

        GET /api/v2/analytics/users/details/jobs/availability
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs-availability
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/users/details/jobs/availability',
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_users_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for user details

        GET /api/v2/analytics/users/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/users/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_users_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request

        DELETE /api/v2/analytics/users/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-users-details-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/users/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_users_details_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsUserDetailsAsyncQueryResponse:
        """Fetch a page of results for an async query

        GET /api/v2/analytics/users/details/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Query params: cursor, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/users/details/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_users_details_query(
        self,
        *,
        body: _schemas.UserDetailsQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsUserDetailsQueryResponse:
        """Query for user details

        POST /api/v2/analytics/users/details/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-details-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/users/details/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_users_observations_query(
        self,
        *,
        body: _schemas.UserObservationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserObservationQueryResponse:
        """Query for user observations

        POST /api/v2/analytics/users/observations/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userObservation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-observations-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/users/observations/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncAnalyticsApi:
    """Asynchronous Analytics API (143 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_analytics_actions_aggregates_jobs(
        self,
        *,
        body: _schemas.ActionAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for action aggregates asynchronously

        POST /api/v2/analytics/actions/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-actions-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/actions/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_actions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for action aggregates

        GET /api/v2/analytics/actions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-actions-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/actions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_actions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for action aggregates

        DELETE /api/v2/analytics/actions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-actions-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/actions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_actions_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/actions/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-actions-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/actions/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_actions_aggregates_query(
        self,
        *,
        body: _schemas.ActionAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionAggregateQueryResponse:
        """Query for action aggregates

        POST /api/v2/analytics/actions/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-actions-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/actions/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_agentcopilots_aggregates_jobs(
        self,
        *,
        body: _schemas.AgentCopilotAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for agent copilot aggregates asynchronously

        POST /api/v2/analytics/agentcopilots/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentCopilotAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agentcopilots-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/agentcopilots/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_agentcopilots_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for agent copilot aggregates

        GET /api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentCopilotAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agentcopilots-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_agentcopilots_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for agent copilot aggregates

        DELETE /api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:agentCopilotAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-agentcopilots-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_agentcopilots_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentCopilotAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentCopilotAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agentcopilots-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/agentcopilots/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_agentcopilots_aggregates_query(
        self,
        *,
        body: _schemas.AgentCopilotAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentCopilotAggregateQueryResponse:
        """Query for agent copilot aggregates

        POST /api/v2/analytics/agentcopilots/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentCopilotAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agentcopilots-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/agentcopilots/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_agenticvirtualagents_aggregates_jobs(
        self,
        *,
        body: _schemas.AgenticVirtualAgentAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for agentic virtual agent aggregates asynchronously

        POST /api/v2/analytics/agenticvirtualagents/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agenticvirtualagents-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/agenticvirtualagents/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_agenticvirtualagents_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for agentic virtual agent aggregates

        GET /api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agenticvirtualagents-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_agenticvirtualagents_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for agentic virtual agent aggregates

        DELETE /api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-agenticvirtualagents-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_agenticvirtualagents_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentAsyncAggregateQueryResponse:
        """Fetch a page of results for an async agentic virtual agent aggregates query

        GET /api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agenticvirtualagents-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/agenticvirtualagents/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_agenticvirtualagents_aggregates_query(
        self,
        *,
        body: _schemas.AgenticVirtualAgentAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentAggregateQueryResponse:
        """Query for agentic virtual agent aggregates

        POST /api/v2/analytics/agenticvirtualagents/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agenticVirtualAgentAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agenticvirtualagents-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/agenticvirtualagents/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_agents_status_counts(
        self,
        *,
        body: _schemas.AgentStateCountsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsAgentStateCountsResponse:
        """Count agents by different groupings

        POST /api/v2/analytics/agents/status/counts
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentState:view
        Query params: groupBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agents-status-counts
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/agents/status/counts',
            query=query,
            query_collection_formats={'groupBy': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_agents_status_query(
        self,
        *,
        body: _schemas.AgentStateQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsAgentStateQueryResponse:
        """Retrieve the top 50 agents matching the query filters

        POST /api/v2/analytics/agents/status/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentState:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-agents-status-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/agents/status/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_agent_status(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsAgentStateAgentResponse:
        """Get an agent and their active sessions by user ID

        GET /api/v2/analytics/agents/{userId}/status
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentState:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-agents--userId--status
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/agents/{userId}/status',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_botflow_divisions_reportingturns(
        self,
        *,
        bot_flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReportingTurnsResponse:
        """Get Reporting Turns (division aware).

        GET /api/v2/analytics/botflows/{botFlowId}/divisions/reportingturns
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botFlowDivisionAwareReportingTurn:view
        Query params: after, pageSize, interval, actionId, sessionId, language, askActionResults
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-botflows--botFlowId--divisions-reportingturns
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/botflows/{botFlowId}/divisions/reportingturns',
            path_params={'botFlowId': bot_flow_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_botflow_reportingturns(
        self,
        *,
        bot_flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReportingTurnsResponse:
        """Get Reporting Turns.

        GET /api/v2/analytics/botflows/{botFlowId}/reportingturns
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botFlowReportingTurn:view
        Query params: after, pageSize, interval, actionId, sessionId, language, askActionResults
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-botflows--botFlowId--reportingturns
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/botflows/{botFlowId}/reportingturns',
            path_params={'botFlowId': bot_flow_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_botflow_sessions(
        self,
        *,
        bot_flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SessionsResponse:
        """Get Bot Flow Sessions.

        GET /api/v2/analytics/botflows/{botFlowId}/sessions
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botFlowSession:view
        Query params: after, pageSize, interval, botResultCategories, endLanguage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-botflows--botFlowId--sessions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/botflows/{botFlowId}/sessions',
            path_params={'botFlowId': bot_flow_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_bots_aggregates_jobs(
        self,
        *,
        body: _schemas.BotAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for bot aggregates asynchronously

        POST /api/v2/analytics/bots/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-bots-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/bots/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_bots_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for bot aggregates

        GET /api/v2/analytics/bots/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-bots-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/bots/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_bots_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for bot aggregates

        DELETE /api/v2/analytics/bots/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:botAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-bots-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/bots/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_bots_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/bots/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-bots-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/bots/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_bots_aggregates_query(
        self,
        *,
        body: _schemas.BotAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotAggregateQueryResponse:
        """Query for bot aggregates

        POST /api/v2/analytics/bots/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:botAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-bots-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/bots/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_casemanagement_aggregates_jobs(
        self,
        *,
        body: _schemas.CaseManagementAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for case management aggregates asynchronously

        POST /api/v2/analytics/casemanagement/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:caseManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-casemanagement-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/casemanagement/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_casemanagement_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for case management aggregates

        GET /api/v2/analytics/casemanagement/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:caseManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-casemanagement-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/casemanagement/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_casemanagement_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for case management aggregates

        DELETE /api/v2/analytics/casemanagement/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:caseManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-casemanagement-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/casemanagement/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_casemanagement_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseManagementAsyncAggregateQueryResponse:
        """Fetch a page of results for an async case management query

        GET /api/v2/analytics/casemanagement/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:caseManagementAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-casemanagement-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/casemanagement/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_casemanagement_aggregates_query(
        self,
        *,
        body: _schemas.CaseManagementAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseManagementAggregateQueryResponse:
        """Query for case management aggregates

        POST /api/v2/analytics/casemanagement/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:caseManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-casemanagement-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/casemanagement/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_conversations_activity_query(
        self,
        *,
        body: _schemas.ConversationActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationActivityResponse:
        """Query for conversation activity observations

        POST /api/v2/analytics/conversations/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:queueObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-activity-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_conversations_aggregates_jobs(
        self,
        *,
        body: _schemas.ConversationAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for conversation aggregates asynchronously

        POST /api/v2/analytics/conversations/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversations_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for conversation aggregates

        GET /api/v2/analytics/conversations/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_conversations_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for conversation aggregates

        DELETE /api/v2/analytics/conversations/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-conversations-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/conversations/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversations_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/conversations/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_conversations_aggregates_query(
        self,
        *,
        body: _schemas.ConversationAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationAggregateQueryResponse:
        """Query for conversation aggregates

        POST /api/v2/analytics/conversations/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversations_details(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationWithoutAttributesMultiGetResponse:
        """Gets multiple conversations by id

        GET /api/v2/analytics/conversations/details
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_conversations_details_jobs(
        self,
        *,
        body: _schemas.AsyncConversationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for conversation details asynchronously

        POST /api/v2/analytics/conversations/details/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view, externalContacts:conversation:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-details-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/details/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversations_details_jobs_availability(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataAvailabilityResponse:
        """Lookup the datalake availability date and time

        GET /api/v2/analytics/conversations/details/jobs/availability
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs-availability
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details/jobs/availability',
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversations_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for conversation details

        GET /api/v2/analytics/conversations/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_conversations_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async details job

        DELETE /api/v2/analytics/conversations/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-conversations-details-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/conversations/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversations_details_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationAsyncQueryResponse:
        """Fetch a page of results for an async details job

        GET /api/v2/analytics/conversations/details/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Query params: cursor, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_conversations_details_query(
        self,
        *,
        body: _schemas.ConversationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationQueryResponse:
        """Query for conversation details

        POST /api/v2/analytics/conversations/details/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view, externalContacts:conversation:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-details-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/details/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversation_details(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationWithoutAttributes:
        """Get a conversation by id

        GET /api/v2/analytics/conversations/{conversationId}/details
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations--conversationId--details
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/{conversationId}/details',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_conversation_details_properties(
        self,
        *,
        conversation_id: str,
        body: _schemas.PropertyIndexRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PropertyIndexRequest:
        """Index conversation properties

        POST /api/v2/analytics/conversations/{conversationId}/details/properties
        OAuth Scopes: analytics
        Permissions (ANY): analytics:conversationProperties:index
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations--conversationId--details-properties
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/{conversationId}/details/properties',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_copilots_aggregates_jobs(
        self,
        *,
        body: _schemas.CopilotAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for copilot aggregates asynchronously

        POST /api/v2/analytics/copilots/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:copilotsAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-copilots-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/copilots/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_copilots_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for copilot aggregates

        GET /api/v2/analytics/copilots/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:copilotsAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-copilots-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/copilots/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_copilots_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for copilot aggregates

        DELETE /api/v2/analytics/copilots/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:copilotsAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-copilots-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/copilots/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_copilots_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CopilotAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/copilots/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:copilotsAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-copilots-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/copilots/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_copilots_aggregates_query(
        self,
        *,
        body: _schemas.CopilotAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CopilotAggregateQueryResponse:
        """Query for copilot aggregates

        POST /api/v2/analytics/copilots/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:copilotsAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-copilots-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/copilots/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_dataextraction_downloads_bulk(
        self,
        *,
        body: _schemas.DownloadServiceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataExtractionFileUrlListing:
        """Get download URLs for analytics data warehouse files

        POST /api/v2/analytics/dataextraction/downloads/bulk
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:datawarehouse:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-dataextraction-downloads-bulk
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/dataextraction/downloads/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_dataextraction_downloads_metadata(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataExtractionFileSchemaListing:
        """Get metadata on files available for extraction

        GET /api/v2/analytics/dataextraction/downloads/metadata
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:datawarehouse:view
        Query params: before, after, pageSize, dataSchema, dateStart, dateEnd
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-dataextraction-downloads-metadata
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/dataextraction/downloads/metadata',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_dataextraction_download(
        self,
        *,
        download_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Get analytics data warehouse file download

        GET /api/v2/analytics/dataextraction/downloads/{downloadId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:datawarehouse:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-dataextraction-downloads--downloadId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/dataextraction/downloads/{downloadId}',
            path_params={'downloadId': download_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_dataretention_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsDataRetentionResponse:
        """Get analytics data retention setting

        GET /api/v2/analytics/dataretention/settings
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:dataRetention:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-dataretention-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/dataretention/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_analytics_dataretention_settings(
        self,
        *,
        body: _schemas.UpdateAnalyticsDataRetentionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsDataRetentionResponse:
        """Update analytics data retention setting

        PUT /api/v2/analytics/dataretention/settings
        OAuth Scopes: analytics
        Permissions (ANY): analytics:dataRetention:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-analytics-dataretention-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/analytics/dataretention/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_evaluations_aggregates_jobs(
        self,
        *,
        body: _schemas.EvaluationAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for evaluation aggregates asynchronously

        POST /api/v2/analytics/evaluations/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:evaluationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-evaluations-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/evaluations/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_evaluations_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for evaluation aggregates

        GET /api/v2/analytics/evaluations/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:evaluationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-evaluations-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/evaluations/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_evaluations_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for evaluation aggregates

        DELETE /api/v2/analytics/evaluations/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:evaluationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-evaluations-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/evaluations/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_evaluations_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/evaluations/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:evaluationAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-evaluations-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/evaluations/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_evaluations_aggregates_query(
        self,
        *,
        body: _schemas.EvaluationAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationAggregateQueryResponse:
        """Query for evaluation aggregates

        POST /api/v2/analytics/evaluations/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:evaluationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-evaluations-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/evaluations/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_flowexecutions_aggregates_jobs(
        self,
        *,
        body: _schemas.FlowExecutionAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for flow execution aggregates asynchronously

        POST /api/v2/analytics/flowexecutions/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowExecutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flowexecutions-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/flowexecutions/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_flowexecutions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for flow execution aggregates

        GET /api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowExecutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-flowexecutions-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_flowexecutions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for flow execution aggregates

        DELETE /api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:flowExecutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-flowexecutions-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_flowexecutions_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowExecutionAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowExecutionAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-flowexecutions-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/flowexecutions/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_flowexecutions_aggregates_query(
        self,
        *,
        body: _schemas.FlowExecutionAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowExecutionAggregateQueryResponse:
        """Query for flow execution aggregates

        POST /api/v2/analytics/flowexecutions/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:flowExecutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-flowexecutions-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/flowexecutions/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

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

    async def post_analytics_journeys_aggregates_jobs(
        self,
        *,
        body: _schemas.JourneyAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for journey aggregates asynchronously

        POST /api/v2/analytics/journeys/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-journeys-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/journeys/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_journeys_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for journey aggregates

        GET /api/v2/analytics/journeys/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-journeys-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/journeys/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_journeys_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for journey aggregates

        DELETE /api/v2/analytics/journeys/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-journeys-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/journeys/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_journeys_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/journeys/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-journeys-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/journeys/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_journeys_aggregates_query(
        self,
        *,
        body: _schemas.JourneyAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyAggregateQueryResponse:
        """Query for journey aggregates

        POST /api/v2/analytics/journeys/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-journeys-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/journeys/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_knowledge_aggregates_jobs(
        self,
        *,
        body: _schemas.KnowledgeAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for knowledge aggregates asynchronously

        POST /api/v2/analytics/knowledge/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:knowledgeAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-knowledge-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/knowledge/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_knowledge_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for knowledge aggregates

        GET /api/v2/analytics/knowledge/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:knowledgeAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-knowledge-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/knowledge/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_knowledge_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for knowledge aggregates

        DELETE /api/v2/analytics/knowledge/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:knowledgeAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-knowledge-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/knowledge/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_knowledge_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/knowledge/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:knowledgeAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-knowledge-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/knowledge/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_knowledge_aggregates_query(
        self,
        *,
        body: _schemas.KnowledgeAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeAggregateQueryResponse:
        """Query for knowledge aggregates

        POST /api/v2/analytics/knowledge/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:knowledgeAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-knowledge-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/knowledge/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_kpiattributions_aggregates_jobs(
        self,
        *,
        body: _schemas.KpiAttributionAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for KPI attribution aggregates asynchronously

        POST /api/v2/analytics/kpiattributions/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:customKpiAttributionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-kpiattributions-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/kpiattributions/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_kpiattributions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for KPI attribution aggregates

        GET /api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:customKpiAttributionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-kpiattributions-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_kpiattributions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for KPI attribution aggregates

        DELETE /api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:customKpiAttributionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-kpiattributions-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_kpiattributions_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KpiAttributionAsyncAggregateQueryResponse:
        """Fetch a page of results for an async KPI attribution aggregates query

        GET /api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:customKpiAttributionAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-kpiattributions-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/kpiattributions/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_kpiattributions_aggregates_query(
        self,
        *,
        body: _schemas.KpiAttributionAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KpiAttributionAggregateQueryResponse:
        """Query for KPI attribution aggregates

        POST /api/v2/analytics/kpiattributions/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:customKpiAttributionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-kpiattributions-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/kpiattributions/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_queues_observations_query(
        self,
        *,
        body: _schemas.QueueObservationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueueObservationQueryResponse:
        """Query for queue observations

        POST /api/v2/analytics/queues/observations/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:queueObservation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-queues-observations-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/queues/observations/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_ratelimits_aggregates_query(
        self,
        *,
        body: _schemas.RateLimitAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RateLimitAggregateQueryResponse:
        """Query for limits rate limit aggregates. Data populated when limits reach 90% of the maximum. Not a source of truth for limits hit but a best effort estimate.

        POST /api/v2/analytics/ratelimits/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:rateLimitAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-ratelimits-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/ratelimits/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_reporting_dashboards_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DashboardUserListing:
        """Get dashboards summary for users in a org

        GET /api/v2/analytics/reporting/dashboards/users
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dashboardConfigurations:view
        Query params: sortBy, pageNumber, pageSize, id, state, deletedOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-dashboards-users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/dashboards/users',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_reporting_dashboards_users_bulk_remove(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk soft delete dashboards owned by other user(s)

        POST /api/v2/analytics/reporting/dashboards/users/bulk/remove
        OAuth Scopes: analytics
        Permissions (ANY): analytics:dashboardConfigurations:deleteActive, analytics:dashboardConfigurations:deleteInactive
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-reporting-dashboards-users-bulk-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/reporting/dashboards/users/bulk/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_reporting_dashboards_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DashboardUser:
        """Get dashboards summary for a user

        GET /api/v2/analytics/reporting/dashboards/users/{userId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dashboardConfigurations:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-dashboards-users--userId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/dashboards/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_reporting_exports(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReportingExportJobListing:
        """Get all view export requests for a user

        GET /api/v2/analytics/reporting/exports
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dataExport:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-exports
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/exports',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_reporting_exports(
        self,
        *,
        body: _schemas.ReportingExportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReportingExportJobResponse:
        """Generate a view export request

        POST /api/v2/analytics/reporting/exports
        OAuth Scopes: analytics
        Permissions (ALL): analytics:dataExport:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-reporting-exports
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/reporting/exports',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_reporting_exports_metadata(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReportingExportMetadataJobListing:
        """Get all export metadata

        GET /api/v2/analytics/reporting/exports/metadata
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dataExport:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-exports-metadata
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/exports/metadata',
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_reporting_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsReportingSettings:
        """Get AnalyticsReportingSettings for an organization

        GET /api/v2/analytics/reporting/settings
        OAuth Scopes: analytics, analytics:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/settings',
            headers=headers,
            timeout=timeout,
        )

    async def patch_analytics_reporting_settings(
        self,
        *,
        body: _schemas.AnalyticsReportingSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsReportingSettings:
        """Patch AnalyticsReportingSettings values for an organization

        PATCH /api/v2/analytics/reporting/settings
        OAuth Scopes: analytics
        Permissions (ANY): analytics:reportingSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-analytics-reporting-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/analytics/reporting/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_reporting_settings_dashboards_bulk_remove(
        self,
        *,
        body: _schemas.DashboardConfigurationBulkRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk soft delete dashboard configurations

        POST /api/v2/analytics/reporting/settings/dashboards/bulk/remove
        OAuth Scopes: analytics
        Permissions (ALL): analytics:dashboardConfigurations:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-reporting-settings-dashboards-bulk-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/reporting/settings/dashboards/bulk/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_reporting_settings_dashboards_query(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DashboardConfigurationListing:
        """Get list of dashboard configurations

        GET /api/v2/analytics/reporting/settings/dashboards/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dashboardConfigurations:view
        Query params: name, dashboardType, dashboardState, dashboardAccessFilter, sortBy, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-settings-dashboards-query
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/settings/dashboards/query',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_reporting_settings_dashboards_query(
        self,
        *,
        body: _schemas.DashboardConfigurationQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DashboardConfigurationListing:
        """Query dashboard configurations

        POST /api/v2/analytics/reporting/settings/dashboards/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dashboardConfigurations:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-reporting-settings-dashboards-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/reporting/settings/dashboards/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_reporting_settings_user_dashboards(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DashboardConfigurationListing:
        """Get list of dashboards for an user

        GET /api/v2/analytics/reporting/settings/users/{userId}/dashboards
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:dashboardConfigurations:viewPrivate
        Query params: sortBy, pageNumber, pageSize, publicOnly, favoriteOnly, deletedOnly, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-reporting-settings-users--userId--dashboards
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/reporting/settings/users/{userId}/dashboards',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_resolutions_aggregates_jobs(
        self,
        *,
        body: _schemas.ResolutionAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for resolution aggregates asynchronously

        POST /api/v2/analytics/resolutions/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:resolutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-resolutions-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/resolutions/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_resolutions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for resolution aggregates

        GET /api/v2/analytics/resolutions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:resolutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-resolutions-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/resolutions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_resolutions_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for resolution aggregates

        DELETE /api/v2/analytics/resolutions/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:resolutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-resolutions-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/resolutions/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_resolutions_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResolutionAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/resolutions/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:resolutionAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-resolutions-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/resolutions/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_resolutions_aggregates_query(
        self,
        *,
        body: _schemas.ResolutionAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResolutionAggregateQueryResponse:
        """Query for resolution aggregates

        POST /api/v2/analytics/resolutions/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:resolutionAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-resolutions-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/resolutions/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_routing_activity_query(
        self,
        *,
        body: _schemas.RoutingActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoutingActivityResponse:
        """Query for user activity observations

        POST /api/v2/analytics/routing/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:queueObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-routing-activity-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/routing/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_summaries_aggregates_jobs(
        self,
        *,
        body: _schemas.SummaryAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for summary aggregates asynchronously

        POST /api/v2/analytics/summaries/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:summaryAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-summaries-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/summaries/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_summaries_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for summary aggregates

        GET /api/v2/analytics/summaries/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:summaryAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-summaries-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/summaries/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_summaries_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for summary aggregates

        DELETE /api/v2/analytics/summaries/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:summaryAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-summaries-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/summaries/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_summaries_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummaryAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/summaries/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:summaryAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-summaries-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/summaries/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_summaries_aggregates_query(
        self,
        *,
        body: _schemas.SummaryAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummaryAggregateQueryResponse:
        """Query for summary aggregates

        POST /api/v2/analytics/summaries/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:summaryAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-summaries-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/summaries/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_surveys_aggregates_jobs(
        self,
        *,
        body: _schemas.SurveyAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for survey aggregates asynchronously

        POST /api/v2/analytics/surveys/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:surveyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-surveys-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/surveys/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_surveys_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for survey aggregates

        GET /api/v2/analytics/surveys/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:surveyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-surveys-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/surveys/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_surveys_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for survey aggregates

        DELETE /api/v2/analytics/surveys/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:surveyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-surveys-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/surveys/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_surveys_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/surveys/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:surveyAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-surveys-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/surveys/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_surveys_aggregates_query(
        self,
        *,
        body: _schemas.SurveyAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyAggregateQueryResponse:
        """Query for survey aggregates

        POST /api/v2/analytics/surveys/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:surveyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-surveys-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/surveys/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_taskmanagement_aggregates_jobs(
        self,
        *,
        body: _schemas.TaskManagementAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for task management aggregates asynchronously

        POST /api/v2/analytics/taskmanagement/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:taskManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-taskmanagement-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/taskmanagement/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_taskmanagement_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for task management aggregates

        GET /api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:taskManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-taskmanagement-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_taskmanagement_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for task management aggregates

        DELETE /api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:taskManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-taskmanagement-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_taskmanagement_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TaskManagementAsyncAggregateQueryResponse:
        """Fetch a page of results for an async task management query

        GET /api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:taskManagementAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-taskmanagement-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/taskmanagement/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_taskmanagement_aggregates_query(
        self,
        *,
        body: _schemas.TaskManagementAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TaskManagementAggregateQueryResponse:
        """Query for task management aggregates

        POST /api/v2/analytics/taskmanagement/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:taskManagementAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-taskmanagement-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/taskmanagement/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_taskmanagement_metrics_query(
        self,
        *,
        body: _schemas.TaskManagementObservationQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TaskManagementObservationQueryResponse:
        """Query for task management observations

        POST /api/v2/analytics/taskmanagement/metrics/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ALL): analytics:taskManagementObservation:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-taskmanagement-metrics-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/taskmanagement/metrics/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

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

    async def post_analytics_transcripts_aggregates_jobs(
        self,
        *,
        body: _schemas.TranscriptAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for transcript aggregates asynchronously

        POST /api/v2/analytics/transcripts/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-transcripts-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/transcripts/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_transcripts_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for transcript aggregates

        GET /api/v2/analytics/transcripts/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-transcripts-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/transcripts/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_transcripts_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for transcript aggregates

        DELETE /api/v2/analytics/transcripts/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-transcripts-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/transcripts/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_transcripts_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/transcripts/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-transcripts-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/transcripts/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_transcripts_aggregates_query(
        self,
        *,
        body: _schemas.TranscriptAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptAggregateQueryResponse:
        """Query for transcript aggregates

        POST /api/v2/analytics/transcripts/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:speechAndTextAnalyticsAggregates:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-transcripts-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/transcripts/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_users_activity_query(
        self,
        *,
        body: _schemas.UserActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserActivityResponse:
        """Query for user activity observations

        POST /api/v2/analytics/users/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-activity-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/users/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_users_aggregates_jobs(
        self,
        *,
        body: _schemas.UserAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for user aggregates asynchronously

        POST /api/v2/analytics/users/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/users/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_users_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for user aggregates

        GET /api/v2/analytics/users/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/users/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_users_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for user aggregates

        DELETE /api/v2/analytics/users/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-users-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/users/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_users_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/users/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/users/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_users_aggregates_query(
        self,
        *,
        body: _schemas.UserAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAggregateQueryResponse:
        """Query for user aggregates

        POST /api/v2/analytics/users/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/users/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_users_details_jobs(
        self,
        *,
        body: _schemas.AsyncUserDetailsQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for user details asynchronously

        POST /api/v2/analytics/users/details/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-details-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/users/details/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_users_details_jobs_availability(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataAvailabilityResponse:
        """Lookup the datalake availability date and time

        GET /api/v2/analytics/users/details/jobs/availability
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs-availability
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/users/details/jobs/availability',
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_users_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for user details

        GET /api/v2/analytics/users/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/users/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_users_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request

        DELETE /api/v2/analytics/users/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-users-details-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/users/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_users_details_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsUserDetailsAsyncQueryResponse:
        """Fetch a page of results for an async query

        GET /api/v2/analytics/users/details/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Query params: cursor, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-users-details-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/users/details/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_users_details_query(
        self,
        *,
        body: _schemas.UserDetailsQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsUserDetailsQueryResponse:
        """Query for user details

        POST /api/v2/analytics/users/details/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-details-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/users/details/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_users_observations_query(
        self,
        *,
        body: _schemas.UserObservationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserObservationQueryResponse:
        """Query for user observations

        POST /api/v2/analytics/users/observations/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:userObservation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-users-observations-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/users/observations/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['AnalyticsApi', 'AsyncAnalyticsApi']
