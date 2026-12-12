"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Workforce Management (workforce-management) — 397 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class WorkforceManagementApi:
    """Synchronous Workforce Management API (397 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_workforcemanagement_adherence(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.UserScheduleAdherence]:
        """Get a list of UserScheduleAdherence records for the requested users

        GET /api/v2/workforcemanagement/adherence
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:realtimeAdherence:view
        Query params: userId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/adherence',
            query=query,
            query_collection_formats={'userId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_adherence_adjustments(
        self,
        *,
        body: _schemas.AddAdherenceAdjustmentAgentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CurrentAgentAdherenceAdjustment:
        """Submit an adherence adjustment for the current user

        POST /api/v2/workforcemanagement/adherence/adjustments
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentAdherenceAdjustments:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-adjustments
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/adherence/adjustments',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_adherence_adjustments_query(
        self,
        *,
        body: _schemas.AgentQueryAdherenceAdjustmentsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CurrentAgentCursorAdherenceAdjustmentsListing:
        """Query adherence adjustments for the current user

        POST /api/v2/workforcemanagement/adherence/adjustments/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAdherenceAdjustments:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-adjustments-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/adherence/adjustments/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_adherence_adjustment(
        self,
        *,
        adjustment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CurrentAgentAdherenceAdjustment:
        """Get an adherence adjustment for the current user

        GET /api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAdherenceAdjustments:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-adjustments--adjustmentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}',
            path_params={'adjustmentId': adjustment_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_adherence_adjustment(
        self,
        *,
        adjustment_id: str,
        body: _schemas.UpdateAdherenceAdjustmentAgentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CurrentAgentAdherenceAdjustment:
        """Update an adherence adjustment for the current user

        PATCH /api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentAdherenceAdjustments:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-adherence-adjustments--adjustmentId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}',
            path_params={'adjustmentId': adjustment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_adherence_adjustment(
        self,
        *,
        adjustment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an adherence adjustment for the current user

        DELETE /api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentAdherenceAdjustments:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-adherence-adjustments--adjustmentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}',
            path_params={'adjustmentId': adjustment_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_adherence_explanations(
        self,
        *,
        body: _schemas.AddAdherenceExplanationAgentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceExplanationAsyncResponse:
        """Submit an adherence explanation for the current user

        POST /api/v2/workforcemanagement/adherence/explanations
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentAdherenceExplanation:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-explanations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/adherence/explanations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_adherence_explanations_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceExplanationJob:
        """Query the status of an adherence explanation operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/adherence/explanations/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-explanations-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/adherence/explanations/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_adherence_explanations_query(
        self,
        *,
        body: _schemas.AgentQueryAdherenceExplanationsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryAdherenceExplanationsResponse:
        """Query adherence explanations for the current user

        POST /api/v2/workforcemanagement/adherence/explanations/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAdherenceExplanation:submit
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-explanations-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/adherence/explanations/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_adherence_explanation(
        self,
        *,
        explanation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceExplanationResponse:
        """Get an adherence explanation for the current user

        GET /api/v2/workforcemanagement/adherence/explanations/{explanationId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAdherenceExplanation:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-explanations--explanationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/adherence/explanations/{explanationId}',
            path_params={'explanationId': explanation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_adherence_historical_bulk(
        self,
        *,
        body: _schemas.WfmHistoricalAdherenceBulkQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalAdherenceBulkResponse:
        """Request a historical adherence report in bulk

        POST /api/v2/workforcemanagement/adherence/historical/bulk
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:historicalAdherence:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-historical-bulk
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/adherence/historical/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_adherence_historical_bulk_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalAdherenceBulkResponse:
        """Request to fetch the status of the historical adherence bulk job. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/adherence/historical/bulk/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-historical-bulk-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/adherence/historical/bulk/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_adherence_historical_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalAdherenceResponse:
        """Query the status of a historical adherence request operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/adherence/historical/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:historicalAdherence:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-historical-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/adherence/historical/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agents(
        self,
        *,
        body: _schemas.MoveAgentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MoveAgentsResponse:
        """Move agents in and out of management unit

        POST /api/v2/workforcemanagement/agents
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agents_integrations_hris_query(
        self,
        *,
        body: _schemas.QueryAgentsIntegrationsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentsIntegrationsListing:
        """Query integrations for agents

        POST /api/v2/workforcemanagement/agents/integrations/hris/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-integrations-hris-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/integrations/hris/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agents_me_adherence_historical_jobs(
        self,
        *,
        body: _schemas.WfmHistoricalAdherenceQueryForAgent | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmAgentHistoricalAdherenceResponse:
        """Request an agent historical adherence report

        POST /api/v2/workforcemanagement/agents/me/adherence/historical/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentHistoricalAdherence:view, wfm:agentHistoricalAdherenceConformance:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-me-adherence-historical-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/me/adherence/historical/jobs',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_agents_me_adherence_historical_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmAgentHistoricalAdherenceResponse:
        """Request to fetch the status of the agent adherence job. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/agents/me/adherence/historical/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents-me-adherence-historical-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/agents/me/adherence/historical/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_agents_me_managementunit(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentManagementUnitReference:
        """Get the management unit to which the currently logged in agent belongs

        GET /api/v2/workforcemanagement/agents/me/managementunit
        OAuth Scopes: coaching, workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:planningGroup:add, wfm:planningGroup:delete, wfm:planningGroup:edit, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:serviceGoalTemplate:add, wfm:serviceGoalTemplate:delete, wfm:serviceGoalTemplate:edit, wfm:serviceGoalTemplate:view, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:timeOffLimit:add, wfm:timeOffLimit:delete, wfm:timeOffLimit:edit, wfm:timeOffLimit:view, wfm:timeOffPlan:add, wfm:timeOffPlan:delete, wfm:timeOffPlan:edit, wfm:timeOffPlan:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents-me-managementunit
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/agents/me/managementunit',
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agents_me_possibleworkshifts(
        self,
        *,
        body: _schemas.AgentPossibleWorkShiftsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentPossibleWorkShiftsResponse:
        """Get agent possible work shifts for requested time frame

        POST /api/v2/workforcemanagement/agents/me/possibleworkshifts
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentPossibleWorkShifts:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-me-possibleworkshifts
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/me/possibleworkshifts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agents_opportunities_enrollments_bulk_add(
        self,
        *,
        body: _schemas.AgentBulkAddOpportunityEnrollmentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentBulkAddOpportunityEnrollmentsResponse:
        """Bulk add enrollments to opportunities for the authenticated agent

        POST /api/v2/workforcemanagement/agents/opportunities/enrollments/bulk/add
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentOpportunitiesEnrollments:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-opportunities-enrollments-bulk-add
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/opportunities/enrollments/bulk/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agents_opportunities_enrollments_bulk_statuses_update(
        self,
        *,
        body: _schemas.AgentBulkStatusUpdateOpportunityEnrollmentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentBulkStatusUpdateOpportunityEnrollmentsResponse:
        """Bulk update enrollment status for the authenticated agent

        POST /api/v2/workforcemanagement/agents/opportunities/enrollments/bulk/statuses/update
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentOpportunitiesEnrollmentsStatuses:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-opportunities-enrollments-bulk-statuses-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/opportunities/enrollments/bulk/statuses/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agents_opportunities_query(
        self,
        *,
        body: _schemas.QueryOpportunitiesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentQueryOpportunitiesResponse:
        """Query opportunities for the authenticated agent

        POST /api/v2/workforcemanagement/agents/opportunities/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentOpportunitiesQuery:view
        Query params: expand, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-opportunities-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/opportunities/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agent_adherence_adjustments(
        self,
        *,
        agent_id: str,
        body: _schemas.AddAdherenceAdjustmentAdminRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustment:
        """Submit an adherence adjustment on behalf of the requested agent

        POST /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustments:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--adherence-adjustments
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agent_adherence_adjustments_query(
        self,
        *,
        agent_id: str,
        body: _schemas.AgentQueryAdherenceAdjustmentsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorAdherenceAdjustmentsListing:
        """Query adherence adjustments for the requested agent

        POST /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--adherence-adjustments-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/query',
            path_params={'agentId': agent_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_agent_adherence_adjustment(
        self,
        *,
        agent_id: str,
        adjustment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustment:
        """Get an adherence adjustment for the requested agent

        GET /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents--agentId--adherence-adjustments--adjustmentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}',
            path_params={'agentId': agent_id, 'adjustmentId': adjustment_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_agent_adherence_adjustment(
        self,
        *,
        agent_id: str,
        adjustment_id: str,
        body: _schemas.UpdateAdherenceAdjustmentAdminRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustment:
        """Update an adherence adjustment for the requested agent

        PATCH /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustments:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-agents--agentId--adherence-adjustments--adjustmentId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}',
            path_params={'agentId': agent_id, 'adjustmentId': adjustment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_agent_adherence_adjustment(
        self,
        *,
        agent_id: str,
        adjustment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an adherence adjustment for the requested agent

        DELETE /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustments:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-agents--agentId--adherence-adjustments--adjustmentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}',
            path_params={'agentId': agent_id, 'adjustmentId': adjustment_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agent_adherence_explanations(
        self,
        *,
        agent_id: str,
        body: _schemas.AddAdherenceExplanationAdminRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceExplanationAsyncResponse:
        """Add an adherence explanation for the requested user

        POST /api/v2/workforcemanagement/agents/{agentId}/adherence/explanations
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceExplanation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--adherence-explanations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/explanations',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agent_adherence_explanations_query(
        self,
        *,
        agent_id: str,
        body: _schemas.AgentQueryAdherenceExplanationsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentQueryAdherenceExplanationsResponse:
        """Query adherence explanations for the given agent across a specified range

        POST /api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceExplanation:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--adherence-explanations-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/query',
            path_params={'agentId': agent_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_agent_adherence_explanation(
        self,
        *,
        agent_id: str,
        explanation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceExplanationResponse:
        """Get an adherence explanation

        GET /api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/{explanationId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceExplanation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents--agentId--adherence-explanations--explanationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/{explanationId}',
            path_params={'agentId': agent_id, 'explanationId': explanation_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_agent_adherence_explanation(
        self,
        *,
        agent_id: str,
        explanation_id: str,
        body: _schemas.UpdateAdherenceExplanationStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceExplanationAsyncResponse:
        """Update an adherence explanation

        PATCH /api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/{explanationId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceExplanation:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-agents--agentId--adherence-explanations--explanationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/{explanationId}',
            path_params={'agentId': agent_id, 'explanationId': explanation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_workforcemanagement_agent_integrations_hris(
        self,
        *,
        agent_id: str,
        body: _schemas.AgentIntegrationsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentIntegrationsResponse:
        """Update integrations for agent

        PUT /api/v2/workforcemanagement/agents/{agentId}/integrations/hris
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-workforcemanagement-agents--agentId--integrations-hris
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/workforcemanagement/agents/{agentId}/integrations/hris',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_agent_managementunit(
        self,
        *,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentManagementUnitReference:
        """Get the management unit to which the agent belongs

        GET /api/v2/workforcemanagement/agents/{agentId}/managementunit
        OAuth Scopes: coaching, learning, workforce-management, workforce-management:readonly
        Permissions (ANY): coaching:appointment:add, coaching:appointment:edit, learning:assignment:add, learning:assignment:reschedule, wfm:agent:view, wfm:publishedSchedule:view, wfm:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents--agentId--managementunit
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/agents/{agentId}/managementunit',
            path_params={'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_agent_unavailabletimes(
        self,
        *,
        agent_id: str,
        body: _schemas.UpdateUnavailableTimesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkUpdateAgentUnavailableTimesResponse:
        """Update unavailable times for the requested agent

        PATCH /api/v2/workforcemanagement/agents/{agentId}/unavailabletimes
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:unavailableTimes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-agents--agentId--unavailabletimes
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/agents/{agentId}/unavailabletimes',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agent_unavailabletimes_query(
        self,
        *,
        agent_id: str,
        body: _schemas.QueryAgentUnavailableTimesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnavailableTimeListing:
        """Get agent unavailable times

        POST /api/v2/workforcemanagement/agents/{agentId}/unavailabletimes/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:unavailableTimes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--unavailabletimes-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/{agentId}/unavailabletimes/query',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agentschedules_managementunits_mine(
        self,
        *,
        body: _schemas.AgentMuScheduleQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentMuQueryResponse:
        """Fetch agent schedules for the logged in user's management unit

        POST /api/v2/workforcemanagement/agentschedules/managementunits/mine
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentManagementUnitSchedule:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agentschedules-managementunits-mine
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agentschedules/managementunits/mine',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_agentschedules_mine(
        self,
        *,
        body: _schemas.BuGetCurrentAgentScheduleRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuCurrentAgentScheduleSearchResponse:
        """Get published schedule for the current user

        POST /api/v2/workforcemanagement/agentschedules/mine
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSchedule:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agentschedules-mine
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agentschedules/mine',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_alternativeshifts_offers_jobs(
        self,
        *,
        body: _schemas.AlternativeShiftOffersRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftAsyncResponse:
        """Request a list of alternative shift offers for a given schedule

        POST /api/v2/workforcemanagement/alternativeshifts/offers/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-alternativeshifts-offers-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/alternativeshifts/offers/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_alternativeshifts_offers_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftJobResponse:
        """Query the status of an alternative shift offers operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/alternativeshifts/offers/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-offers-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/offers/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_alternativeshifts_offers_search_jobs(
        self,
        *,
        body: _schemas.AlternativeShiftSearchOffersRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftAsyncResponse:
        """Request a search of alternative shift offers for a given shift

        POST /api/v2/workforcemanagement/alternativeshifts/offers/search/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-alternativeshifts-offers-search-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/alternativeshifts/offers/search/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_alternativeshifts_offers_search_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftJobResponse:
        """Query the status of an alternative shift search offers operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/alternativeshifts/offers/search/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-offers-search-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/offers/search/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_alternativeshifts_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftBuSettingsResponse:
        """Get alternative shifts settings from the current logged in agent’s business unit

        GET /api/v2/workforcemanagement/alternativeshifts/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/settings',
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_alternativeshifts_trades(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ListAlternativeShiftTradesResponse:
        """Get a list of my alternative shifts trades

        GET /api/v2/workforcemanagement/alternativeshifts/trades
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-trades
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/trades',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_alternativeshifts_trades(
        self,
        *,
        body: _schemas.CreateAlternativeShiftTradeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftTradeResponse:
        """Create my alternative shift trade using an existing offer's jobId

        POST /api/v2/workforcemanagement/alternativeshifts/trades
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-alternativeshifts-trades
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/alternativeshifts/trades',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_alternativeshifts_trades_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftJobResponse:
        """Query the status of an alternative shift trades operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/alternativeshifts/trades/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-trades-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/trades/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_alternativeshifts_trades_state_jobs(
        self,
        *,
        body: _schemas.AdminBulkUpdateAlternativeShiftTradeStateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftAsyncResponse:
        """Bulk update alternative shift trade states

        PATCH /api/v2/workforcemanagement/alternativeshifts/trades/state/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:alternativeShift:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-alternativeshifts-trades-state-jobs
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/alternativeshifts/trades/state/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_alternativeshifts_trades_state_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftJobResponse:
        """Query the status of an alternative shift trade state operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/alternativeshifts/trades/state/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:alternativeShift:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-trades-state-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/trades/state/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_alternativeshifts_trade(
        self,
        *,
        trade_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftTradeResponse:
        """Get my alternative shift trade by trade ID

        GET /api/v2/workforcemanagement/alternativeshifts/trades/{tradeId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-trades--tradeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/trades/{tradeId}',
            path_params={'tradeId': trade_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_alternativeshifts_trade(
        self,
        *,
        trade_id: str,
        body: _schemas.AgentUpdateAlternativeShiftTradeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftTradeResponse:
        """Update my alternative shifts trade by trade ID

        PATCH /api/v2/workforcemanagement/alternativeshifts/trades/{tradeId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-alternativeshifts-trades--tradeId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/alternativeshifts/trades/{tradeId}',
            path_params={'tradeId': trade_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunits(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitListing:
        """Get business units

        GET /api/v2/workforcemanagement/businessunits
        OAuth Scopes: workforce-management, workforce-management:readonly
        Query params: feature, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunits(
        self,
        *,
        body: _schemas.CreateBusinessUnitRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitResponse:
        """Add a new business unit

        POST /api/v2/workforcemanagement/businessunits
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:businessUnit:add
        Query params: includeSchedulingDefaultMessageSeverities
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunits_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitListing:
        """Get business units across divisions

        GET /api/v2/workforcemanagement/businessunits/divisionviews
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:businessUnit:search
        Query params: divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/divisionviews',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitResponse:
        """Get business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}
        OAuth Scopes: coaching, learning, workforce-management, workforce-management:readonly
        Permissions (ANY): coaching:appointment:add, coaching:appointment:edit, learning:assignment:add, learning:assignment:reschedule, wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentShiftTradeRequest:participate, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:planningGroup:add, wfm:planningGroup:delete, wfm:planningGroup:edit, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:serviceGoalTemplate:add, wfm:serviceGoalTemplate:delete, wfm:serviceGoalTemplate:edit, wfm:serviceGoalTemplate:view, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:shrinkage:view, wfm:staffingGroup:add, wfm:staffingGroup:delete, wfm:staffingGroup:edit, wfm:staffingGroup:view, wfm:timeOffLimit:add, wfm:timeOffLimit:delete, wfm:timeOffLimit:edit, wfm:timeOffLimit:view, wfm:timeOffPlan:add, wfm:timeOffPlan:delete, wfm:timeOffPlan:edit, wfm:timeOffPlan:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
        Query params: expand, includeSchedulingDefaultMessageSeverities
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit(
        self,
        *,
        business_unit_id: str,
        body: _schemas.UpdateBusinessUnitRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitResponse:
        """Update business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}
        OAuth Scopes: workforce-management
        Permissions (ALL): wfm:businessUnit:edit
        Query params: includeSchedulingDefaultMessageSeverities
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete business unit

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:businessUnit:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activitycodes(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitActivityCodeListing:
        """Get activity codes

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:planningGroup:add, wfm:planningGroup:delete, wfm:planningGroup:edit, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:serviceGoalTemplate:add, wfm:serviceGoalTemplate:delete, wfm:serviceGoalTemplate:edit, wfm:serviceGoalTemplate:view, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:shrinkage:view, wfm:timeOffLimit:add, wfm:timeOffLimit:delete, wfm:timeOffLimit:edit, wfm:timeOffLimit:view, wfm:timeOffPlan:add, wfm:timeOffPlan:delete, wfm:timeOffPlan:edit, wfm:timeOffPlan:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_activitycodes(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateActivityCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitActivityCode:
        """Create a new activity code

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityCode:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_activitycodes_bulk(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkUpdateActivityCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkUpdateActivityCodeResponse:
        """Update multiple activity codes

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityCodes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes-bulk
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/bulk',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activitycode(
        self,
        *,
        business_unit_id: str,
        activity_code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitActivityCode:
        """Get an activity code

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityCode:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes--activityCodeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}',
            path_params={'businessUnitId': business_unit_id, 'activityCodeId': activity_code_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_activitycode(
        self,
        *,
        business_unit_id: str,
        activity_code_id: str,
        body: _schemas.UpdateActivityCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitActivityCode:
        """Update an activity code

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityCode:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes--activityCodeId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}',
            path_params={'businessUnitId': business_unit_id, 'activityCodeId': activity_code_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_activitycode(
        self,
        *,
        business_unit_id: str,
        activity_code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes an activity code

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityCode:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes--activityCodeId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}',
            path_params={'businessUnitId': business_unit_id, 'activityCodeId': activity_code_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activityplans(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanListing:
        """Get activity plans

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlan:view
        Query params: state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_activityplans(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateActivityPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanResponse:
        """Create an activity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityPlan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activityplans_jobs(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobListing:
        """Gets the latest job for all activity plans in the business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans-jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/jobs',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activityplan(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanResponse:
        """Get an activity plan

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_activityplan(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        body: _schemas.UpdateActivityPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanResponse:
        """Update an activity plan

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityPlan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_activityplan_deletions_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Delete an activity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/deletions/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityPlanDeletionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--deletions-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/deletions/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activityplan_deletions_job(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets an activity plan deletion job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/deletions/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanDeletionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--deletions-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/deletions/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activityplan_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets the latest job for an activity plan in the business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activityplan_occurrences(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanOccurrenceListing:
        """Get all occurrences for an activity plan

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_activityplan_occurrences_deletions_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        body: _schemas.ActivityPlanDeletionOccurrenceIds | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanOccurrencesDeletionJobResponse | _schemas.ActivityPlanJobResponse:
        """Delete occurrences for the activity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/deletions/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityPlanOccurrenceDeletionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences-deletions-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/deletions/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activityplan_occurrences_deletions_job(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets an occurrences deletion job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/deletions/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanOccurrenceDeletionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences-deletions-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/deletions/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activityplan_occurrence(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanOccurrenceResponse:
        """Get a specific occurrence for the activity plan

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_activityplan_occurrence_deletions_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Delete an occurrence for the activity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/deletions/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityPlanOccurrenceDeletionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--deletions-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/deletions/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activityplan_occurrence_deletions_job(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets an occurrence deletion job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/deletions/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanOccurrenceDeletionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--deletions-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/deletions/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_activityplan_occurrence_sessions_deletions_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        body: _schemas.ActivityPlanDeletionSessionIds | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Triggers a job to delete sessions for the activity plan occurrence

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/deletions/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanOccurrenceSessionDeletionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--sessions-deletions-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/deletions/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activityplan_occurrence_sessions_deletions_job(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets an activity plan sessions deletion job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/deletions/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanOccurrenceSessionDeletionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--sessions-deletions-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/deletions/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_activityplan_occurrence_session_users_deletions_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        session_id: str,
        body: _schemas.ActivityPlanDeletionSessionUserIds | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Triggers a job to delete users from a session in the activity plan occurrence

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/{sessionId}/users/deletions/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanOccurrenceSessionUserDeletionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--sessions--sessionId--users-deletions-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/{sessionId}/users/deletions/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id, 'sessionId': session_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activityplan_occurrence_session_users_deletions_job(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        session_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets a session users deletion job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/{sessionId}/users/deletions/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanOccurrenceSessionUserDeletionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--sessions--sessionId--users-deletions-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/{sessionId}/users/deletions/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id, 'sessionId': session_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_activityplan_runs_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanRunJobResponse:
        """Run an activity plan manually

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/runs/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityPlanRunJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--runs-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/runs/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_activityplan_runs_job(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets an activity plan run job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/runs/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanRunJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--runs-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/runs/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_adherence_adjustments_bulk(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsListing:
        """Get adherence adjustments in bulk by ID for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Query params: adjustmentIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-bulk
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'adjustmentIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_adherence_adjustments_bulk(
        self,
        *,
        business_unit_id: str,
        body: _schemas.UpdateAdherenceAdjustmentsBulkRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsListing:
        """Update adherence adjustments in bulk for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustments:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-bulk
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_adherence_adjustments_bulk(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete adherence adjustments in bulk for a business unit

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustments:delete
        Query params: adjustmentIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-bulk
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'adjustmentIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_adherence_adjustments_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuQueryAdherenceAdjustmentsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorAdherenceAdjustmentsListing:
        """Query adherence adjustments for a business unit. Results will be returned using cursor pagination

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_adherence_adjustments_query_jobs(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAdherenceAdjustmentsQueryJobsReferenceListing:
        """Get query job history for the logged in user.

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-query-jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_adherence_adjustments_query_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuQueryAdherenceAdjustmentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAdherenceAdjustmentsQueryJob:
        """Creates an async query job for adherence adjustments in a business unit.

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-query-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_adherence_adjustments_query_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAdherenceAdjustmentsQueryJob:
        """Query the status of an async adherence adjustments query job. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-query-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_adherence_adjustments_reasoncodes(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCodesListing:
        """Get adherence adjustment reason codes for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_adherence_adjustments_reasoncodes(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateAdherenceAdjustmentsReasonCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCode:
        """Create an adherence adjustment reason code for a business unit

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_adherence_adjustments_reasoncodes_bulk(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCodesListing:
        """Get adherence adjustment reason codes in bulk by ID for a business unit. This API can return deleted reason codes.

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:view
        Query params: ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes-bulk
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_adherence_adjustments_reasoncodes_bulk(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateAdherenceAdjustmentsReasonCodesBulkRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCodesListing:
        """Create adherence adjustment reason codes in bulk for a business unit

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes-bulk
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_adherence_adjustments_reasoncodes_bulk(
        self,
        *,
        business_unit_id: str,
        body: _schemas.UpdateAdherenceAdjustmentsReasonCodesBulkRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCodesListing:
        """Update adherence adjustment reason codes in bulk for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes-bulk
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_adherence_adjustments_reasoncodes_bulk(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete adherence adjustment reason codes in bulk for a business unit

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:delete
        Query params: ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes-bulk
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_adherence_adjustments_reasoncode(
        self,
        *,
        business_unit_id: str,
        reason_code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCode:
        """Get an adherence adjustment reason code for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes--reasonCodeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}',
            path_params={'businessUnitId': business_unit_id, 'reasonCodeId': reason_code_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_adherence_adjustments_reasoncode(
        self,
        *,
        business_unit_id: str,
        reason_code_id: str,
        body: _schemas.UpdateAdherenceAdjustmentsReasonCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCode:
        """Update an adherence adjustment reason code for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes--reasonCodeId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}',
            path_params={'businessUnitId': business_unit_id, 'reasonCodeId': reason_code_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_adherence_adjustments_reasoncode(
        self,
        *,
        business_unit_id: str,
        reason_code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an adherence adjustment reason code for a business unit

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes--reasonCodeId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}',
            path_params={'businessUnitId': business_unit_id, 'reasonCodeId': reason_code_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_adherence_adjustments_settings(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAdherenceAdjustmentsSettings:
        """Get adherence adjustments settings for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustmentsSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/settings',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_adherence_adjustments_settings(
        self,
        *,
        business_unit_id: str,
        body: _schemas.UpdateBuAdherenceAdjustmentsSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAdherenceAdjustmentsSettings:
        """Update adherence adjustments settings for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/settings
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/settings',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_adherence_explanations_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuQueryAdherenceExplanationsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuQueryAdherenceExplanationsResponse:
        """Query adherence explanations across an entire business unit for the requested period

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/explanations/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceExplanation:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-explanations-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/explanations/query',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_agentschedules_search(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuSearchAgentSchedulesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncAgentSchedulesSearchResponse:
        """Search published schedules

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/agentschedules/search
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--agentschedules-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/agentschedules/search',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_alternativeshifts_settings(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftBuSettingsResponse:
        """Get alternative shifts settings for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:businessUnit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/settings',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_alternativeshifts_settings(
        self,
        *,
        business_unit_id: str,
        body: _schemas.UpdateAlternativeShiftBuSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftBuSettingsResponse:
        """Update alternative shifts settings for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/settings
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:businessUnit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/settings',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_alternativeshifts_trades_search(
        self,
        *,
        business_unit_id: str,
        body: _schemas.SearchAlternativeShiftTradesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuListAlternativeShiftTradesResponse:
        """List alternative shifts trades for a given management unit or agent

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/search
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:alternativeShift:view
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-trades-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/search',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_alternativeshifts_trades_search_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAlternativeShiftJobResponse:
        """Query the status of an alternative shift search trade operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/search/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:alternativeShift:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-trades-search-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/search/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_alternativeshifts_trade(
        self,
        *,
        business_unit_id: str,
        trade_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftTradeResponse:
        """Get an alternative shifts trade in a business unit for a given trade ID

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/{tradeId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:alternativeShift:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-trades--tradeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/{tradeId}',
            path_params={'businessUnitId': business_unit_id, 'tradeId': trade_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_capacityplanning_longtermrequirements_automaticbestmethod_week_forecast(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LongTermRequirementsResponse:
        """Get the latest long term staffing requirements for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplanning/longtermrequirements/automaticbestmethod/weeks/{weekDateId}/forecasts/{forecastId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:longTermStaffing:view
        Query params: granularity
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplanning-longtermrequirements-automaticbestmethod-weeks--weekDateId--forecasts--forecastId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplanning/longtermrequirements/automaticbestmethod/weeks/{weekDateId}/forecasts/{forecastId}',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_capacityplanning_longtermrequirements_automaticbestmethod_week_forecast_forceregenerate(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LongTermRequirementsResponse:
        """Force regenerate the latest long term staffing requirements for a business unit

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplanning/longtermrequirements/automaticbestmethod/weeks/{weekDateId}/forecasts/{forecastId}/forceregenerate
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:longTermStaffing:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplanning-longtermrequirements-automaticbestmethod-weeks--weekDateId--forecasts--forecastId--forceregenerate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplanning/longtermrequirements/automaticbestmethod/weeks/{weekDateId}/forecasts/{forecastId}/forceregenerate',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_capacityplans(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlansListResponse:
        """Get list of capacity plans for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_capacityplans(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CapacityPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanResponse:
        """Create a new capacity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_capacityplans_bulk_remove(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CapacityPlanDeleteRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete capacity plans in a business unit

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/bulk/remove
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlan:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans-bulk-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/bulk/remove',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_capacityplans_forecast_uploadurls(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CapacityPlanForecastImportUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanForecastImportUploadResponse:
        """Creates signed upload URLs for importing hourly and daily forecasts for a capacity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/forecast/uploadurls
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlanForecast:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans-forecast-uploadurls
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/forecast/uploadurls',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_capacityplan(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanResponse:
        """Get a capacity plan

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_capacityplan(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        body: _schemas.UpdateCapacityPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanResponse:
        """Update a capacity plan configuration

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_capacityplan_copy(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        body: _schemas.CopyCapacityPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanResponse:
        """Copy a capacity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--copy
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/copy',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_capacityplan_forecast(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanForecastInputsResponse:
        """Get a capacity plan's forecast inputs

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/forecast
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlanForecastInputs:view
        Query params: granularity
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--forecast
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/forecast',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_capacityplan_requirement_generate(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanStaffingRequirementResult:
        """Regenerate requirements for capacity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/requirement/generate
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--requirement-generate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/requirement/generate',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_capacityplan_staffinggroupallocations(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanStaffingGroupAllocationsResponse:
        """Get a capacity plan's staffing group allocations

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocations
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlan:view
        Query params: granularity
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffinggroupallocations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocations',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_capacityplan_staffinggroupallocations(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        body: _schemas.CreateCapacityPlanStaffingGroupMetricChangeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanStaffingGroupMetricChangeResponse:
        """Create staffing group allocations for a capacity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocations
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffinggroupallocations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocations',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_capacityplan_staffinggroupallocationshistory(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete staffing group allocations history created for a capacity plan before the given date

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocationshistory
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlan:edit
        Query params: beforeDateId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffinggroupallocationshistory
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocationshistory',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_capacityplan_staffinggroupallocationshistory_query(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        body: _schemas.QueryCapacityPlanStaffingGroupMetricChangeHistory | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanStaffingGroupMetricChangeHistoryListResponse:
        """Query staffing groups allocations history for a capacity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocationshistory/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffinggroupallocationshistory-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocationshistory/query',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_capacityplan_staffingrequirements(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanStaffingRequirementResult:
        """Get a capacity plan's staffing requirements

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffingrequirements
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffingrequirements
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffingrequirements',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_decisionmetrics_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionMetricsUpdateJobResponse:
        """Gets the status of the given job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:decisionMetrics:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--decisionmetrics-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_decisionmetrics_update(
        self,
        *,
        business_unit_id: str,
        body: _schemas.DecisionMetricsUpdateJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionMetricsUpdateJobResponse:
        """Initiates the decision metrics update process

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/update
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:decisionMetrics:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--decisionmetrics-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/update',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_decisionmetrics_update_uploadurl(
        self,
        *,
        business_unit_id: str,
        body: _schemas.UploadUrlRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionMetricsUploadResponse:
        """Creates a signed upload URL for updating decision metrics

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/update/uploadurl
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:decisionMetrics:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--decisionmetrics-update-uploadurl
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/update/uploadurl',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_intraday(
        self,
        *,
        business_unit_id: str,
        body: _schemas.IntradayPlanningGroupRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncIntradayResponse:
        """Get intraday data for the given date for the requested planningGroupIds

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/intraday
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:intraday:view
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--intraday
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/intraday',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_intraday_planninggroups(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmIntradayPlanningGroupListing:
        """Get intraday planning groups for the given date

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/intraday/planninggroups
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:intraday:view
        Query params: date
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--intraday-planninggroups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/intraday/planninggroups',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_mainforecast_continuousforecast_session_export_forecast_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.AggregatedExportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AggregatedSessionExportJobResponse:
        """Create a session export job

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/forecast/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:mainForecastExportForecast:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-forecast-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/forecast/jobs',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_mainforecast_continuousforecast_session_export_forecast_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AggregatedSessionExportJobStatus | _schemas.AggregatedSessionExportJobResponse:
        """Get status of the session export job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/forecast/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:mainForecastExportForecast:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-forecast-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/forecast/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_mainforecast_continuousforecast_session_export_historical_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.AggregatedExportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AggregatedHistoricalExportJobResponse:
        """Create a historical export job

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/historical/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:mainForecastExportHistorical:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-historical-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/historical/jobs',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_mainforecast_continuousforecast_session_export_historical_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AggregatedHistoricalExportJobStatus | _schemas.AggregatedHistoricalExportJobResponse:
        """Get status of the historical export job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/historical/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:mainForecastExportHistorical:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-historical-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/historical/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_mainforecast_continuousforecast_session_export_snapshot_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.AggregatedExportSnapshotJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AggregatedSnapshotExportJobResponse:
        """Create a snapshot export job

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/snapshot/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:mainForecastExportSnapshot:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-snapshot-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/snapshot/jobs',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_mainforecast_continuousforecast_session_export_snapshot_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AggregatedSnapshotExportJobStatus | _schemas.AggregatedSnapshotExportJobResponse:
        """Get status of the snapshot export job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/snapshot/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:mainForecastExportSnapshot:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-snapshot-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/snapshot/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_managementunits(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnitListing:
        """Get all authorized management units in the business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/managementunits
        OAuth Scopes: workforce-management, workforce-management:readonly
        Query params: feature, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--managementunits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/managementunits',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_minimumstaffing_settings(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinimumStaffingResponse:
        """Get minimum staffing settings for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/minimumstaffing/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:minimumStaffingSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--minimumstaffing-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/minimumstaffing/settings',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_minimumstaffing_settings(
        self,
        *,
        business_unit_id: str,
        body: _schemas.MinimumStaffingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinimumStaffingResponse:
        """Update minimum staffing settings for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/minimumstaffing/settings
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:minimumStaffingSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--minimumstaffing-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/minimumstaffing/settings',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_opportunities_bulk_add(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkAddOpportunitiesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkAddOpportunitiesResponse:
        """Bulk add opportunities

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/add
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:opportunities:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-bulk-add
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/add',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_opportunities_bulk_publish(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkOpportunitiesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkPublishOpportunitiesResponse:
        """Bulk publish opportunities

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/publish
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:opportunities:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-bulk-publish
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/publish',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_opportunities_bulk_remove(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkOpportunitiesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkRemoveOpportunitiesResponse:
        """Bulk remove opportunities

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/remove
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:opportunities:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-bulk-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/remove',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_opportunities_bulk_statuses_update(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkOpportunitiesStatusUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkOpportunitiesStatusUpdateResponse:
        """Bulk update opportunities status

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/statuses/update
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:opportunitiesStatuses:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-bulk-statuses-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/statuses/update',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_opportunities_enrollments_bulk_statuses_update(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkOpportunityEnrollmentsStatusUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkUpdateOpportunityEnrollmentsStatusResponse:
        """Bulk update enrollment status

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/enrollments/bulk/statuses/update
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:opportunitiesEnrollmentsStatuses:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-enrollments-bulk-statuses-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/enrollments/bulk/statuses/update',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_opportunities_enrollments_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryOpportunityEnrollmentsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryOpportunityEnrollmentsResponse:
        """Query enrollments

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/enrollments/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:opportunitiesEnrollmentsQuery:view
        Query params: expand, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-enrollments-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/enrollments/query',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_opportunities_externalactivities_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkOpportunitiesExternalActivitiesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryExternalActivityOpportunitiesResponse:
        """Query opportunities by external activity IDs

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/externalactivities/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:opportunitiesExternalActivitiesQuery:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-externalactivities-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/externalactivities/query',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_opportunities_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryOpportunitiesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryOpportunitiesResponse:
        """Query opportunities within the specified date range

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:opportunitiesQuery:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/query',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_opportunity(
        self,
        *,
        business_unit_id: str,
        opportunity_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpportunityResultWithAgentIds:
        """Get opportunity details

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/{opportunityId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:opportunity:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities--opportunityId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/{opportunityId}',
            path_params={'businessUnitId': business_unit_id, 'opportunityId': opportunity_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_opportunity(
        self,
        *,
        business_unit_id: str,
        opportunity_id: str,
        body: _schemas.PatchOpportunityRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpportunityResult:
        """Update the opportunity

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/{opportunityId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:opportunity:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities--opportunityId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/{opportunityId}',
            path_params={'businessUnitId': business_unit_id, 'opportunityId': opportunity_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_planninggroups(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PlanningGroupList:
        """Gets list of planning groups

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view, wfm:intraday:view, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:schedule:view, wfm:shortTermForecast:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_planninggroups(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreatePlanningGroupRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PlanningGroup | _schemas.ServiceGoalTemplate:
        """Adds a new planning group

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups
        OAuth Scopes: workforce-management
        Permissions (ALL): routing:queue:view, wfm:planningGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_planninggroup(
        self,
        *,
        business_unit_id: str,
        planning_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PlanningGroup:
        """Get a planning group

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:planningGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups--planningGroupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}',
            path_params={'businessUnitId': business_unit_id, 'planningGroupId': planning_group_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_planninggroup(
        self,
        *,
        business_unit_id: str,
        planning_group_id: str,
        body: _schemas.UpdatePlanningGroupRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PlanningGroup:
        """Updates the planning group

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}
        OAuth Scopes: workforce-management
        Permissions (ALL): routing:queue:view, wfm:planningGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups--planningGroupId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}',
            path_params={'businessUnitId': business_unit_id, 'planningGroupId': planning_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_planninggroup(
        self,
        *,
        business_unit_id: str,
        planning_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes the planning group

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:planningGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups--planningGroupId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}',
            path_params={'businessUnitId': business_unit_id, 'planningGroupId': planning_group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_schedulebids(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBidListResponse:
        """Get list of schedule bids

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:scheduleBid:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_schedulebids(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateScheduleBid | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBid:
        """Create a new schedule bid

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBid:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_schedulebids_effectiveschedulesets(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryEffectiveScheduleSetsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentsEffectiveScheduleSetResponse:
        """Fetch all the agents with effective schedule set for the given BU

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/effectiveschedulesets
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:scheduleBid:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids-effectiveschedulesets
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/effectiveschedulesets',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_schedulebid(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBid:
        """Get a schedule bid

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:scheduleBid:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_schedulebid(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        body: _schemas.UpdateScheduleBid | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBid:
        """Update a schedule bid

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBid:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_schedulebid(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schedule bid

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBid:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_schedulebid_copy(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        body: _schemas.CopyScheduleBid | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBid:
        """Copy a schedule bid

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBid:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--copy
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/copy',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_schedulebid_groups(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        body: _schemas.ScheduleBidGroupCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBidGroupResponse:
        """Add a bid group in a given schedule bid

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBidGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_schedulebid_groups_summary(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBidGroupSummaryList:
        """Get summary of bid groups that belong to a schedule bid

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/summary
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:scheduleBidGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups-summary
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/summary',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_schedulebid_group(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBidGroupResponse:
        """Get a schedule bid group

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:scheduleBidGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_schedulebid_group(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        body: _schemas.ScheduleBidGroupUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBidGroupResponse:
        """Update a schedule bid group by bid group Id

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBidGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_schedulebid_group(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schedule bid group by bid group Id

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBidGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_schedulebid_group_preferences(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdminAgentScheduleBidPreferenceResponse:
        """Get agents schedule bid preferences for a bid group

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}/preferences
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:scheduleBidGroup:view
        Query params: forceDownloadService, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId--preferences
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}/preferences',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_schedulebid_group_preferences(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        body: _schemas.AgentsBidAssignedScheduleSetOverrideRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdminAgentScheduleBidPreferenceResponse:
        """Overrides the assigned schedule bid for the specified agents

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}/preferences
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBidGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId--preferences
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}/preferences',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_scheduler_settings(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuSchedulerSettingsResponse:
        """Get scheduler settings for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduler/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedulerSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--scheduler-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduler/settings',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_scheduler_settings(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuSchedulerSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuSchedulerSettingsResponse:
        """Update scheduler settings for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduler/settings
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedulerSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--scheduler-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduler/settings',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_scheduling_runs(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuScheduleRunListing:
        """Get the list of scheduling runs

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedule:edit, wfm:schedule:generate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_scheduling_run(
        self,
        *,
        business_unit_id: str,
        run_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuScheduleRun:
        """Get a scheduling run

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedule:edit, wfm:schedule:generate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs--runId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}',
            path_params={'businessUnitId': business_unit_id, 'runId': run_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_scheduling_run(
        self,
        *,
        business_unit_id: str,
        run_id: str,
        body: _schemas.PatchBuScheduleRunRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Mark a schedule run as applied

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs--runId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}',
            path_params={'businessUnitId': business_unit_id, 'runId': run_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_scheduling_run(
        self,
        *,
        business_unit_id: str,
        run_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Cancel a scheduling run

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:generate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs--runId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}',
            path_params={'businessUnitId': business_unit_id, 'runId': run_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_scheduling_run_result(
        self,
        *,
        business_unit_id: str,
        run_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuRescheduleResult:
        """Get the result of a rescheduling operation

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}/result
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedule:edit, wfm:schedule:generate
        Query params: managementUnitIds, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs--runId--result
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}/result',
            path_params={'businessUnitId': business_unit_id, 'runId': run_id},
            query=query,
            query_collection_formats={'managementUnitIds': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_servicegoaltemplates(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServiceGoalTemplateList:
        """Gets list of service goal templates

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:planningGroup:view, wfm:serviceGoalTemplate:view, wfm:shortTermForecast:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_servicegoaltemplates(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateServiceGoalTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServiceGoalTemplate:
        """Adds a new service goal template

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:serviceGoalTemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_servicegoaltemplate(
        self,
        *,
        business_unit_id: str,
        service_goal_template_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServiceGoalTemplate:
        """Get a service goal template

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:serviceGoalTemplate:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates--serviceGoalTemplateId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}',
            path_params={'businessUnitId': business_unit_id, 'serviceGoalTemplateId': service_goal_template_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_servicegoaltemplate(
        self,
        *,
        business_unit_id: str,
        service_goal_template_id: str,
        body: _schemas.UpdateServiceGoalTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServiceGoalTemplate:
        """Updates a service goal template

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:serviceGoalTemplate:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates--serviceGoalTemplateId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}',
            path_params={'businessUnitId': business_unit_id, 'serviceGoalTemplateId': service_goal_template_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_servicegoaltemplate(
        self,
        *,
        business_unit_id: str,
        service_goal_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a service goal template

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:serviceGoalTemplate:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates--serviceGoalTemplateId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}',
            path_params={'businessUnitId': business_unit_id, 'serviceGoalTemplateId': service_goal_template_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_shifttrading_trades_evaluate_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.EvaluateShiftTradeListJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeEvaluateTradesBuJobResponse:
        """Queries and evaluates against shift trade configuration shift trades in a management unit per week

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-evaluate-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_shifttrading_trades_evaluate_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeEvaluateTradesBuJobResponse:
        """View results of the evaluate shift trades in a management unit per week operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-evaluate-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_shifttrading_trades_query_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryShiftTradeListJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeQueryTradesBuJobResponse:
        """Queries shift trades in a management unit per user

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/query/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-query-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/query/jobs',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_shifttrading_trades_query_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeQueryTradesBuJobResponse:
        """View results of the query shift trades in a management unit per user operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/query/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-query-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/query/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_shifttrading_trades_state_bulk_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkUpdateShiftTradeListJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeBulkUpdateTradeStateBuJobResponse:
        """Bulk update multiple trade states. Permits a supervisor to approve or deny multiple trades.

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/state/bulk/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shiftTradeRequest:edit
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-state-bulk-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/state/bulk/jobs',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_shifttrading_trades_state_bulk_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeBulkUpdateTradeStateBuJobResponse:
        """View results of bulk update trades states operation. Only the user who started the operation can query the status.

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/state/bulk/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-state-bulk-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/state/bulk/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_shifttrading_unmatched_search_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.SearchUnmatchedShiftTradeListJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeSearchUnmatchedTradesBuJobResponse:
        """Start an async job to find potential shift trade matches for the current receiving user

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-unmatched-search-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_shifttrading_unmatched_search_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeSearchUnmatchedTradesBuJobResponse:
        """View result of potential shift trade matches for the current user. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-unmatched-search-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_shifttrading_weeks_summary_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryWeekSummaryListJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeQueryWeekSummariesBuJobResponse:
        """Retrieves the summary of shift trades in a matched state per week

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-weeks-summary-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_shifttrading_weeks_summary_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeQueryWeekSummariesBuJobResponse:
        """View results of the retrieve the summary of shift trades in a matched state per week operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-weeks-summary-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_staffinggroups(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaffingGroupListing:
        """Gets a list of staffing groups

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:staffingGroup:view
        Query params: managementUnitId, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_staffinggroups(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateStaffingGroupRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaffingGroupResponse:
        """Creates a new staffing group

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:staffingGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_staffinggroups_planninggroups_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryPlanningGroupToStaffingGroupsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PlanningGroupToStaffingGroupsListing:
        """Gets a list of planning group to staffing groups list association

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/planninggroups/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:staffingGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups-planninggroups-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/planninggroups/query',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_staffinggroups_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryUserStaffingGroupListRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserStaffingGroupListing:
        """Gets staffing group associations for a list of user IDs

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:staffingGroup:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/query',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_staffinggroup(
        self,
        *,
        business_unit_id: str,
        staffing_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaffingGroupResponse:
        """Gets a staffing group

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:staffingGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups--staffingGroupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}',
            path_params={'businessUnitId': business_unit_id, 'staffingGroupId': staffing_group_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_staffinggroup(
        self,
        *,
        business_unit_id: str,
        staffing_group_id: str,
        body: _schemas.UpdateStaffingGroupRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaffingGroupResponse:
        """Updates a staffing group

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:staffingGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups--staffingGroupId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}',
            path_params={'businessUnitId': business_unit_id, 'staffingGroupId': staffing_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_staffinggroup(
        self,
        *,
        business_unit_id: str,
        staffing_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a staffing group

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:staffingGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups--staffingGroupId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}',
            path_params={'businessUnitId': business_unit_id, 'staffingGroupId': staffing_group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_timeofflimits(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitListing:
        """Gets a list of time-off limit objects

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view, wfm:timeOffPlan:view
        Query params: managementUnitId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_timeofflimits(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuCreateTimeOffLimitRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitResponse:
        """Creates a new time-off limit object

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_timeofflimits_values_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryTimeOffLimitValuesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitValuesResponse:
        """Retrieves time-off limit related values based on a given set of filters. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/query instead

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/values/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits-values-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/values/query',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_timeofflimit(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitResponse:
        """Gets a time-off limit object

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_timeofflimit(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a time-off limit object

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_timeofflimit_granularityconversion(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.BuConvertTimeOffLimitGranularityJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuConvertTimeOffLimitGranularityJobResponse:
        """Converts existing time-off limit to another granularity.

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:convertGranularity
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--granularityconversion
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_timeofflimit_granularityconversion_jobs(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuConvertTimeOffGranularityLimitJobListing:
        """Query the list of convert time-off limit granularity job operation.

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:convertGranularity
        Query params: statuses
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--granularityconversion-jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion/jobs',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_timeofflimit_granularityconversion_job(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuConvertTimeOffLimitGranularityJobResponse:
        """Query the convert time-off limit granularity job operation. Only the user who started the operation can query the status.

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:convertGranularity
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--granularityconversion-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def put_workforcemanagement_businessunit_timeofflimit_values(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.BuSetTimeOffLimitValuesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitResponse:
        """Sets daily values for a date range of time-off limit object

        PUT /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--values
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_timeofflimit_values_import(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.BuImportTimeOffLimitValuesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitResponse:
        """Starts importing the uploaded time-off limit values

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/import
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--values-import
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/import',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_timeofflimit_values_import_uploadurl(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.BuTimeOffLimitValuesImportUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuImportTimeOffLimitValuesUploadResponse:
        """Creates a signed upload URL for importing values into time-off limit

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/import/uploadurl
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--values-import-uploadurl
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/import/uploadurl',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_timeofflimit_values_query(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.QueryTimeOffLimitValuesForGranularityRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitValuesForGranularityResponse:
        """Retrieves time-off limit related values based on a given set of filters.

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--values-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/query',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_timeoffplans(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffPlanListing:
        """Gets a list of time-off plans

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffPlan:view
        Query params: managementUnitId, forceDownloadService, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_timeoffplans(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuCreateTimeOffPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffPlanResponse:
        """Creates a new time-off plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffPlan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_timeoffplan(
        self,
        *,
        business_unit_id: str,
        time_off_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffPlanResponse:
        """Gets a time-off plan

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans--timeOffPlanId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}',
            path_params={'businessUnitId': business_unit_id, 'timeOffPlanId': time_off_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_timeoffplan(
        self,
        *,
        business_unit_id: str,
        time_off_plan_id: str,
        body: _schemas.BuUpdateTimeOffPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffPlanResponse:
        """Updates a time-off plan

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffPlan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans--timeOffPlanId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}',
            path_params={'businessUnitId': business_unit_id, 'timeOffPlanId': time_off_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_timeoffplan(
        self,
        *,
        business_unit_id: str,
        time_off_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a time-off plan

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffPlan:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans--timeOffPlanId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}',
            path_params={'businessUnitId': business_unit_id, 'timeOffPlanId': time_off_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_unavailabletimes_schedules_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryAgentScheduleUnavailableTimesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryAgentScheduleUnavailableTimesResponse:
        """Get agent schedule generation unavailable times

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/unavailabletimes/schedules/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:unavailableTimes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--unavailabletimes-schedules-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/unavailabletimes/schedules/query',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_unavailabletimes_settings_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryAvailabilityManagementUnitsSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryAvailabilityManagementUnitsSettingsResponse:
        """Query availability management units settings

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/unavailabletimes/settings/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:managementUnit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--unavailabletimes-settings-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/unavailabletimes/settings/query',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_users(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuUserListing:
        """Get users in the business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/users
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view
        Query params: managementUnitIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/users',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'managementUnitIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_shorttermforecasts(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuShortTermForecastListing:
        """Get short term forecasts

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedule:generate, wfm:shortTermForecast:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_shorttermforecasts_generate(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        body: _schemas.GenerateBuForecastRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncForecastOperationResult:
        """Generate a short term forecast

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/generate
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shortTermForecast:add
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts-generate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/generate',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_shorttermforecasts_import(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        body: _schemas.WfmProcessUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportForecastResponse:
        """Starts importing the uploaded short term forecast

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/import
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shortTermForecast:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts-import
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/import',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_shorttermforecasts_import_uploadurl(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        body: _schemas.UploadUrlRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportForecastUploadResponse:
        """Creates a signed upload URL for importing a short term forecast

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/import/uploadurl
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shortTermForecast:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts-import-uploadurl
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/import/uploadurl',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_shorttermforecast(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuShortTermForecast:
        """Get a short term forecast

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shortTermForecast:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_week_shorttermforecast(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a short term forecast

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shortTermForecast:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_shorttermforecast_copy(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        body: _schemas.CopyBuForecastRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncForecastOperationResult:
        """Copy a short term forecast

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shortTermForecast:add
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--copy
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/copy',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_shorttermforecast_data(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuForecastResultResponse:
        """Get the result of a short term forecast calculation

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/data
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shortTermForecast:view
        Query params: weekNumber, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--data
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/data',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_shorttermforecast_generationresults(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuForecastGenerationResult:
        """Gets the forecast generation results

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/generationresults
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shortTermForecast:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--generationresults
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/generationresults',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_shorttermforecast_longtermforecastdata(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LongTermForecastResultResponse:
        """Get the result of a long term forecast calculation

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/longtermforecastdata
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shortTermForecast:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--longtermforecastdata
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/longtermforecastdata',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_shorttermforecast_planninggroups(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ForecastPlanningGroupsResponse:
        """Gets the forecast planning group snapshot

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/planninggroups
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view, wfm:shortTermForecast:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--planninggroups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/planninggroups',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_shorttermforecast_staffingrequirement(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuForecastStaffingRequirementsResultResponse:
        """Get the staffing requirement by planning group for a forecast

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/staffingrequirement
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:staffingRequirement:view
        Query params: weekNumbers, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--staffingrequirement
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/staffingrequirement',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            query=query,
            query_collection_formats={'weekNumbers': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_schedules(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuScheduleListing:
        """Get the list of week schedules for the specified week

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: earliestWeekDate, latestWeekDate, includeOnlyPublished, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_schedules(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        body: _schemas.BuCreateBlankScheduleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuScheduleMetadata:
        """Create a blank schedule

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_schedules_generate(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        body: _schemas.BuGenerateScheduleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncScheduleRunResponse:
        """Generate a schedule

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/generate
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:generate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules-generate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/generate',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_schedules_import(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        body: _schemas.WfmProcessUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleUploadProcessingResponse:
        """Starts processing a schedule import

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/import
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules-import
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/import',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_schedules_import_uploadurl(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        body: _schemas.UploadUrlRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportScheduleUploadResponse:
        """Creates a signed upload URL for importing a schedule

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/import/uploadurl
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules-import-uploadurl
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/import/uploadurl',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_schedule(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuScheduleMetadata:
        """Get the metadata for the schedule, describing which management units and agents are in the scheduleSchedule data can then be loaded with the query route

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_week_schedule(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncScheduleResponse | None:
        """Delete a schedule

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_schedule_agentschedules_query(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.BuQueryAgentSchedulesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncAgentSchedulesQueryResponse:
        """Loads agent schedule data from the schedule. Used in combination with the metadata route

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/agentschedules/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--agentschedules-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/agentschedules/query',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_schedule_copy(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.BuCopyScheduleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncScheduleResponse:
        """Copy a schedule

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--copy
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/copy',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_schedule_generationresults(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleGenerationResult:
        """Get the generation results for a generated schedule

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/generationresults
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--generationresults
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/generationresults',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_schedule_headcountforecast(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuHeadcountForecastResponse:
        """Get the headcount forecast by planning group for the schedule

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/headcountforecast
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: forceDownload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--headcountforecast
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/headcountforecast',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_schedule_history_agent(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAgentScheduleHistoryResponse:
        """Loads agent's schedule history.

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/history/agents/{agentId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--history-agents--agentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/history/agents/{agentId}',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id, 'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_schedule_performancepredictions(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformancePredictionResponse:
        """Get the performance prediction for the associated schedule

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--performancepredictions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_schedule_performancepredictions_recalculations(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.WfmProcessUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformancePredictionRecalculationResponse:
        """Request a daily recalculation of the performance prediction for the associated schedule

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--performancepredictions-recalculations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_schedule_performancepredictions_recalculations_uploadurl(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.UploadUrlRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformancePredictionRecalculationUploadResponse:
        """Upload daily activity changes to be able to request a performance prediction recalculation

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations/uploadurl
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--performancepredictions-recalculations-uploadurl
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations/uploadurl',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_week_schedule_performancepredictions_recalculation(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        recalculation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformancePredictionRecalculationResponse:
        """Get recalculated performance prediction result

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations/{recalculationId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--performancepredictions-recalculations--recalculationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations/{recalculationId}',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id, 'recalculationId': recalculation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_schedule_reschedule(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.BuRescheduleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncScheduleRunResponse:
        """Start a rescheduling run

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/reschedule
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:generate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--reschedule
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/reschedule',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_schedule_update(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.ProcessScheduleUpdateUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncScheduleResponse:
        """Starts processing a schedule update

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/update
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/update',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_week_schedule_update_uploadurl(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.UploadUrlRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdateScheduleUploadResponse:
        """Creates a signed upload URL for updating a schedule

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/update/uploadurl
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--update-uploadurl
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/update/uploadurl',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_workplanbids(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidListResponse:
        """Get list of work plan bids

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanBid:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_workplanbids(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateWorkPlanBid | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBid:
        """Create a new work plan bid

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBid:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_workplanbid(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBid:
        """Get a work plan bid

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanBid:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_workplanbid(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        body: _schemas.UpdateWorkPlanBid | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBid:
        """Update work plan bid

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBid:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_workplanbid(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a work plan bid

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBid:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_workplanbid_copy(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        body: _schemas.CopyWorkPlanBid | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBid:
        """Copy a work plan bid

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBid:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--copy
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/copy',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_businessunit_workplanbid_groups(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        body: _schemas.WorkPlanBidGroupCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidGroupResponse:
        """Add a bid group in a given work plan bid

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBidGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_workplanbid_groups_summary(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidGroupSummaryList:
        """Get summary of bid groups that belong to a work plan bid

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/summary
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanBidGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups-summary
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/summary',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_workplanbid_group(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidGroupResponse:
        """Get a bid group by bid group Id

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanBidGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_workplanbid_group(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        body: _schemas.WorkPlanBidGroupUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidGroupResponse:
        """Update a bid group by bid group Id

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBidGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_businessunit_workplanbid_group(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a bid group by bid group Id

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBidGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_businessunit_workplanbid_group_preferences(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdminAgentWorkPlanPreferenceResponse:
        """Gets the work plan preferences of all the agents in the work plan bid group

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}/preferences
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanBidGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId--preferences
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}/preferences',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_businessunit_workplanbid_group_preferences(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        body: _schemas.AgentsBidAssignedWorkPlanOverrideRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdminAgentWorkPlanPreferenceResponse:
        """Overrides the assigned work plan for the specified agents

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}/preferences
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBidGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId--preferences
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}/preferences',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_calendar_data_ics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Get ics formatted calendar based on shareable link

        GET /api/v2/workforcemanagement/calendar/data/ics
        Query params: calendarId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-calendar-data-ics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/calendar/data/ics',
            query=query,
            accept='text/calendar',
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_calendar_url_ics(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CalendarUrlResponse:
        """Get existing calendar link for the current user

        GET /api/v2/workforcemanagement/calendar/url/ics
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:agentSchedule:sync, wfm:agentSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-calendar-url-ics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/calendar/url/ics',
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_calendar_url_ics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CalendarUrlResponse:
        """Create a newly generated calendar link for the current user; if the current user has previously generated one, the generated link will be returned

        POST /api/v2/workforcemanagement/calendar/url/ics
        OAuth Scopes: workforce-management
        Permissions (ALL): wfm:agentSchedule:sync, wfm:agentSchedule:view
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-calendar-url-ics
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/calendar/url/ics',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_calendar_url_ics(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Disable generated calendar link for the current user

        DELETE /api/v2/workforcemanagement/calendar/url/ics
        OAuth Scopes: workforce-management
        Permissions (ALL): wfm:agentSchedule:sync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-calendar-url-ics
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/calendar/url/ics',
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_historicaldata_bulk_remove_jobs(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoricalImportOverallDeleteStatusResponse:
        """Retrieves all delete job status for historical data

        GET /api/v2/workforcemanagement/historicaldata/bulk/remove/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-historicaldata-bulk-remove-jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/historicaldata/bulk/remove/jobs',
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_historicaldata_bulk_remove_jobs(
        self,
        *,
        body: _schemas.HistoricalImportDeleteFilesJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoricalImportDeleteFilesJobResponse:
        """Delete the list of the historical data import entries

        POST /api/v2/workforcemanagement/historicaldata/bulk/remove/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-historicaldata-bulk-remove-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/historicaldata/bulk/remove/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_historicaldata_bulk_remove_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoricalImportDeleteFilesJobResponse:
        """Retrieves delete job status for historical data imports associated with the job id

        GET /api/v2/workforcemanagement/historicaldata/bulk/remove/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-historicaldata-bulk-remove-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/historicaldata/bulk/remove/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_historicaldata_importstatus(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoricalImportStatusListing:
        """Retrieves status of the historical data imports of the organization

        GET /api/v2/workforcemanagement/historicaldata/importstatus
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-historicaldata-importstatus
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/historicaldata/importstatus',
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_historicaldata_importstatus_job_id(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoricalImportStatusJobResponse:
        """Retrieves status of the historical data imports associated with job id

        GET /api/v2/workforcemanagement/historicaldata/importstatus/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-historicaldata-importstatus--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/historicaldata/importstatus/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_historicaldata_validate(
        self,
        *,
        body: _schemas.ValidationServiceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ValidationServiceAsyncResponse:
        """Trigger validation process for historical import

        POST /api/v2/workforcemanagement/historicaldata/validate
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-historicaldata-validate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/historicaldata/validate',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_integrations_hris(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmIntegrationListing:
        """Get integrations

        GET /api/v2/workforcemanagement/integrations/hris
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-integrations-hris
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/integrations/hris',
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_integrations_hris_timeofftypes_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HrisTimeOffTypesJobResponse:
        """Query the results of time off types job

        GET /api/v2/workforcemanagement/integrations/hris/timeofftypes/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-integrations-hris-timeofftypes-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/integrations/hris/timeofftypes/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_integrations_hri_timeofftypes_jobs(
        self,
        *,
        hris_integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HrisTimeOffTypesResponse:
        """Get list of time off types configured in integration

        POST /api/v2/workforcemanagement/integrations/hris/{hrisIntegrationId}/timeofftypes/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-integrations-hris--hrisIntegrationId--timeofftypes-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/integrations/hris/{hrisIntegrationId}/timeofftypes/jobs',
            path_params={'hrisIntegrationId': hris_integration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunits(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnitListing:
        """Get management units

        GET /api/v2/workforcemanagement/managementunits
        OAuth Scopes: workforce-management, workforce-management:readonly
        Query params: pageSize, pageNumber, expand, feature, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunits(
        self,
        *,
        body: _schemas.CreateManagementUnitApiRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnit:
        """Add a management unit

        POST /api/v2/workforcemanagement/managementunits
        OAuth Scopes: workforce-management
        Permissions (ALL): wfm:managementUnit:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunits_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnitListing:
        """Get management units across divisions

        GET /api/v2/workforcemanagement/managementunits/divisionviews
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:managementUnit:search
        Query params: divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/divisionviews',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit(
        self,
        *,
        management_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnit:
        """Get management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentShiftTradeRequest:participate, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:planningGroup:add, wfm:planningGroup:delete, wfm:planningGroup:edit, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:serviceGoalTemplate:add, wfm:serviceGoalTemplate:delete, wfm:serviceGoalTemplate:edit, wfm:serviceGoalTemplate:view, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:shrinkage:view, wfm:staffingGroup:add, wfm:staffingGroup:delete, wfm:staffingGroup:edit, wfm:staffingGroup:view, wfm:timeOffLimit:add, wfm:timeOffLimit:delete, wfm:timeOffLimit:edit, wfm:timeOffLimit:view, wfm:timeOffPlan:add, wfm:timeOffPlan:delete, wfm:timeOffPlan:edit, wfm:timeOffPlan:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_managementunit(
        self,
        *,
        management_unit_id: str,
        body: _schemas.UpdateManagementUnitRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnit:
        """Update the requested management unit

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:managementUnit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_managementunit(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete management unit

        DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:managementUnit:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_activitycodes(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityCodeContainer:
        """Deprecated: Instead use /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes. Get the list of activity codes

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/activitycodes
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:shrinkage:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--activitycodes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/activitycodes',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_adherence(
        self,
        *,
        management_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserScheduleAdherenceListing:
        """Get a list of user schedule adherence records for the requested management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/adherence
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:realtimeAdherence:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--adherence
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/adherence',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_managementunit_agents(
        self,
        *,
        management_unit_id: str,
        body: _schemas.UpdateMuAgentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update agent configurations

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--agents
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_managementunit_agents_workplans_bulk(
        self,
        *,
        management_unit_id: str,
        body: _schemas.UpdateMuAgentWorkPlansBatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdateMuAgentWorkPlansBatchResponse:
        """Updates agent work plan configuration

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/workplans/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--agents-workplans-bulk
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/workplans/bulk',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_agents_workplans_query(
        self,
        *,
        management_unit_id: str,
        body: _schemas.GetAgentsWorkPlansRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentsWorkPlansResponse:
        """Get agents work plans configuration

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/workplans/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlan:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--agents-workplans-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/workplans/query',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_agent(
        self,
        *,
        management_unit_id: str,
        agent_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmAgent:
        """Get data for agent in the management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/{agentId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view
        Query params: excludeCapabilities, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--agents--agentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/{agentId}',
            path_params={'managementUnitId': management_unit_id, 'agentId': agent_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_agent_shifttrades(
        self,
        *,
        management_unit_id: str,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeListResponse:
        """Gets all the shift trades for a given agent

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/{agentId}/shifttrades
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--agents--agentId--shifttrades
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/{agentId}/shifttrades',
            path_params={'managementUnitId': management_unit_id, 'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_agentschedules_search(
        self,
        *,
        management_unit_id: str,
        body: _schemas.BuSearchAgentSchedulesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncAgentSchedulesSearchResponse:
        """Query published schedules for given given time range for set of users

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/agentschedules/search
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--agentschedules-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/agentschedules/search',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_decisionmetrics(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionMetricsResponse:
        """Gets the decision metrics of all user in given management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/decisionmetrics
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:decisionMetrics:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--decisionmetrics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/decisionmetrics',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_historicaladherencequery(
        self,
        *,
        management_unit_id: str,
        body: _schemas.WfmHistoricalAdherenceQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalAdherenceResponse:
        """Request a historical adherence report

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/historicaladherencequery
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:historicalAdherence:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--historicaladherencequery
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/historicaladherencequery',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_move(
        self,
        *,
        management_unit_id: str,
        body: _schemas.MoveManagementUnitRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MoveManagementUnitResponse:
        """Move the requested management unit to a new business unit

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/move
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:managementUnit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--move
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/move',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_schedules_search(
        self,
        *,
        management_unit_id: str,
        body: _schemas.UserListScheduleRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserScheduleContainer:
        """Query published schedules for given given time range for set of users

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/schedules/search
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--schedules-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/schedules/search',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_selfschedule_settings(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleManagementUnitSettings:
        """Get admin self-scheduling settings for a management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/selfschedule/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:selfScheduleSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--selfschedule-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/selfschedule/settings',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_managementunit_selfschedule_settings(
        self,
        *,
        management_unit_id: str,
        body: _schemas.SelfScheduleManagementUnitSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleManagementUnitSettings:
        """Update admin self-scheduling settings for a management unit

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/selfschedule/settings
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:selfScheduleSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--selfschedule-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/selfschedule/settings',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_shifttrades_matched(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeMatchesSummaryResponse:
        """Gets a summary of all shift trades in the matched state

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/shifttrades/matched
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--shifttrades-matched
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/shifttrades/matched',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_shifttrades_users(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmUserEntityListing:
        """Gets list of users available for whom you can send direct shift trade requests

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/shifttrades/users
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--shifttrades-users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/shifttrades/users',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_shrinkage_jobs(
        self,
        *,
        management_unit_id: str,
        body: _schemas.WfmHistoricalShrinkageRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalShrinkageResponse:
        """Request a historical shrinkage report

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/shrinkage/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shrinkage:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--shrinkage-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/shrinkage/jobs',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_timeofflimits(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffLimitListing:
        """Gets a list of time off limit objects under management unit.

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view, wfm:timeOffPlan:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_timeofflimits(
        self,
        *,
        management_unit_id: str,
        body: _schemas.CreateTimeOffLimitRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffLimit:
        """Creates a new time off limit object under management unit.

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_timeofflimits_values_query(
        self,
        *,
        management_unit_id: str,
        body: _schemas.QueryTimeOffLimitValuesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryTimeOffLimitValuesResponse:
        """Retrieves time off limit related values based on a given set of filters. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/query instead

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/values/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits-values-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/values/query',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_timeofflimit(
        self,
        *,
        management_unit_id: str,
        time_off_limit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffLimit:
        """Gets a time off limit object

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits--timeOffLimitId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}',
            path_params={'managementUnitId': management_unit_id, 'timeOffLimitId': time_off_limit_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_managementunit_timeofflimit(
        self,
        *,
        management_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.UpdateTimeOffLimitRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffLimit:
        """Updates a time off limit object.

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits--timeOffLimitId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}',
            path_params={'managementUnitId': management_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_managementunit_timeofflimit(
        self,
        *,
        management_unit_id: str,
        time_off_limit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a time off limit object. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId} instead

        DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits--timeOffLimitId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}',
            path_params={'managementUnitId': management_unit_id, 'timeOffLimitId': time_off_limit_id},
            headers=headers,
            timeout=timeout,
        )

    def put_workforcemanagement_managementunit_timeofflimit_values(
        self,
        *,
        management_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.SetTimeOffLimitValuesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffLimit:
        """Sets daily values for a date range of time off limit object

        PUT /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}/values
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits--timeOffLimitId--values
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}/values',
            path_params={'managementUnitId': management_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_timeoffplans(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffPlanListing:
        """Gets a list of time off plans. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans instead

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffPlan:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_timeoffplans(
        self,
        *,
        management_unit_id: str,
        body: _schemas.CreateTimeOffPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffPlan:
        """Creates a new time off plan. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans instead

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffPlan:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_timeoffplan(
        self,
        *,
        management_unit_id: str,
        time_off_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffPlan:
        """Gets a time off plan. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId} instead

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffPlan:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans--timeOffPlanId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}',
            path_params={'managementUnitId': management_unit_id, 'timeOffPlanId': time_off_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_managementunit_timeoffplan(
        self,
        *,
        management_unit_id: str,
        time_off_plan_id: str,
        body: _schemas.UpdateTimeOffPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffPlan:
        """Updates a time off plan. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId} instead

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffPlan:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans--timeOffPlanId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}',
            path_params={'managementUnitId': management_unit_id, 'timeOffPlanId': time_off_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_managementunit_timeoffplan(
        self,
        *,
        management_unit_id: str,
        time_off_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a time off plan. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId} instead

        DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffPlan:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans--timeOffPlanId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}',
            path_params={'managementUnitId': management_unit_id, 'timeOffPlanId': time_off_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_timeoffrequests(
        self,
        *,
        management_unit_id: str,
        body: _schemas.CreateAdminTimeOffRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestList:
        """Create a new time off request

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffRequest:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_timeoffrequests_evaluate_jobs(
        self,
        *,
        management_unit_id: str,
        body: _schemas.EvaluateTimeOffRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluateTimeOffJobResponse:
        """Evaluate a list of time-off requests for auto-approval

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/evaluate/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffRequest:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests-evaluate-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/evaluate/jobs',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_timeoffrequests_integrationstatus_query(
        self,
        *,
        management_unit_id: str,
        body: _schemas.QueryTimeOffIntegrationStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserTimeOffIntegrationStatusResponseListing:
        """Retrieves integration statuses for a list of time off requests

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/integrationstatus/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests-integrationstatus-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/integrationstatus/query',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_timeoffrequests_query(
        self,
        *,
        management_unit_id: str,
        body: _schemas.TimeOffRequestQueryBody | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestListing:
        """Fetches time off requests matching the conditions specified in the request body

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/query',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_timeoffrequests_waitlistpositions_query(
        self,
        *,
        management_unit_id: str,
        body: _schemas.QueryWaitlistPositionsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WaitlistPositionListing:
        """Retrieves daily waitlist position for a list of time off requests

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/waitlistpositions/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests-waitlistpositions-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/waitlistpositions/query',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_managementunit_timeoffrequest_user_integrationstatus(
        self,
        *,
        management_unit_id: str,
        time_off_request_id: str,
        user_id: str,
        body: _schemas.SetTimeOffIntegrationStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserTimeOffIntegrationStatusResponse:
        """Set integration status for a time off request.

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/{timeOffRequestId}/users/{userId}/integrationstatus
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffRequest:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests--timeOffRequestId--users--userId--integrationstatus
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/{timeOffRequestId}/users/{userId}/integrationstatus',
            path_params={'managementUnitId': management_unit_id, 'timeOffRequestId': time_off_request_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_managementunit_unavailabletimes_settings(
        self,
        *,
        management_unit_id: str,
        body: _schemas.UpdateManagementUnitsSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnitAvailabilitySettingsResponse:
        """Update management unit availability settings

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/unavailabletimes/settings
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:managementUnit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--unavailabletimes-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/unavailabletimes/settings',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_users(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmUserEntityListing:
        """Get users in the management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/users
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view, wfm:historicalAdherence:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:view, wfm:staffingGroup:view, wfm:timeOffRequest:view, wfm:workPlan:view, wfm:workPlanRotation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_user_timeoffbalance_jobs(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        body: _schemas.TimeOffBalanceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffBalancesResponse:
        """Query time off balances for a given user for specified activity code and dates

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffbalance/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffbalance-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffbalance/jobs',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_user_timeoffrequests(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestList:
        """Get a list of time off requests for a given user

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_user_timeoffrequests_estimate(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        body: _schemas.EstimateAvailableTimeOffRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EstimateAvailableTimeOffResponse:
        """Estimates available time off for an agent

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/estimate
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Query params: includeOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests-estimate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/estimate',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_user_timeoffrequest(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        time_off_request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestResponse:
        """Get a time off request

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests--timeOffRequestId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id, 'timeOffRequestId': time_off_request_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_managementunit_user_timeoffrequest(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        time_off_request_id: str,
        body: _schemas.AdminTimeOffRequestPatch | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestResponse:
        """Update a time off request

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffRequest:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests--timeOffRequestId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id, 'timeOffRequestId': time_off_request_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_user_timeoffrequest_timeoffbalance_jobs(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        time_off_request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffBalancesResponse:
        """Query time off balances for dates spanned by a given time off request

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}/timeoffbalance/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests--timeOffRequestId--timeoffbalance-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}/timeoffbalance/jobs',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id, 'timeOffRequestId': time_off_request_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_user_timeoffrequest_timeofflimits(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        time_off_request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryTimeOffLimitValuesResponse:
        """Retrieves time off limit, allocated and waitlisted values according to specific time off request

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}/timeofflimits
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:timeOffLimit:view, wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests--timeOffRequestId--timeofflimits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}/timeofflimits',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id, 'timeOffRequestId': time_off_request_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_week_shifttrades(
        self,
        *,
        management_unit_id: str,
        week_date_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WeekShiftTradeListResponse:
        """Gets all the shift trades for a given week

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Query params: evaluateMatches, includeCrossWeekShifts, forceDownloadService
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades',
            path_params={'managementUnitId': management_unit_id, 'weekDateId': week_date_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_week_shifttrades(
        self,
        *,
        management_unit_id: str,
        week_date_id: str,
        body: _schemas.AddShiftTradeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeResponse:
        """Adds a shift trade

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades',
            path_params={'managementUnitId': management_unit_id, 'weekDateId': week_date_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_week_shifttrades_search(
        self,
        *,
        management_unit_id: str,
        week_date_id: str,
        body: _schemas.SearchShiftTradesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SearchShiftTradesResponse:
        """Searches for potential shift trade matches for the current agent

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/search
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceDownloadService
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/search',
            path_params={'managementUnitId': management_unit_id, 'weekDateId': week_date_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_week_shifttrades_state_bulk(
        self,
        *,
        management_unit_id: str,
        week_date_id: str,
        body: _schemas.BulkShiftTradeStateUpdateRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkUpdateShiftTradeStateResponse:
        """Updates the state of a batch of shift trades

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/state/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate, wfm:shiftTradeRequest:edit
        Query params: forceAsync
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades-state-bulk
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/state/bulk',
            path_params={'managementUnitId': management_unit_id, 'weekDateId': week_date_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_managementunit_week_shifttrade(
        self,
        *,
        management_unit_id: str,
        week_date_id: str,
        trade_id: str,
        body: _schemas.PatchShiftTradeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeResponse:
        """Updates a shift trade. This route can only be called by the initiating agent

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/{tradeId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades--tradeId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/{tradeId}',
            path_params={'managementUnitId': management_unit_id, 'weekDateId': week_date_id, 'tradeId': trade_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_week_shifttrade_match(
        self,
        *,
        management_unit_id: str,
        week_date_id: str,
        trade_id: str,
        body: _schemas.MatchShiftTradeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MatchShiftTradeResponse:
        """Matches a shift trade. This route can only be called by the receiving agent

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/{tradeId}/match
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades--tradeId--match
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/{tradeId}/match',
            path_params={'managementUnitId': management_unit_id, 'weekDateId': week_date_id, 'tradeId': trade_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_week_schedules(
        self,
        *,
        management_unit_id: str,
        week_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WeekScheduleListResponse:
        """Deprecated.  Use the equivalent business unit resource instead. Get the list of schedules in a week in management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekId}/schedules
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: includeOnlyPublished, earliestWeekDate, latestWeekDate
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekId--schedules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekId}/schedules',
            path_params={'managementUnitId': management_unit_id, 'weekId': week_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_week_schedule(
        self,
        *,
        management_unit_id: str,
        week_id: str,
        schedule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WeekScheduleResponse:
        """Deprecated.  Use the equivalent business unit resource instead. Get a week schedule

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekId}/schedules/{scheduleId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: expand, forceDownloadService
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekId--schedules--scheduleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekId}/schedules/{scheduleId}',
            path_params={'managementUnitId': management_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_workplanrotations(
        self,
        *,
        management_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanRotationListResponse:
        """Get work plan rotations

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view, wfm:workPlanRotation:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_workplanrotations(
        self,
        *,
        management_unit_id: str,
        body: _schemas.AddWorkPlanRotationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanRotationResponse:
        """Create a new work plan rotation

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanRotation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_workplanrotation(
        self,
        *,
        management_unit_id: str,
        work_plan_rotation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanRotationResponse:
        """Get a work plan rotation

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanRotation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations--workPlanRotationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}',
            path_params={'managementUnitId': management_unit_id, 'workPlanRotationId': work_plan_rotation_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_managementunit_workplanrotation(
        self,
        *,
        management_unit_id: str,
        work_plan_rotation_id: str,
        body: _schemas.UpdateWorkPlanRotationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanRotationResponse:
        """Update a work plan rotation

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanRotation:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations--workPlanRotationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}',
            path_params={'managementUnitId': management_unit_id, 'workPlanRotationId': work_plan_rotation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_managementunit_workplanrotation(
        self,
        *,
        management_unit_id: str,
        work_plan_rotation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a work plan rotation

        DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanRotation:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations--workPlanRotationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}',
            path_params={'managementUnitId': management_unit_id, 'workPlanRotationId': work_plan_rotation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_workplanrotation_copy(
        self,
        *,
        management_unit_id: str,
        work_plan_rotation_id: str,
        body: _schemas.CopyWorkPlanRotationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanRotationResponse:
        """Create a copy of work plan rotation

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanRotation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations--workPlanRotationId--copy
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}/copy',
            path_params={'managementUnitId': management_unit_id, 'workPlanRotationId': work_plan_rotation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_workplans(
        self,
        *,
        management_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanListResponse:
        """Get work plans

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view, wfm:publishedSchedule:view, wfm:schedule:view, wfm:workPlan:view, wfm:workPlanRotation:view
        Query params: expand, exclude, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--workplans
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            query_collection_formats={'expand': 'multi', 'exclude': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_workplans(
        self,
        *,
        management_unit_id: str,
        body: _schemas.CreateWorkPlan | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlan:
        """Create a new work plan

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlan:add
        Query params: validationMode
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplans
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_managementunit_workplan(
        self,
        *,
        management_unit_id: str,
        work_plan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlan:
        """Get a work plan

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedule:edit, wfm:workPlan:view, wfm:workPlanRotation:view
        Query params: includeOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}',
            path_params={'managementUnitId': management_unit_id, 'workPlanId': work_plan_id},
            query=query,
            query_collection_formats={'includeOnly': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_managementunit_workplan(
        self,
        *,
        management_unit_id: str,
        work_plan_id: str,
        body: _schemas.WorkPlan | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlan:
        """Update a work plan

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlan:edit
        Query params: validationMode
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}',
            path_params={'managementUnitId': management_unit_id, 'workPlanId': work_plan_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_workforcemanagement_managementunit_workplan(
        self,
        *,
        management_unit_id: str,
        work_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a work plan

        DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlan:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}',
            path_params={'managementUnitId': management_unit_id, 'workPlanId': work_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_workplan_copy(
        self,
        *,
        management_unit_id: str,
        work_plan_id: str,
        body: _schemas.CopyWorkPlan | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlan:
        """Create a copy of work plan

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId--copy
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}/copy',
            path_params={'managementUnitId': management_unit_id, 'workPlanId': work_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_managementunit_workplan_validate(
        self,
        *,
        management_unit_id: str,
        work_plan_id: str,
        body: _schemas.WorkPlanValidationRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ValidateWorkPlanResponse:
        """Validate Work Plan

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}/validate
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlan:add, wfm:workPlan:edit
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId--validate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}/validate',
            path_params={'managementUnitId': management_unit_id, 'workPlanId': work_plan_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_notifications(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NotificationsResponse:
        """Get a list of notifications for the current user

        GET /api/v2/workforcemanagement/notifications
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-notifications
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/notifications',
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_notifications_update(
        self,
        *,
        body: _schemas.UpdateNotificationsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdateNotificationsResponse:
        """Mark a list of notifications as read or unread

        POST /api/v2/workforcemanagement/notifications/update
        OAuth Scopes: workforce-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-notifications-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/notifications/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_schedulebids(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScheduleBids:
        """Gets the list of schedule bids that belong to an agent. It will fetch an open bid or upcoming bid or a bid that is closed recently

        GET /api/v2/workforcemanagement/schedulebids
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentScheduleBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-schedulebids
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/schedulebids',
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_schedulebid_preference(
        self,
        *,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScheduleBiddingPreferenceResponse:
        """Gets an agent's schedule bidding preference

        GET /api/v2/workforcemanagement/schedulebids/{bidId}/preference
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentScheduleBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-schedulebids--bidId--preference
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/schedulebids/{bidId}/preference',
            path_params={'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    def put_workforcemanagement_schedulebid_preference(
        self,
        *,
        bid_id: str,
        body: _schemas.UpdateAgentScheduleBiddingPreference | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScheduleBiddingPreferenceResponse:
        """Update an agent's schedule set preference

        PUT /api/v2/workforcemanagement/schedulebids/{bidId}/preference
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentScheduleBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-workforcemanagement-schedulebids--bidId--preference
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/workforcemanagement/schedulebids/{bidId}/preference',
            path_params={'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_schedulebid_schedulesets(
        self,
        *,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScheduleBidScheduleSetResponse:
        """Gets an agent's schedule sets for a bid

        GET /api/v2/workforcemanagement/schedulebids/{bidId}/schedulesets
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentScheduleBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-schedulebids--bidId--schedulesets
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/schedulebids/{bidId}/schedulesets',
            path_params={'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_schedules(
        self,
        *,
        body: _schemas.CurrentUserScheduleRequestBody | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserScheduleContainer:
        """Get published schedule for the current user

        POST /api/v2/workforcemanagement/schedules
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentSchedule:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-schedules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/schedules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_schedulingjob(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchedulingStatusResponse:
        """Get status of the scheduling job

        GET /api/v2/workforcemanagement/schedulingjobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedulingrequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-schedulingjobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/schedulingjobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_selfschedule_activitymove(
        self,
        *,
        activity_move_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleActivityMoveListItem:
        """Lookup a single agent activity move based on its identifier

        GET /api/v2/workforcemanagement/selfschedule/activitymoves/{activityMoveId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleActivityMove:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-activitymoves--activityMoveId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/selfschedule/activitymoves/{activityMoveId}',
            path_params={'activityMoveId': activity_move_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_selfschedule_jobs(
        self,
        *,
        body: _schemas.SelfScheduleJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleJob:
        """Agent starts an async job to edit a shift request by updating the start time of one or more activities.

        POST /api/v2/workforcemanagement/selfschedule/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-selfschedule-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/selfschedule/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_selfschedule_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleJob:
        """View result of create self-schedule activity move operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/selfschedule/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/selfschedule/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_selfschedule_offers_jobs(
        self,
        *,
        body: _schemas.SelfScheduleOffersJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleOffersJob:
        """Agent starts async job to search for best time for offers

        POST /api/v2/workforcemanagement/selfschedule/offers/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleOffers:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-selfschedule-offers-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/selfschedule/offers/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_selfschedule_offers_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleOffersJob:
        """View result of self-schedule search for best time for offer operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/selfschedule/offers/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleOffers:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-offers-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/selfschedule/offers/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_selfschedule_query(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleQuery:
        """Query self-schedule activity moves for agent

        GET /api/v2/workforcemanagement/selfschedule/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleQuery:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-query
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/selfschedule/query',
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_selfschedule_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleAgentManagementUnitSettings:
        """Agent gets the self-schedule management unit settings.

        GET /api/v2/workforcemanagement/selfschedule/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/selfschedule/settings',
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_shifttrades(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeListResponse:
        """Gets all of my shift trades

        GET /api/v2/workforcemanagement/shifttrades
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrades
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shifttrades',
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_shifttrading_trades_jobs(
        self,
        *,
        body: _schemas.AddShiftTradeJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeAddTradeJobResponse:
        """Add a shift trade job

        POST /api/v2/workforcemanagement/shifttrading/trades/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/shifttrading/trades/jobs',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_shifttrading_trades_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeAddTradeJobResponse:
        """View result of create trade operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/shifttrading/trades/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shifttrading/trades/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_shifttrading_trades_mine_query_jobs(
        self,
        *,
        body: _schemas.QueryAgentShiftTradeListJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeQueryAgentTradesJobResponse:
        """Retrieve all my shift trades where I am either the initiating or receiving user

        POST /api/v2/workforcemanagement/shifttrading/trades/mine/query/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades-mine-query-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/shifttrading/trades/mine/query/jobs',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_shifttrading_trades_mine_query_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeQueryAgentTradesJobResponse:
        """View results of retrieve all my shift trade operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/shifttrading/trades/mine/query/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades-mine-query-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shifttrading/trades/mine/query/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_shifttrading_trade_jobs(
        self,
        *,
        trade_id: str,
        body: _schemas.UpdateShiftTradeJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeUpdateTradeJobResponse:
        """Updates a shift trade. This route can only be called by the initiating user

        POST /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades--tradeId--jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/jobs',
            path_params={'tradeId': trade_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_shifttrading_trade_job(
        self,
        *,
        trade_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeUpdateTradeJobResponse:
        """View result of update trade operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades--tradeId--jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/jobs/{jobId}',
            path_params={'tradeId': trade_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_shifttrading_trade_match_jobs(
        self,
        *,
        trade_id: str,
        body: _schemas.MatchShiftTradeJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeMatchTradeJobResponse:
        """Matches a shift trade. This route can only be called by the receiving user

        POST /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/match/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades--tradeId--match-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/match/jobs',
            path_params={'tradeId': trade_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_shifttrading_trade_match_job(
        self,
        *,
        trade_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeMatchTradeJobResponse:
        """View result of match shift trade operation. Only the receiving user who started the operation can query the status.

        GET /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/match/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades--tradeId--match-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/match/jobs/{jobId}',
            path_params={'tradeId': trade_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_shifttrading_trade_state_jobs(
        self,
        *,
        trade_id: str,
        body: _schemas.UpdateShiftTradeStateJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeUpdateTradeStateJobResponse:
        """Update trade state by a user

        POST /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/state/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades--tradeId--state-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/state/jobs',
            path_params={'tradeId': trade_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_shifttrading_trade_state_job(
        self,
        *,
        trade_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeUpdateTradeStateJobResponse:
        """View result of update trade state operation. Only the user who started the operation can query the status.

        GET /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/state/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades--tradeId--state-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/state/jobs/{jobId}',
            path_params={'tradeId': trade_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_shrinkage_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalShrinkageResponse:
        """Request to fetch the status of the historical shrinkage query

        GET /api/v2/workforcemanagement/shrinkage/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shrinkage-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shrinkage/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_team_adherence(
        self,
        *,
        team_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserScheduleAdherenceListing:
        """Get a list of user schedule adherence records for the requested team

        GET /api/v2/workforcemanagement/teams/{teamId}/adherence
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:realtimeAdherence:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-teams--teamId--adherence
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/teams/{teamId}/adherence',
            path_params={'teamId': team_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_team_adherence_historical(
        self,
        *,
        team_id: str,
        body: _schemas.WfmHistoricalAdherenceQueryForTeams | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalAdherenceResponse:
        """Request a teams historical adherence report

        POST /api/v2/workforcemanagement/teams/{teamId}/adherence/historical
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:historicalAdherence:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-teams--teamId--adherence-historical
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/teams/{teamId}/adherence/historical',
            path_params={'teamId': team_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_team_shrinkage_jobs(
        self,
        *,
        team_id: str,
        body: _schemas.WfmHistoricalShrinkageTeamsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalShrinkageResponse:
        """Request a historical shrinkage report

        POST /api/v2/workforcemanagement/teams/{teamId}/shrinkage/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shrinkage:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-teams--teamId--shrinkage-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/teams/{teamId}/shrinkage/jobs',
            path_params={'teamId': team_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_timeoffbalance_jobs(
        self,
        *,
        body: _schemas.TimeOffBalanceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffBalancesResponse:
        """Query time off balances for the current user for specified activity code and dates

        POST /api/v2/workforcemanagement/timeoffbalance/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeoffbalance-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/timeoffbalance/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_timeoffbalance_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffBalanceJobResponse:
        """Query the results of time off types job

        GET /api/v2/workforcemanagement/timeoffbalance/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffbalance-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/timeoffbalance/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_timeofflimits_available_query(
        self,
        *,
        body: _schemas.AvailableTimeOffRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AvailableTimeOffResponse:
        """Queries available time off for the current user

        POST /api/v2/workforcemanagement/timeofflimits/available/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeofflimits-available-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/timeofflimits/available/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_timeoffrequests(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestList:
        """Get a list of time off requests for the current user

        GET /api/v2/workforcemanagement/timeoffrequests
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSchedule:view, wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffrequests
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/timeoffrequests',
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_timeoffrequests(
        self,
        *,
        body: _schemas.CreateAgentTimeOffRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestResponse:
        """Create a time off request for the current user

        POST /api/v2/workforcemanagement/timeoffrequests
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeoffrequests
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/timeoffrequests',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_timeoffrequests_estimate(
        self,
        *,
        body: _schemas.EstimateAvailableTimeOffRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EstimateAvailableTimeOffResponse:
        """Estimates available time off for current user

        POST /api/v2/workforcemanagement/timeoffrequests/estimate
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Query params: includeOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeoffrequests-estimate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/timeoffrequests/estimate',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_timeoffrequests_evaluate_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluateTimeOffResponse:
        """Query the status of time-off request evaluation job operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/timeoffrequests/evaluate/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffrequests-evaluate-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/timeoffrequests/evaluate/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_timeoffrequests_evaluate_job_status(
        self,
        *,
        job_id: str,
        body: _schemas.UpdateEvaluateTimeOffJobStatus | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluateTimeOffJobResponse:
        """Update status of time-off request evaluation job operation

        PATCH /api/v2/workforcemanagement/timeoffrequests/evaluate/jobs/{jobId}/status
        OAuth Scopes: workforce-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-timeoffrequests-evaluate-jobs--jobId--status
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/timeoffrequests/evaluate/jobs/{jobId}/status',
            path_params={'jobId': job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_timeoffrequests_integrationstatus_query(
        self,
        *,
        body: _schemas.CurrentUserTimeOffIntegrationStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffIntegrationStatusResponseListing:
        """Retrieves integration statuses for a list of current user time off requests

        POST /api/v2/workforcemanagement/timeoffrequests/integrationstatus/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeoffrequests-integrationstatus-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/timeoffrequests/integrationstatus/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_timeoffrequest(
        self,
        *,
        time_off_request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestResponse:
        """Get a time off request for the current user

        GET /api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSchedule:view, wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffrequests--timeOffRequestId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}',
            path_params={'timeOffRequestId': time_off_request_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_timeoffrequest(
        self,
        *,
        time_off_request_id: str,
        body: _schemas.AgentTimeOffRequestPatch | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestResponse:
        """Update a time off request for the current user

        PATCH /api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-timeoffrequests--timeOffRequestId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}',
            path_params={'timeOffRequestId': time_off_request_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_timeoffrequest_waitlistpositions(
        self,
        *,
        time_off_request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WaitlistPositionListing:
        """Get the daily waitlist positions of a time off request for the current user

        GET /api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}/waitlistpositions
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffrequests--timeOffRequestId--waitlistpositions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}/waitlistpositions',
            path_params={'timeOffRequestId': time_off_request_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_unavailabletimes(
        self,
        *,
        body: _schemas.UpdateUnavailableTimesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnavailableTimeListing:
        """Update agent unavailable times

        PATCH /api/v2/workforcemanagement/unavailabletimes
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentUnavailableTimes:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-unavailabletimes
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/unavailabletimes',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_unavailabletimes_query(
        self,
        *,
        body: _schemas.QueryAgentUnavailableTimesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnavailableTimeListing:
        """Get agent unavailable times

        POST /api/v2/workforcemanagement/unavailabletimes/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentUnavailableTimes:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-unavailabletimes-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/unavailabletimes/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_unavailabletimes_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnitAvailabilitySettingsResponse:
        """Get availability management unit's settings for agent

        GET /api/v2/workforcemanagement/unavailabletimes/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentUnavailableTimes:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-unavailabletimes-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/unavailabletimes/settings',
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_unavailabletimes_validation_jobs(
        self,
        *,
        body: _schemas.ValidateAgentUnavailableTimesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ValidateAgentUnavailableTimesResponse:
        """Validates proposed changes to an agent's unavailable time spans against scheduling rules and constraints for a specific week

        POST /api/v2/workforcemanagement/unavailabletimes/validation/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentUnavailableTimes:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-unavailabletimes-validation-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/unavailabletimes/validation/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_unavailabletimes_validation_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryAgentUnavailableTimesValidationJobResponse:
        """Query agent unavailable times validation job

        GET /api/v2/workforcemanagement/unavailabletimes/validation/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentUnavailableTimes:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-unavailabletimes-validation-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/unavailabletimes/validation/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_workforcemanagement_users_activity(
        self,
        *,
        body: _schemas.UsersActivityRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserActivityListing:
        """Get a list of UserScheduleAdherence records for the requested users

        POST /api/v2/workforcemanagement/users/activity
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): analytics:userObservation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-users-activity
        """
        return self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/users/activity',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_users_workplanbidranks_bulk(
        self,
        *,
        body: list[_schemas.WorkPlanBidRanks] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EntityListing:
        """Update bulk work plan bid ranks on users. Max 50 users can be updated at a time.

        PATCH /api/v2/workforcemanagement/users/workplanbidranks/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBid:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-users-workplanbidranks-bulk
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/users/workplanbidranks/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_user_workplanbidranks(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidRanks:
        """Get work plan bid ranks for a user

        GET /api/v2/workforcemanagement/users/{userId}/workplanbidranks
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanBid:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-users--userId--workplanbidranks
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/users/{userId}/workplanbidranks',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_user_workplanbidranks(
        self,
        *,
        user_id: str,
        body: _schemas.WorkPlanBidRanks | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidRanks:
        """Update work plan bid ranks for a user

        PATCH /api/v2/workforcemanagement/users/{userId}/workplanbidranks
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBid:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-users--userId--workplanbidranks
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/users/{userId}/workplanbidranks',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_workplanbids(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentWorkPlanBids:
        """Gets the list of work plan bids that belong to an agent

        GET /api/v2/workforcemanagement/workplanbids
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentWorkPlanBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-workplanbids
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/workplanbids',
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_workplanbid_preferences(
        self,
        *,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentWorkPlanBiddingPreferenceResponse:
        """Gets an agent's work plan bidding preference

        GET /api/v2/workforcemanagement/workplanbids/{bidId}/preferences
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentWorkPlanBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-workplanbids--bidId--preferences
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/workplanbids/{bidId}/preferences',
            path_params={'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_workforcemanagement_workplanbid_preferences(
        self,
        *,
        bid_id: str,
        body: _schemas.UpdateAgentWorkPlanBiddingPreference | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentWorkPlanBiddingPreferenceResponse:
        """Update an agent's work plan bidding preference

        PATCH /api/v2/workforcemanagement/workplanbids/{bidId}/preferences
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentWorkPlanBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-workplanbids--bidId--preferences
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/workplanbids/{bidId}/preferences',
            path_params={'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_workforcemanagement_workplanbid_workplans(
        self,
        *,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentWorkPlanListResponse:
        """Gets an agent's work plans for a bid

        GET /api/v2/workforcemanagement/workplanbids/{bidId}/workplans
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentWorkPlanBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-workplanbids--bidId--workplans
        """
        return self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/workplanbids/{bidId}/workplans',
            path_params={'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncWorkforceManagementApi:
    """Asynchronous Workforce Management API (397 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_workforcemanagement_adherence(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.UserScheduleAdherence]:
        """Get a list of UserScheduleAdherence records for the requested users

        GET /api/v2/workforcemanagement/adherence
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:realtimeAdherence:view
        Query params: userId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/adherence',
            query=query,
            query_collection_formats={'userId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_adherence_adjustments(
        self,
        *,
        body: _schemas.AddAdherenceAdjustmentAgentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CurrentAgentAdherenceAdjustment:
        """Submit an adherence adjustment for the current user

        POST /api/v2/workforcemanagement/adherence/adjustments
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentAdherenceAdjustments:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-adjustments
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/adherence/adjustments',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_adherence_adjustments_query(
        self,
        *,
        body: _schemas.AgentQueryAdherenceAdjustmentsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CurrentAgentCursorAdherenceAdjustmentsListing:
        """Query adherence adjustments for the current user

        POST /api/v2/workforcemanagement/adherence/adjustments/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAdherenceAdjustments:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-adjustments-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/adherence/adjustments/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_adherence_adjustment(
        self,
        *,
        adjustment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CurrentAgentAdherenceAdjustment:
        """Get an adherence adjustment for the current user

        GET /api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAdherenceAdjustments:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-adjustments--adjustmentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}',
            path_params={'adjustmentId': adjustment_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_adherence_adjustment(
        self,
        *,
        adjustment_id: str,
        body: _schemas.UpdateAdherenceAdjustmentAgentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CurrentAgentAdherenceAdjustment:
        """Update an adherence adjustment for the current user

        PATCH /api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentAdherenceAdjustments:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-adherence-adjustments--adjustmentId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}',
            path_params={'adjustmentId': adjustment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_adherence_adjustment(
        self,
        *,
        adjustment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an adherence adjustment for the current user

        DELETE /api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentAdherenceAdjustments:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-adherence-adjustments--adjustmentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/adherence/adjustments/{adjustmentId}',
            path_params={'adjustmentId': adjustment_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_adherence_explanations(
        self,
        *,
        body: _schemas.AddAdherenceExplanationAgentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceExplanationAsyncResponse:
        """Submit an adherence explanation for the current user

        POST /api/v2/workforcemanagement/adherence/explanations
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentAdherenceExplanation:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-explanations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/adherence/explanations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_adherence_explanations_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceExplanationJob:
        """Query the status of an adherence explanation operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/adherence/explanations/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-explanations-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/adherence/explanations/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_adherence_explanations_query(
        self,
        *,
        body: _schemas.AgentQueryAdherenceExplanationsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryAdherenceExplanationsResponse:
        """Query adherence explanations for the current user

        POST /api/v2/workforcemanagement/adherence/explanations/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAdherenceExplanation:submit
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-explanations-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/adherence/explanations/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_adherence_explanation(
        self,
        *,
        explanation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceExplanationResponse:
        """Get an adherence explanation for the current user

        GET /api/v2/workforcemanagement/adherence/explanations/{explanationId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAdherenceExplanation:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-explanations--explanationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/adherence/explanations/{explanationId}',
            path_params={'explanationId': explanation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_adherence_historical_bulk(
        self,
        *,
        body: _schemas.WfmHistoricalAdherenceBulkQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalAdherenceBulkResponse:
        """Request a historical adherence report in bulk

        POST /api/v2/workforcemanagement/adherence/historical/bulk
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:historicalAdherence:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-adherence-historical-bulk
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/adherence/historical/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_adherence_historical_bulk_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalAdherenceBulkResponse:
        """Request to fetch the status of the historical adherence bulk job. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/adherence/historical/bulk/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-historical-bulk-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/adherence/historical/bulk/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_adherence_historical_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalAdherenceResponse:
        """Query the status of a historical adherence request operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/adherence/historical/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:historicalAdherence:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-adherence-historical-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/adherence/historical/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agents(
        self,
        *,
        body: _schemas.MoveAgentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MoveAgentsResponse:
        """Move agents in and out of management unit

        POST /api/v2/workforcemanagement/agents
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agents_integrations_hris_query(
        self,
        *,
        body: _schemas.QueryAgentsIntegrationsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentsIntegrationsListing:
        """Query integrations for agents

        POST /api/v2/workforcemanagement/agents/integrations/hris/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-integrations-hris-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/integrations/hris/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agents_me_adherence_historical_jobs(
        self,
        *,
        body: _schemas.WfmHistoricalAdherenceQueryForAgent | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmAgentHistoricalAdherenceResponse:
        """Request an agent historical adherence report

        POST /api/v2/workforcemanagement/agents/me/adherence/historical/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentHistoricalAdherence:view, wfm:agentHistoricalAdherenceConformance:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-me-adherence-historical-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/me/adherence/historical/jobs',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_agents_me_adherence_historical_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmAgentHistoricalAdherenceResponse:
        """Request to fetch the status of the agent adherence job. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/agents/me/adherence/historical/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents-me-adherence-historical-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/agents/me/adherence/historical/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_agents_me_managementunit(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentManagementUnitReference:
        """Get the management unit to which the currently logged in agent belongs

        GET /api/v2/workforcemanagement/agents/me/managementunit
        OAuth Scopes: coaching, workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:planningGroup:add, wfm:planningGroup:delete, wfm:planningGroup:edit, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:serviceGoalTemplate:add, wfm:serviceGoalTemplate:delete, wfm:serviceGoalTemplate:edit, wfm:serviceGoalTemplate:view, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:timeOffLimit:add, wfm:timeOffLimit:delete, wfm:timeOffLimit:edit, wfm:timeOffLimit:view, wfm:timeOffPlan:add, wfm:timeOffPlan:delete, wfm:timeOffPlan:edit, wfm:timeOffPlan:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents-me-managementunit
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/agents/me/managementunit',
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agents_me_possibleworkshifts(
        self,
        *,
        body: _schemas.AgentPossibleWorkShiftsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentPossibleWorkShiftsResponse:
        """Get agent possible work shifts for requested time frame

        POST /api/v2/workforcemanagement/agents/me/possibleworkshifts
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentPossibleWorkShifts:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-me-possibleworkshifts
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/me/possibleworkshifts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agents_opportunities_enrollments_bulk_add(
        self,
        *,
        body: _schemas.AgentBulkAddOpportunityEnrollmentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentBulkAddOpportunityEnrollmentsResponse:
        """Bulk add enrollments to opportunities for the authenticated agent

        POST /api/v2/workforcemanagement/agents/opportunities/enrollments/bulk/add
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentOpportunitiesEnrollments:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-opportunities-enrollments-bulk-add
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/opportunities/enrollments/bulk/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agents_opportunities_enrollments_bulk_statuses_update(
        self,
        *,
        body: _schemas.AgentBulkStatusUpdateOpportunityEnrollmentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentBulkStatusUpdateOpportunityEnrollmentsResponse:
        """Bulk update enrollment status for the authenticated agent

        POST /api/v2/workforcemanagement/agents/opportunities/enrollments/bulk/statuses/update
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentOpportunitiesEnrollmentsStatuses:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-opportunities-enrollments-bulk-statuses-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/opportunities/enrollments/bulk/statuses/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agents_opportunities_query(
        self,
        *,
        body: _schemas.QueryOpportunitiesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentQueryOpportunitiesResponse:
        """Query opportunities for the authenticated agent

        POST /api/v2/workforcemanagement/agents/opportunities/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentOpportunitiesQuery:view
        Query params: expand, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents-opportunities-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/opportunities/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agent_adherence_adjustments(
        self,
        *,
        agent_id: str,
        body: _schemas.AddAdherenceAdjustmentAdminRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustment:
        """Submit an adherence adjustment on behalf of the requested agent

        POST /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustments:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--adherence-adjustments
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agent_adherence_adjustments_query(
        self,
        *,
        agent_id: str,
        body: _schemas.AgentQueryAdherenceAdjustmentsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorAdherenceAdjustmentsListing:
        """Query adherence adjustments for the requested agent

        POST /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--adherence-adjustments-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/query',
            path_params={'agentId': agent_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_agent_adherence_adjustment(
        self,
        *,
        agent_id: str,
        adjustment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustment:
        """Get an adherence adjustment for the requested agent

        GET /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents--agentId--adherence-adjustments--adjustmentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}',
            path_params={'agentId': agent_id, 'adjustmentId': adjustment_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_agent_adherence_adjustment(
        self,
        *,
        agent_id: str,
        adjustment_id: str,
        body: _schemas.UpdateAdherenceAdjustmentAdminRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustment:
        """Update an adherence adjustment for the requested agent

        PATCH /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustments:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-agents--agentId--adherence-adjustments--adjustmentId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}',
            path_params={'agentId': agent_id, 'adjustmentId': adjustment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_agent_adherence_adjustment(
        self,
        *,
        agent_id: str,
        adjustment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an adherence adjustment for the requested agent

        DELETE /api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustments:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-agents--agentId--adherence-adjustments--adjustmentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/adjustments/{adjustmentId}',
            path_params={'agentId': agent_id, 'adjustmentId': adjustment_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agent_adherence_explanations(
        self,
        *,
        agent_id: str,
        body: _schemas.AddAdherenceExplanationAdminRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceExplanationAsyncResponse:
        """Add an adherence explanation for the requested user

        POST /api/v2/workforcemanagement/agents/{agentId}/adherence/explanations
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceExplanation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--adherence-explanations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/explanations',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agent_adherence_explanations_query(
        self,
        *,
        agent_id: str,
        body: _schemas.AgentQueryAdherenceExplanationsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentQueryAdherenceExplanationsResponse:
        """Query adherence explanations for the given agent across a specified range

        POST /api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceExplanation:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--adherence-explanations-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/query',
            path_params={'agentId': agent_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_agent_adherence_explanation(
        self,
        *,
        agent_id: str,
        explanation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceExplanationResponse:
        """Get an adherence explanation

        GET /api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/{explanationId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceExplanation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents--agentId--adherence-explanations--explanationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/{explanationId}',
            path_params={'agentId': agent_id, 'explanationId': explanation_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_agent_adherence_explanation(
        self,
        *,
        agent_id: str,
        explanation_id: str,
        body: _schemas.UpdateAdherenceExplanationStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceExplanationAsyncResponse:
        """Update an adherence explanation

        PATCH /api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/{explanationId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceExplanation:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-agents--agentId--adherence-explanations--explanationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/agents/{agentId}/adherence/explanations/{explanationId}',
            path_params={'agentId': agent_id, 'explanationId': explanation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_workforcemanagement_agent_integrations_hris(
        self,
        *,
        agent_id: str,
        body: _schemas.AgentIntegrationsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentIntegrationsResponse:
        """Update integrations for agent

        PUT /api/v2/workforcemanagement/agents/{agentId}/integrations/hris
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-workforcemanagement-agents--agentId--integrations-hris
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/workforcemanagement/agents/{agentId}/integrations/hris',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_agent_managementunit(
        self,
        *,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentManagementUnitReference:
        """Get the management unit to which the agent belongs

        GET /api/v2/workforcemanagement/agents/{agentId}/managementunit
        OAuth Scopes: coaching, learning, workforce-management, workforce-management:readonly
        Permissions (ANY): coaching:appointment:add, coaching:appointment:edit, learning:assignment:add, learning:assignment:reschedule, wfm:agent:view, wfm:publishedSchedule:view, wfm:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-agents--agentId--managementunit
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/agents/{agentId}/managementunit',
            path_params={'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_agent_unavailabletimes(
        self,
        *,
        agent_id: str,
        body: _schemas.UpdateUnavailableTimesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkUpdateAgentUnavailableTimesResponse:
        """Update unavailable times for the requested agent

        PATCH /api/v2/workforcemanagement/agents/{agentId}/unavailabletimes
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:unavailableTimes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-agents--agentId--unavailabletimes
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/agents/{agentId}/unavailabletimes',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agent_unavailabletimes_query(
        self,
        *,
        agent_id: str,
        body: _schemas.QueryAgentUnavailableTimesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnavailableTimeListing:
        """Get agent unavailable times

        POST /api/v2/workforcemanagement/agents/{agentId}/unavailabletimes/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:unavailableTimes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agents--agentId--unavailabletimes-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agents/{agentId}/unavailabletimes/query',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agentschedules_managementunits_mine(
        self,
        *,
        body: _schemas.AgentMuScheduleQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentMuQueryResponse:
        """Fetch agent schedules for the logged in user's management unit

        POST /api/v2/workforcemanagement/agentschedules/managementunits/mine
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentManagementUnitSchedule:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agentschedules-managementunits-mine
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agentschedules/managementunits/mine',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_agentschedules_mine(
        self,
        *,
        body: _schemas.BuGetCurrentAgentScheduleRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuCurrentAgentScheduleSearchResponse:
        """Get published schedule for the current user

        POST /api/v2/workforcemanagement/agentschedules/mine
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSchedule:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-agentschedules-mine
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/agentschedules/mine',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_alternativeshifts_offers_jobs(
        self,
        *,
        body: _schemas.AlternativeShiftOffersRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftAsyncResponse:
        """Request a list of alternative shift offers for a given schedule

        POST /api/v2/workforcemanagement/alternativeshifts/offers/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-alternativeshifts-offers-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/alternativeshifts/offers/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_alternativeshifts_offers_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftJobResponse:
        """Query the status of an alternative shift offers operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/alternativeshifts/offers/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-offers-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/offers/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_alternativeshifts_offers_search_jobs(
        self,
        *,
        body: _schemas.AlternativeShiftSearchOffersRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftAsyncResponse:
        """Request a search of alternative shift offers for a given shift

        POST /api/v2/workforcemanagement/alternativeshifts/offers/search/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-alternativeshifts-offers-search-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/alternativeshifts/offers/search/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_alternativeshifts_offers_search_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftJobResponse:
        """Query the status of an alternative shift search offers operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/alternativeshifts/offers/search/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-offers-search-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/offers/search/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_alternativeshifts_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftBuSettingsResponse:
        """Get alternative shifts settings from the current logged in agent’s business unit

        GET /api/v2/workforcemanagement/alternativeshifts/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/settings',
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_alternativeshifts_trades(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ListAlternativeShiftTradesResponse:
        """Get a list of my alternative shifts trades

        GET /api/v2/workforcemanagement/alternativeshifts/trades
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-trades
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/trades',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_alternativeshifts_trades(
        self,
        *,
        body: _schemas.CreateAlternativeShiftTradeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftTradeResponse:
        """Create my alternative shift trade using an existing offer's jobId

        POST /api/v2/workforcemanagement/alternativeshifts/trades
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-alternativeshifts-trades
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/alternativeshifts/trades',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_alternativeshifts_trades_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftJobResponse:
        """Query the status of an alternative shift trades operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/alternativeshifts/trades/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-trades-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/trades/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_alternativeshifts_trades_state_jobs(
        self,
        *,
        body: _schemas.AdminBulkUpdateAlternativeShiftTradeStateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftAsyncResponse:
        """Bulk update alternative shift trade states

        PATCH /api/v2/workforcemanagement/alternativeshifts/trades/state/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:alternativeShift:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-alternativeshifts-trades-state-jobs
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/alternativeshifts/trades/state/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_alternativeshifts_trades_state_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftJobResponse:
        """Query the status of an alternative shift trade state operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/alternativeshifts/trades/state/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:alternativeShift:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-trades-state-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/trades/state/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_alternativeshifts_trade(
        self,
        *,
        trade_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftTradeResponse:
        """Get my alternative shift trade by trade ID

        GET /api/v2/workforcemanagement/alternativeshifts/trades/{tradeId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-alternativeshifts-trades--tradeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/alternativeshifts/trades/{tradeId}',
            path_params={'tradeId': trade_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_alternativeshifts_trade(
        self,
        *,
        trade_id: str,
        body: _schemas.AgentUpdateAlternativeShiftTradeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftTradeResponse:
        """Update my alternative shifts trade by trade ID

        PATCH /api/v2/workforcemanagement/alternativeshifts/trades/{tradeId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentAlternativeShift:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-alternativeshifts-trades--tradeId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/alternativeshifts/trades/{tradeId}',
            path_params={'tradeId': trade_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunits(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitListing:
        """Get business units

        GET /api/v2/workforcemanagement/businessunits
        OAuth Scopes: workforce-management, workforce-management:readonly
        Query params: feature, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunits(
        self,
        *,
        body: _schemas.CreateBusinessUnitRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitResponse:
        """Add a new business unit

        POST /api/v2/workforcemanagement/businessunits
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:businessUnit:add
        Query params: includeSchedulingDefaultMessageSeverities
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunits_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitListing:
        """Get business units across divisions

        GET /api/v2/workforcemanagement/businessunits/divisionviews
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:businessUnit:search
        Query params: divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/divisionviews',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitResponse:
        """Get business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}
        OAuth Scopes: coaching, learning, workforce-management, workforce-management:readonly
        Permissions (ANY): coaching:appointment:add, coaching:appointment:edit, learning:assignment:add, learning:assignment:reschedule, wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentShiftTradeRequest:participate, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:planningGroup:add, wfm:planningGroup:delete, wfm:planningGroup:edit, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:serviceGoalTemplate:add, wfm:serviceGoalTemplate:delete, wfm:serviceGoalTemplate:edit, wfm:serviceGoalTemplate:view, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:shrinkage:view, wfm:staffingGroup:add, wfm:staffingGroup:delete, wfm:staffingGroup:edit, wfm:staffingGroup:view, wfm:timeOffLimit:add, wfm:timeOffLimit:delete, wfm:timeOffLimit:edit, wfm:timeOffLimit:view, wfm:timeOffPlan:add, wfm:timeOffPlan:delete, wfm:timeOffPlan:edit, wfm:timeOffPlan:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
        Query params: expand, includeSchedulingDefaultMessageSeverities
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit(
        self,
        *,
        business_unit_id: str,
        body: _schemas.UpdateBusinessUnitRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitResponse:
        """Update business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}
        OAuth Scopes: workforce-management
        Permissions (ALL): wfm:businessUnit:edit
        Query params: includeSchedulingDefaultMessageSeverities
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete business unit

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:businessUnit:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activitycodes(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitActivityCodeListing:
        """Get activity codes

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:planningGroup:add, wfm:planningGroup:delete, wfm:planningGroup:edit, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:serviceGoalTemplate:add, wfm:serviceGoalTemplate:delete, wfm:serviceGoalTemplate:edit, wfm:serviceGoalTemplate:view, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:shrinkage:view, wfm:timeOffLimit:add, wfm:timeOffLimit:delete, wfm:timeOffLimit:edit, wfm:timeOffLimit:view, wfm:timeOffPlan:add, wfm:timeOffPlan:delete, wfm:timeOffPlan:edit, wfm:timeOffPlan:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_activitycodes(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateActivityCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitActivityCode:
        """Create a new activity code

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityCode:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_activitycodes_bulk(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkUpdateActivityCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkUpdateActivityCodeResponse:
        """Update multiple activity codes

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityCodes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes-bulk
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/bulk',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activitycode(
        self,
        *,
        business_unit_id: str,
        activity_code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitActivityCode:
        """Get an activity code

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityCode:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes--activityCodeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}',
            path_params={'businessUnitId': business_unit_id, 'activityCodeId': activity_code_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_activitycode(
        self,
        *,
        business_unit_id: str,
        activity_code_id: str,
        body: _schemas.UpdateActivityCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessUnitActivityCode:
        """Update an activity code

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityCode:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes--activityCodeId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}',
            path_params={'businessUnitId': business_unit_id, 'activityCodeId': activity_code_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_activitycode(
        self,
        *,
        business_unit_id: str,
        activity_code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes an activity code

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityCode:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--activitycodes--activityCodeId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes/{activityCodeId}',
            path_params={'businessUnitId': business_unit_id, 'activityCodeId': activity_code_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activityplans(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanListing:
        """Get activity plans

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlan:view
        Query params: state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_activityplans(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateActivityPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanResponse:
        """Create an activity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityPlan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activityplans_jobs(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobListing:
        """Gets the latest job for all activity plans in the business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans-jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/jobs',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activityplan(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanResponse:
        """Get an activity plan

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_activityplan(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        body: _schemas.UpdateActivityPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanResponse:
        """Update an activity plan

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityPlan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_activityplan_deletions_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Delete an activity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/deletions/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityPlanDeletionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--deletions-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/deletions/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activityplan_deletions_job(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets an activity plan deletion job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/deletions/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanDeletionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--deletions-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/deletions/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activityplan_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets the latest job for an activity plan in the business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activityplan_occurrences(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanOccurrenceListing:
        """Get all occurrences for an activity plan

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_activityplan_occurrences_deletions_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        body: _schemas.ActivityPlanDeletionOccurrenceIds | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanOccurrencesDeletionJobResponse | _schemas.ActivityPlanJobResponse:
        """Delete occurrences for the activity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/deletions/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityPlanOccurrenceDeletionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences-deletions-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/deletions/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activityplan_occurrences_deletions_job(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets an occurrences deletion job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/deletions/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanOccurrenceDeletionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences-deletions-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/deletions/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activityplan_occurrence(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanOccurrenceResponse:
        """Get a specific occurrence for the activity plan

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_activityplan_occurrence_deletions_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Delete an occurrence for the activity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/deletions/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityPlanOccurrenceDeletionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--deletions-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/deletions/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activityplan_occurrence_deletions_job(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets an occurrence deletion job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/deletions/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanOccurrenceDeletionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--deletions-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/deletions/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_activityplan_occurrence_sessions_deletions_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        body: _schemas.ActivityPlanDeletionSessionIds | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Triggers a job to delete sessions for the activity plan occurrence

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/deletions/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanOccurrenceSessionDeletionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--sessions-deletions-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/deletions/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activityplan_occurrence_sessions_deletions_job(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets an activity plan sessions deletion job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/deletions/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanOccurrenceSessionDeletionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--sessions-deletions-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/deletions/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_activityplan_occurrence_session_users_deletions_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        session_id: str,
        body: _schemas.ActivityPlanDeletionSessionUserIds | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Triggers a job to delete users from a session in the activity plan occurrence

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/{sessionId}/users/deletions/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanOccurrenceSessionUserDeletionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--sessions--sessionId--users-deletions-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/{sessionId}/users/deletions/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id, 'sessionId': session_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activityplan_occurrence_session_users_deletions_job(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        occurrence_id: str,
        session_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets a session users deletion job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/{sessionId}/users/deletions/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanOccurrenceSessionUserDeletionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--occurrences--occurrenceId--sessions--sessionId--users-deletions-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/occurrences/{occurrenceId}/sessions/{sessionId}/users/deletions/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'occurrenceId': occurrence_id, 'sessionId': session_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_activityplan_runs_jobs(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanRunJobResponse:
        """Run an activity plan manually

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/runs/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:activityPlanRunJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--runs-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/runs/jobs',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_activityplan_runs_job(
        self,
        *,
        business_unit_id: str,
        activity_plan_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityPlanJobResponse:
        """Gets an activity plan run job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/runs/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityPlanRunJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--activityplans--activityPlanId--runs-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/activityplans/{activityPlanId}/runs/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'activityPlanId': activity_plan_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_adherence_adjustments_bulk(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsListing:
        """Get adherence adjustments in bulk by ID for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Query params: adjustmentIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-bulk
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'adjustmentIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_adherence_adjustments_bulk(
        self,
        *,
        business_unit_id: str,
        body: _schemas.UpdateAdherenceAdjustmentsBulkRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsListing:
        """Update adherence adjustments in bulk for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustments:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-bulk
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_adherence_adjustments_bulk(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete adherence adjustments in bulk for a business unit

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustments:delete
        Query params: adjustmentIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-bulk
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/bulk',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'adjustmentIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_adherence_adjustments_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuQueryAdherenceAdjustmentsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorAdherenceAdjustmentsListing:
        """Query adherence adjustments for a business unit. Results will be returned using cursor pagination

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_adherence_adjustments_query_jobs(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAdherenceAdjustmentsQueryJobsReferenceListing:
        """Get query job history for the logged in user.

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-query-jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_adherence_adjustments_query_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuQueryAdherenceAdjustmentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAdherenceAdjustmentsQueryJob:
        """Creates an async query job for adherence adjustments in a business unit.

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-query-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_adherence_adjustments_query_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAdherenceAdjustmentsQueryJob:
        """Query the status of an async adherence adjustments query job. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustments:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-query-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/query/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_adherence_adjustments_reasoncodes(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCodesListing:
        """Get adherence adjustment reason codes for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_adherence_adjustments_reasoncodes(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateAdherenceAdjustmentsReasonCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCode:
        """Create an adherence adjustment reason code for a business unit

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_adherence_adjustments_reasoncodes_bulk(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCodesListing:
        """Get adherence adjustment reason codes in bulk by ID for a business unit. This API can return deleted reason codes.

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:view
        Query params: ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes-bulk
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_adherence_adjustments_reasoncodes_bulk(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateAdherenceAdjustmentsReasonCodesBulkRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCodesListing:
        """Create adherence adjustment reason codes in bulk for a business unit

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes-bulk
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_adherence_adjustments_reasoncodes_bulk(
        self,
        *,
        business_unit_id: str,
        body: _schemas.UpdateAdherenceAdjustmentsReasonCodesBulkRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCodesListing:
        """Update adherence adjustment reason codes in bulk for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes-bulk
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_adherence_adjustments_reasoncodes_bulk(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete adherence adjustment reason codes in bulk for a business unit

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:delete
        Query params: ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes-bulk
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/bulk',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_adherence_adjustments_reasoncode(
        self,
        *,
        business_unit_id: str,
        reason_code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCode:
        """Get an adherence adjustment reason code for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes--reasonCodeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}',
            path_params={'businessUnitId': business_unit_id, 'reasonCodeId': reason_code_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_adherence_adjustments_reasoncode(
        self,
        *,
        business_unit_id: str,
        reason_code_id: str,
        body: _schemas.UpdateAdherenceAdjustmentsReasonCodeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdherenceAdjustmentsReasonCode:
        """Update an adherence adjustment reason code for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes--reasonCodeId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}',
            path_params={'businessUnitId': business_unit_id, 'reasonCodeId': reason_code_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_adherence_adjustments_reasoncode(
        self,
        *,
        business_unit_id: str,
        reason_code_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an adherence adjustment reason code for a business unit

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsReasonCodes:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-reasoncodes--reasonCodeId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/reasoncodes/{reasonCodeId}',
            path_params={'businessUnitId': business_unit_id, 'reasonCodeId': reason_code_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_adherence_adjustments_settings(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAdherenceAdjustmentsSettings:
        """Get adherence adjustments settings for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceAdjustmentsSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/settings',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_adherence_adjustments_settings(
        self,
        *,
        business_unit_id: str,
        body: _schemas.UpdateBuAdherenceAdjustmentsSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAdherenceAdjustmentsSettings:
        """Update adherence adjustments settings for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/settings
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:adherenceAdjustmentsSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-adjustments-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/adjustments/settings',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_adherence_explanations_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuQueryAdherenceExplanationsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuQueryAdherenceExplanationsResponse:
        """Query adherence explanations across an entire business unit for the requested period

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/explanations/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:adherenceExplanation:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--adherence-explanations-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/adherence/explanations/query',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_agentschedules_search(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuSearchAgentSchedulesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncAgentSchedulesSearchResponse:
        """Search published schedules

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/agentschedules/search
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--agentschedules-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/agentschedules/search',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_alternativeshifts_settings(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftBuSettingsResponse:
        """Get alternative shifts settings for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:businessUnit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/settings',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_alternativeshifts_settings(
        self,
        *,
        business_unit_id: str,
        body: _schemas.UpdateAlternativeShiftBuSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftBuSettingsResponse:
        """Update alternative shifts settings for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/settings
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:businessUnit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/settings',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_alternativeshifts_trades_search(
        self,
        *,
        business_unit_id: str,
        body: _schemas.SearchAlternativeShiftTradesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuListAlternativeShiftTradesResponse:
        """List alternative shifts trades for a given management unit or agent

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/search
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:alternativeShift:view
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-trades-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/search',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_alternativeshifts_trades_search_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAlternativeShiftJobResponse:
        """Query the status of an alternative shift search trade operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/search/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:alternativeShift:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-trades-search-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/search/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_alternativeshifts_trade(
        self,
        *,
        business_unit_id: str,
        trade_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlternativeShiftTradeResponse:
        """Get an alternative shifts trade in a business unit for a given trade ID

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/{tradeId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:alternativeShift:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--alternativeshifts-trades--tradeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/alternativeshifts/trades/{tradeId}',
            path_params={'businessUnitId': business_unit_id, 'tradeId': trade_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_capacityplanning_longtermrequirements_automaticbestmethod_week_forecast(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LongTermRequirementsResponse:
        """Get the latest long term staffing requirements for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplanning/longtermrequirements/automaticbestmethod/weeks/{weekDateId}/forecasts/{forecastId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:longTermStaffing:view
        Query params: granularity
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplanning-longtermrequirements-automaticbestmethod-weeks--weekDateId--forecasts--forecastId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplanning/longtermrequirements/automaticbestmethod/weeks/{weekDateId}/forecasts/{forecastId}',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_capacityplanning_longtermrequirements_automaticbestmethod_week_forecast_forceregenerate(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LongTermRequirementsResponse:
        """Force regenerate the latest long term staffing requirements for a business unit

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplanning/longtermrequirements/automaticbestmethod/weeks/{weekDateId}/forecasts/{forecastId}/forceregenerate
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:longTermStaffing:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplanning-longtermrequirements-automaticbestmethod-weeks--weekDateId--forecasts--forecastId--forceregenerate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplanning/longtermrequirements/automaticbestmethod/weeks/{weekDateId}/forecasts/{forecastId}/forceregenerate',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_capacityplans(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlansListResponse:
        """Get list of capacity plans for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_capacityplans(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CapacityPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanResponse:
        """Create a new capacity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_capacityplans_bulk_remove(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CapacityPlanDeleteRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete capacity plans in a business unit

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/bulk/remove
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlan:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans-bulk-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/bulk/remove',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_capacityplans_forecast_uploadurls(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CapacityPlanForecastImportUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanForecastImportUploadResponse:
        """Creates signed upload URLs for importing hourly and daily forecasts for a capacity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/forecast/uploadurls
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlanForecast:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans-forecast-uploadurls
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/forecast/uploadurls',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_capacityplan(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanResponse:
        """Get a capacity plan

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_capacityplan(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        body: _schemas.UpdateCapacityPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanResponse:
        """Update a capacity plan configuration

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_capacityplan_copy(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        body: _schemas.CopyCapacityPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanResponse:
        """Copy a capacity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--copy
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/copy',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_capacityplan_forecast(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanForecastInputsResponse:
        """Get a capacity plan's forecast inputs

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/forecast
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlanForecastInputs:view
        Query params: granularity
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--forecast
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/forecast',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_capacityplan_requirement_generate(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanStaffingRequirementResult:
        """Regenerate requirements for capacity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/requirement/generate
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--requirement-generate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/requirement/generate',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_capacityplan_staffinggroupallocations(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanStaffingGroupAllocationsResponse:
        """Get a capacity plan's staffing group allocations

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocations
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlan:view
        Query params: granularity
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffinggroupallocations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocations',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_capacityplan_staffinggroupallocations(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        body: _schemas.CreateCapacityPlanStaffingGroupMetricChangeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanStaffingGroupMetricChangeResponse:
        """Create staffing group allocations for a capacity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocations
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffinggroupallocations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocations',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_capacityplan_staffinggroupallocationshistory(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete staffing group allocations history created for a capacity plan before the given date

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocationshistory
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:capacityPlan:edit
        Query params: beforeDateId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffinggroupallocationshistory
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocationshistory',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_capacityplan_staffinggroupallocationshistory_query(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        body: _schemas.QueryCapacityPlanStaffingGroupMetricChangeHistory | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanStaffingGroupMetricChangeHistoryListResponse:
        """Query staffing groups allocations history for a capacity plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocationshistory/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffinggroupallocationshistory-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffinggroupallocationshistory/query',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_capacityplan_staffingrequirements(
        self,
        *,
        business_unit_id: str,
        capacity_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CapacityPlanStaffingRequirementResult:
        """Get a capacity plan's staffing requirements

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffingrequirements
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:capacityPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--capacityplans--capacityPlanId--staffingrequirements
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/capacityplans/{capacityPlanId}/staffingrequirements',
            path_params={'businessUnitId': business_unit_id, 'capacityPlanId': capacity_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_decisionmetrics_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionMetricsUpdateJobResponse:
        """Gets the status of the given job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:decisionMetrics:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--decisionmetrics-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_decisionmetrics_update(
        self,
        *,
        business_unit_id: str,
        body: _schemas.DecisionMetricsUpdateJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionMetricsUpdateJobResponse:
        """Initiates the decision metrics update process

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/update
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:decisionMetrics:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--decisionmetrics-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/update',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_decisionmetrics_update_uploadurl(
        self,
        *,
        business_unit_id: str,
        body: _schemas.UploadUrlRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionMetricsUploadResponse:
        """Creates a signed upload URL for updating decision metrics

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/update/uploadurl
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:decisionMetrics:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--decisionmetrics-update-uploadurl
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/decisionmetrics/update/uploadurl',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_intraday(
        self,
        *,
        business_unit_id: str,
        body: _schemas.IntradayPlanningGroupRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncIntradayResponse:
        """Get intraday data for the given date for the requested planningGroupIds

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/intraday
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:intraday:view
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--intraday
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/intraday',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_intraday_planninggroups(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmIntradayPlanningGroupListing:
        """Get intraday planning groups for the given date

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/intraday/planninggroups
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:intraday:view
        Query params: date
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--intraday-planninggroups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/intraday/planninggroups',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_mainforecast_continuousforecast_session_export_forecast_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.AggregatedExportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AggregatedSessionExportJobResponse:
        """Create a session export job

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/forecast/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:mainForecastExportForecast:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-forecast-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/forecast/jobs',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_mainforecast_continuousforecast_session_export_forecast_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AggregatedSessionExportJobStatus | _schemas.AggregatedSessionExportJobResponse:
        """Get status of the session export job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/forecast/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:mainForecastExportForecast:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-forecast-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/forecast/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_mainforecast_continuousforecast_session_export_historical_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.AggregatedExportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AggregatedHistoricalExportJobResponse:
        """Create a historical export job

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/historical/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:mainForecastExportHistorical:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-historical-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/historical/jobs',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_mainforecast_continuousforecast_session_export_historical_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AggregatedHistoricalExportJobStatus | _schemas.AggregatedHistoricalExportJobResponse:
        """Get status of the historical export job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/historical/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:mainForecastExportHistorical:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-historical-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/historical/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_mainforecast_continuousforecast_session_export_snapshot_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.AggregatedExportSnapshotJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AggregatedSnapshotExportJobResponse:
        """Create a snapshot export job

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/snapshot/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:mainForecastExportSnapshot:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-snapshot-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/snapshot/jobs',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_mainforecast_continuousforecast_session_export_snapshot_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AggregatedSnapshotExportJobStatus | _schemas.AggregatedSnapshotExportJobResponse:
        """Get status of the snapshot export job

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/snapshot/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:mainForecastExportSnapshot:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--mainforecast-continuousforecast-session-export-snapshot-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/mainforecast/continuousforecast/session/export/snapshot/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_managementunits(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnitListing:
        """Get all authorized management units in the business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/managementunits
        OAuth Scopes: workforce-management, workforce-management:readonly
        Query params: feature, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--managementunits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/managementunits',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_minimumstaffing_settings(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinimumStaffingResponse:
        """Get minimum staffing settings for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/minimumstaffing/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:minimumStaffingSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--minimumstaffing-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/minimumstaffing/settings',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_minimumstaffing_settings(
        self,
        *,
        business_unit_id: str,
        body: _schemas.MinimumStaffingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinimumStaffingResponse:
        """Update minimum staffing settings for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/minimumstaffing/settings
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:minimumStaffingSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--minimumstaffing-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/minimumstaffing/settings',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_opportunities_bulk_add(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkAddOpportunitiesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkAddOpportunitiesResponse:
        """Bulk add opportunities

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/add
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:opportunities:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-bulk-add
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/add',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_opportunities_bulk_publish(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkOpportunitiesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkPublishOpportunitiesResponse:
        """Bulk publish opportunities

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/publish
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:opportunities:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-bulk-publish
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/publish',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_opportunities_bulk_remove(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkOpportunitiesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkRemoveOpportunitiesResponse:
        """Bulk remove opportunities

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/remove
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:opportunities:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-bulk-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/remove',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_opportunities_bulk_statuses_update(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkOpportunitiesStatusUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkOpportunitiesStatusUpdateResponse:
        """Bulk update opportunities status

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/statuses/update
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:opportunitiesStatuses:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-bulk-statuses-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/bulk/statuses/update',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_opportunities_enrollments_bulk_statuses_update(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkOpportunityEnrollmentsStatusUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkUpdateOpportunityEnrollmentsStatusResponse:
        """Bulk update enrollment status

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/enrollments/bulk/statuses/update
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:opportunitiesEnrollmentsStatuses:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-enrollments-bulk-statuses-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/enrollments/bulk/statuses/update',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_opportunities_enrollments_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryOpportunityEnrollmentsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryOpportunityEnrollmentsResponse:
        """Query enrollments

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/enrollments/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:opportunitiesEnrollmentsQuery:view
        Query params: expand, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-enrollments-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/enrollments/query',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_opportunities_externalactivities_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkOpportunitiesExternalActivitiesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryExternalActivityOpportunitiesResponse:
        """Query opportunities by external activity IDs

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/externalactivities/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:opportunitiesExternalActivitiesQuery:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-externalactivities-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/externalactivities/query',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_opportunities_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryOpportunitiesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryOpportunitiesResponse:
        """Query opportunities within the specified date range

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:opportunitiesQuery:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/query',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_opportunity(
        self,
        *,
        business_unit_id: str,
        opportunity_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpportunityResultWithAgentIds:
        """Get opportunity details

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/{opportunityId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:opportunity:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities--opportunityId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/{opportunityId}',
            path_params={'businessUnitId': business_unit_id, 'opportunityId': opportunity_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_opportunity(
        self,
        *,
        business_unit_id: str,
        opportunity_id: str,
        body: _schemas.PatchOpportunityRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpportunityResult:
        """Update the opportunity

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/{opportunityId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:opportunity:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--opportunities--opportunityId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/opportunities/{opportunityId}',
            path_params={'businessUnitId': business_unit_id, 'opportunityId': opportunity_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_planninggroups(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PlanningGroupList:
        """Gets list of planning groups

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view, wfm:intraday:view, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:schedule:view, wfm:shortTermForecast:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_planninggroups(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreatePlanningGroupRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PlanningGroup | _schemas.ServiceGoalTemplate:
        """Adds a new planning group

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups
        OAuth Scopes: workforce-management
        Permissions (ALL): routing:queue:view, wfm:planningGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_planninggroup(
        self,
        *,
        business_unit_id: str,
        planning_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PlanningGroup:
        """Get a planning group

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:planningGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups--planningGroupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}',
            path_params={'businessUnitId': business_unit_id, 'planningGroupId': planning_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_planninggroup(
        self,
        *,
        business_unit_id: str,
        planning_group_id: str,
        body: _schemas.UpdatePlanningGroupRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PlanningGroup:
        """Updates the planning group

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}
        OAuth Scopes: workforce-management
        Permissions (ALL): routing:queue:view, wfm:planningGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups--planningGroupId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}',
            path_params={'businessUnitId': business_unit_id, 'planningGroupId': planning_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_planninggroup(
        self,
        *,
        business_unit_id: str,
        planning_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes the planning group

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:planningGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--planninggroups--planningGroupId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/planninggroups/{planningGroupId}',
            path_params={'businessUnitId': business_unit_id, 'planningGroupId': planning_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_schedulebids(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBidListResponse:
        """Get list of schedule bids

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:scheduleBid:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_schedulebids(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateScheduleBid | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBid:
        """Create a new schedule bid

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBid:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_schedulebids_effectiveschedulesets(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryEffectiveScheduleSetsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentsEffectiveScheduleSetResponse:
        """Fetch all the agents with effective schedule set for the given BU

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/effectiveschedulesets
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:scheduleBid:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids-effectiveschedulesets
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/effectiveschedulesets',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_schedulebid(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBid:
        """Get a schedule bid

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:scheduleBid:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_schedulebid(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        body: _schemas.UpdateScheduleBid | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBid:
        """Update a schedule bid

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBid:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_schedulebid(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schedule bid

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBid:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_schedulebid_copy(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        body: _schemas.CopyScheduleBid | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBid:
        """Copy a schedule bid

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBid:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--copy
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/copy',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_schedulebid_groups(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        body: _schemas.ScheduleBidGroupCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBidGroupResponse:
        """Add a bid group in a given schedule bid

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBidGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_schedulebid_groups_summary(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBidGroupSummaryList:
        """Get summary of bid groups that belong to a schedule bid

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/summary
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:scheduleBidGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups-summary
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/summary',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_schedulebid_group(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBidGroupResponse:
        """Get a schedule bid group

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:scheduleBidGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_schedulebid_group(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        body: _schemas.ScheduleBidGroupUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleBidGroupResponse:
        """Update a schedule bid group by bid group Id

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBidGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_schedulebid_group(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schedule bid group by bid group Id

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBidGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_schedulebid_group_preferences(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdminAgentScheduleBidPreferenceResponse:
        """Get agents schedule bid preferences for a bid group

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}/preferences
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:scheduleBidGroup:view
        Query params: forceDownloadService, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId--preferences
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}/preferences',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_schedulebid_group_preferences(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        body: _schemas.AgentsBidAssignedScheduleSetOverrideRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdminAgentScheduleBidPreferenceResponse:
        """Overrides the assigned schedule bid for the specified agents

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}/preferences
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:scheduleBidGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--schedulebids--bidId--groups--bidGroupId--preferences
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/schedulebids/{bidId}/groups/{bidGroupId}/preferences',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_scheduler_settings(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuSchedulerSettingsResponse:
        """Get scheduler settings for a business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduler/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedulerSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--scheduler-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduler/settings',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_scheduler_settings(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuSchedulerSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuSchedulerSettingsResponse:
        """Update scheduler settings for a business unit

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduler/settings
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedulerSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--scheduler-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduler/settings',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_scheduling_runs(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuScheduleRunListing:
        """Get the list of scheduling runs

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedule:edit, wfm:schedule:generate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_scheduling_run(
        self,
        *,
        business_unit_id: str,
        run_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuScheduleRun:
        """Get a scheduling run

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedule:edit, wfm:schedule:generate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs--runId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}',
            path_params={'businessUnitId': business_unit_id, 'runId': run_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_scheduling_run(
        self,
        *,
        business_unit_id: str,
        run_id: str,
        body: _schemas.PatchBuScheduleRunRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Mark a schedule run as applied

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs--runId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}',
            path_params={'businessUnitId': business_unit_id, 'runId': run_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_scheduling_run(
        self,
        *,
        business_unit_id: str,
        run_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Cancel a scheduling run

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:generate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs--runId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}',
            path_params={'businessUnitId': business_unit_id, 'runId': run_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_scheduling_run_result(
        self,
        *,
        business_unit_id: str,
        run_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuRescheduleResult:
        """Get the result of a rescheduling operation

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}/result
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedule:edit, wfm:schedule:generate
        Query params: managementUnitIds, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--scheduling-runs--runId--result
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/scheduling/runs/{runId}/result',
            path_params={'businessUnitId': business_unit_id, 'runId': run_id},
            query=query,
            query_collection_formats={'managementUnitIds': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_servicegoaltemplates(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServiceGoalTemplateList:
        """Gets list of service goal templates

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:planningGroup:view, wfm:serviceGoalTemplate:view, wfm:shortTermForecast:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_servicegoaltemplates(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateServiceGoalTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServiceGoalTemplate:
        """Adds a new service goal template

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:serviceGoalTemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_servicegoaltemplate(
        self,
        *,
        business_unit_id: str,
        service_goal_template_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServiceGoalTemplate:
        """Get a service goal template

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:serviceGoalTemplate:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates--serviceGoalTemplateId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}',
            path_params={'businessUnitId': business_unit_id, 'serviceGoalTemplateId': service_goal_template_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_servicegoaltemplate(
        self,
        *,
        business_unit_id: str,
        service_goal_template_id: str,
        body: _schemas.UpdateServiceGoalTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServiceGoalTemplate:
        """Updates a service goal template

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:serviceGoalTemplate:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates--serviceGoalTemplateId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}',
            path_params={'businessUnitId': business_unit_id, 'serviceGoalTemplateId': service_goal_template_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_servicegoaltemplate(
        self,
        *,
        business_unit_id: str,
        service_goal_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a service goal template

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:serviceGoalTemplate:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--servicegoaltemplates--serviceGoalTemplateId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/servicegoaltemplates/{serviceGoalTemplateId}',
            path_params={'businessUnitId': business_unit_id, 'serviceGoalTemplateId': service_goal_template_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_shifttrading_trades_evaluate_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.EvaluateShiftTradeListJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeEvaluateTradesBuJobResponse:
        """Queries and evaluates against shift trade configuration shift trades in a management unit per week

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-evaluate-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_shifttrading_trades_evaluate_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeEvaluateTradesBuJobResponse:
        """View results of the evaluate shift trades in a management unit per week operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-evaluate-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/evaluate/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_shifttrading_trades_query_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryShiftTradeListJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeQueryTradesBuJobResponse:
        """Queries shift trades in a management unit per user

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/query/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-query-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/query/jobs',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_shifttrading_trades_query_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeQueryTradesBuJobResponse:
        """View results of the query shift trades in a management unit per user operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/query/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-query-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/query/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_shifttrading_trades_state_bulk_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BulkUpdateShiftTradeListJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeBulkUpdateTradeStateBuJobResponse:
        """Bulk update multiple trade states. Permits a supervisor to approve or deny multiple trades.

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/state/bulk/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shiftTradeRequest:edit
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-state-bulk-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/state/bulk/jobs',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_shifttrading_trades_state_bulk_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeBulkUpdateTradeStateBuJobResponse:
        """View results of bulk update trades states operation. Only the user who started the operation can query the status.

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/state/bulk/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-trades-state-bulk-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/trades/state/bulk/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_shifttrading_unmatched_search_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.SearchUnmatchedShiftTradeListJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeSearchUnmatchedTradesBuJobResponse:
        """Start an async job to find potential shift trade matches for the current receiving user

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-unmatched-search-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_shifttrading_unmatched_search_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeSearchUnmatchedTradesBuJobResponse:
        """View result of potential shift trade matches for the current user. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-unmatched-search-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/unmatched/search/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_shifttrading_weeks_summary_jobs(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryWeekSummaryListJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeQueryWeekSummariesBuJobResponse:
        """Retrieves the summary of shift trades in a matched state per week

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-weeks-summary-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_shifttrading_weeks_summary_job(
        self,
        *,
        business_unit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeQueryWeekSummariesBuJobResponse:
        """View results of the retrieve the summary of shift trades in a matched state per week operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--shifttrading-weeks-summary-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/shifttrading/weeks/summary/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_staffinggroups(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaffingGroupListing:
        """Gets a list of staffing groups

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:staffingGroup:view
        Query params: managementUnitId, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_staffinggroups(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateStaffingGroupRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaffingGroupResponse:
        """Creates a new staffing group

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:staffingGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_staffinggroups_planninggroups_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryPlanningGroupToStaffingGroupsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PlanningGroupToStaffingGroupsListing:
        """Gets a list of planning group to staffing groups list association

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/planninggroups/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:staffingGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups-planninggroups-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/planninggroups/query',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_staffinggroups_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryUserStaffingGroupListRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserStaffingGroupListing:
        """Gets staffing group associations for a list of user IDs

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:staffingGroup:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/query',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_staffinggroup(
        self,
        *,
        business_unit_id: str,
        staffing_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaffingGroupResponse:
        """Gets a staffing group

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:staffingGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups--staffingGroupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}',
            path_params={'businessUnitId': business_unit_id, 'staffingGroupId': staffing_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_staffinggroup(
        self,
        *,
        business_unit_id: str,
        staffing_group_id: str,
        body: _schemas.UpdateStaffingGroupRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaffingGroupResponse:
        """Updates a staffing group

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:staffingGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups--staffingGroupId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}',
            path_params={'businessUnitId': business_unit_id, 'staffingGroupId': staffing_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_staffinggroup(
        self,
        *,
        business_unit_id: str,
        staffing_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a staffing group

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:staffingGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--staffinggroups--staffingGroupId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/staffinggroups/{staffingGroupId}',
            path_params={'businessUnitId': business_unit_id, 'staffingGroupId': staffing_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_timeofflimits(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitListing:
        """Gets a list of time-off limit objects

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view, wfm:timeOffPlan:view
        Query params: managementUnitId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_timeofflimits(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuCreateTimeOffLimitRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitResponse:
        """Creates a new time-off limit object

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_timeofflimits_values_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryTimeOffLimitValuesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitValuesResponse:
        """Retrieves time-off limit related values based on a given set of filters. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/query instead

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/values/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits-values-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/values/query',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_timeofflimit(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitResponse:
        """Gets a time-off limit object

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_timeofflimit(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a time-off limit object

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_timeofflimit_granularityconversion(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.BuConvertTimeOffLimitGranularityJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuConvertTimeOffLimitGranularityJobResponse:
        """Converts existing time-off limit to another granularity.

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:convertGranularity
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--granularityconversion
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_timeofflimit_granularityconversion_jobs(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuConvertTimeOffGranularityLimitJobListing:
        """Query the list of convert time-off limit granularity job operation.

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:convertGranularity
        Query params: statuses
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--granularityconversion-jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion/jobs',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_timeofflimit_granularityconversion_job(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuConvertTimeOffLimitGranularityJobResponse:
        """Query the convert time-off limit granularity job operation. Only the user who started the operation can query the status.

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:convertGranularity
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--granularityconversion-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/granularityconversion/jobs/{jobId}',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_workforcemanagement_businessunit_timeofflimit_values(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.BuSetTimeOffLimitValuesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitResponse:
        """Sets daily values for a date range of time-off limit object

        PUT /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--values
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_timeofflimit_values_import(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.BuImportTimeOffLimitValuesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitResponse:
        """Starts importing the uploaded time-off limit values

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/import
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--values-import
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/import',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_timeofflimit_values_import_uploadurl(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.BuTimeOffLimitValuesImportUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuImportTimeOffLimitValuesUploadResponse:
        """Creates a signed upload URL for importing values into time-off limit

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/import/uploadurl
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--values-import-uploadurl
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/import/uploadurl',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_timeofflimit_values_query(
        self,
        *,
        business_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.QueryTimeOffLimitValuesForGranularityRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffLimitValuesForGranularityResponse:
        """Retrieves time-off limit related values based on a given set of filters.

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeofflimits--timeOffLimitId--values-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/query',
            path_params={'businessUnitId': business_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_timeoffplans(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffPlanListing:
        """Gets a list of time-off plans

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffPlan:view
        Query params: managementUnitId, forceDownloadService, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_timeoffplans(
        self,
        *,
        business_unit_id: str,
        body: _schemas.BuCreateTimeOffPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffPlanResponse:
        """Creates a new time-off plan

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffPlan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_timeoffplan(
        self,
        *,
        business_unit_id: str,
        time_off_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffPlanResponse:
        """Gets a time-off plan

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffPlan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans--timeOffPlanId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}',
            path_params={'businessUnitId': business_unit_id, 'timeOffPlanId': time_off_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_timeoffplan(
        self,
        *,
        business_unit_id: str,
        time_off_plan_id: str,
        body: _schemas.BuUpdateTimeOffPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuTimeOffPlanResponse:
        """Updates a time-off plan

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffPlan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans--timeOffPlanId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}',
            path_params={'businessUnitId': business_unit_id, 'timeOffPlanId': time_off_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_timeoffplan(
        self,
        *,
        business_unit_id: str,
        time_off_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a time-off plan

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffPlan:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--timeoffplans--timeOffPlanId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId}',
            path_params={'businessUnitId': business_unit_id, 'timeOffPlanId': time_off_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_unavailabletimes_schedules_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryAgentScheduleUnavailableTimesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryAgentScheduleUnavailableTimesResponse:
        """Get agent schedule generation unavailable times

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/unavailabletimes/schedules/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:unavailableTimes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--unavailabletimes-schedules-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/unavailabletimes/schedules/query',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_unavailabletimes_settings_query(
        self,
        *,
        business_unit_id: str,
        body: _schemas.QueryAvailabilityManagementUnitsSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryAvailabilityManagementUnitsSettingsResponse:
        """Query availability management units settings

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/unavailabletimes/settings/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:managementUnit:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--unavailabletimes-settings-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/unavailabletimes/settings/query',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_users(
        self,
        *,
        business_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuUserListing:
        """Get users in the business unit

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/users
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view
        Query params: managementUnitIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/users',
            path_params={'businessUnitId': business_unit_id},
            query=query,
            query_collection_formats={'managementUnitIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_shorttermforecasts(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuShortTermForecastListing:
        """Get short term forecasts

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedule:generate, wfm:shortTermForecast:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_shorttermforecasts_generate(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        body: _schemas.GenerateBuForecastRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncForecastOperationResult:
        """Generate a short term forecast

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/generate
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shortTermForecast:add
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts-generate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/generate',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_shorttermforecasts_import(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        body: _schemas.WfmProcessUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportForecastResponse:
        """Starts importing the uploaded short term forecast

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/import
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shortTermForecast:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts-import
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/import',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_shorttermforecasts_import_uploadurl(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        body: _schemas.UploadUrlRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportForecastUploadResponse:
        """Creates a signed upload URL for importing a short term forecast

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/import/uploadurl
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shortTermForecast:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts-import-uploadurl
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/import/uploadurl',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_shorttermforecast(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuShortTermForecast:
        """Get a short term forecast

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shortTermForecast:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_week_shorttermforecast(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a short term forecast

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shortTermForecast:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_shorttermforecast_copy(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        body: _schemas.CopyBuForecastRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncForecastOperationResult:
        """Copy a short term forecast

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shortTermForecast:add
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--copy
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/copy',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_shorttermforecast_data(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuForecastResultResponse:
        """Get the result of a short term forecast calculation

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/data
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shortTermForecast:view
        Query params: weekNumber, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--data
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/data',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_shorttermforecast_generationresults(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuForecastGenerationResult:
        """Gets the forecast generation results

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/generationresults
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shortTermForecast:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--generationresults
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/generationresults',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_shorttermforecast_longtermforecastdata(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LongTermForecastResultResponse:
        """Get the result of a long term forecast calculation

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/longtermforecastdata
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shortTermForecast:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--longtermforecastdata
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/longtermforecastdata',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_shorttermforecast_planninggroups(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ForecastPlanningGroupsResponse:
        """Gets the forecast planning group snapshot

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/planninggroups
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view, wfm:shortTermForecast:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--planninggroups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/planninggroups',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_shorttermforecast_staffingrequirement(
        self,
        *,
        business_unit_id: str,
        week_date_id: str,
        forecast_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuForecastStaffingRequirementsResultResponse:
        """Get the staffing requirement by planning group for a forecast

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/staffingrequirement
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:staffingRequirement:view
        Query params: weekNumbers, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekDateId--shorttermforecasts--forecastId--staffingrequirement
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekDateId}/shorttermforecasts/{forecastId}/staffingrequirement',
            path_params={'businessUnitId': business_unit_id, 'weekDateId': week_date_id, 'forecastId': forecast_id},
            query=query,
            query_collection_formats={'weekNumbers': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_schedules(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuScheduleListing:
        """Get the list of week schedules for the specified week

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: earliestWeekDate, latestWeekDate, includeOnlyPublished, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_schedules(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        body: _schemas.BuCreateBlankScheduleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuScheduleMetadata:
        """Create a blank schedule

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_schedules_generate(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        body: _schemas.BuGenerateScheduleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncScheduleRunResponse:
        """Generate a schedule

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/generate
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:generate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules-generate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/generate',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_schedules_import(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        body: _schemas.WfmProcessUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleUploadProcessingResponse:
        """Starts processing a schedule import

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/import
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules-import
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/import',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_schedules_import_uploadurl(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        body: _schemas.UploadUrlRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportScheduleUploadResponse:
        """Creates a signed upload URL for importing a schedule

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/import/uploadurl
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules-import-uploadurl
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/import/uploadurl',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_schedule(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuScheduleMetadata:
        """Get the metadata for the schedule, describing which management units and agents are in the scheduleSchedule data can then be loaded with the query route

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_week_schedule(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncScheduleResponse | None:
        """Delete a schedule

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_schedule_agentschedules_query(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.BuQueryAgentSchedulesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncAgentSchedulesQueryResponse:
        """Loads agent schedule data from the schedule. Used in combination with the metadata route

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/agentschedules/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--agentschedules-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/agentschedules/query',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_schedule_copy(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.BuCopyScheduleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncScheduleResponse:
        """Copy a schedule

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--copy
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/copy',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_schedule_generationresults(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleGenerationResult:
        """Get the generation results for a generated schedule

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/generationresults
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--generationresults
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/generationresults',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_schedule_headcountforecast(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuHeadcountForecastResponse:
        """Get the headcount forecast by planning group for the schedule

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/headcountforecast
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: forceDownload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--headcountforecast
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/headcountforecast',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_schedule_history_agent(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAgentScheduleHistoryResponse:
        """Loads agent's schedule history.

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/history/agents/{agentId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--history-agents--agentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/history/agents/{agentId}',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id, 'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_schedule_performancepredictions(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformancePredictionResponse:
        """Get the performance prediction for the associated schedule

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--performancepredictions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_schedule_performancepredictions_recalculations(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.WfmProcessUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformancePredictionRecalculationResponse:
        """Request a daily recalculation of the performance prediction for the associated schedule

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--performancepredictions-recalculations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_schedule_performancepredictions_recalculations_uploadurl(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.UploadUrlRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformancePredictionRecalculationUploadResponse:
        """Upload daily activity changes to be able to request a performance prediction recalculation

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations/uploadurl
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--performancepredictions-recalculations-uploadurl
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations/uploadurl',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_week_schedule_performancepredictions_recalculation(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        recalculation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PerformancePredictionRecalculationResponse:
        """Get recalculated performance prediction result

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations/{recalculationId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--performancepredictions-recalculations--recalculationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/performancepredictions/recalculations/{recalculationId}',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id, 'recalculationId': recalculation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_schedule_reschedule(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.BuRescheduleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncScheduleRunResponse:
        """Start a rescheduling run

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/reschedule
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:generate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--reschedule
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/reschedule',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_schedule_update(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.ProcessScheduleUpdateUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncScheduleResponse:
        """Starts processing a schedule update

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/update
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/update',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_week_schedule_update_uploadurl(
        self,
        *,
        business_unit_id: str,
        week_id: str,
        schedule_id: str,
        body: _schemas.UploadUrlRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdateScheduleUploadResponse:
        """Creates a signed upload URL for updating a schedule

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/update/uploadurl
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--weeks--weekId--schedules--scheduleId--update-uploadurl
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/weeks/{weekId}/schedules/{scheduleId}/update/uploadurl',
            path_params={'businessUnitId': business_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_workplanbids(
        self,
        *,
        business_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidListResponse:
        """Get list of work plan bids

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanBid:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids',
            path_params={'businessUnitId': business_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_workplanbids(
        self,
        *,
        business_unit_id: str,
        body: _schemas.CreateWorkPlanBid | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBid:
        """Create a new work plan bid

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBid:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids',
            path_params={'businessUnitId': business_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_workplanbid(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBid:
        """Get a work plan bid

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanBid:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_workplanbid(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        body: _schemas.UpdateWorkPlanBid | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBid:
        """Update work plan bid

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBid:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_workplanbid(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a work plan bid

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBid:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_workplanbid_copy(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        body: _schemas.CopyWorkPlanBid | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBid:
        """Copy a work plan bid

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBid:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--copy
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/copy',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_businessunit_workplanbid_groups(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        body: _schemas.WorkPlanBidGroupCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidGroupResponse:
        """Add a bid group in a given work plan bid

        POST /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBidGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_workplanbid_groups_summary(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidGroupSummaryList:
        """Get summary of bid groups that belong to a work plan bid

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/summary
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanBidGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups-summary
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/summary',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_workplanbid_group(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidGroupResponse:
        """Get a bid group by bid group Id

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanBidGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_workplanbid_group(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        body: _schemas.WorkPlanBidGroupUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidGroupResponse:
        """Update a bid group by bid group Id

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBidGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_businessunit_workplanbid_group(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a bid group by bid group Id

        DELETE /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBidGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_businessunit_workplanbid_group_preferences(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdminAgentWorkPlanPreferenceResponse:
        """Gets the work plan preferences of all the agents in the work plan bid group

        GET /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}/preferences
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanBidGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId--preferences
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}/preferences',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_businessunit_workplanbid_group_preferences(
        self,
        *,
        business_unit_id: str,
        bid_id: str,
        bid_group_id: str,
        body: _schemas.AgentsBidAssignedWorkPlanOverrideRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AdminAgentWorkPlanPreferenceResponse:
        """Overrides the assigned work plan for the specified agents

        PATCH /api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}/preferences
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBidGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-businessunits--businessUnitId--workplanbids--bidId--groups--bidGroupId--preferences
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/businessunits/{businessUnitId}/workplanbids/{bidId}/groups/{bidGroupId}/preferences',
            path_params={'businessUnitId': business_unit_id, 'bidId': bid_id, 'bidGroupId': bid_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_calendar_data_ics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Get ics formatted calendar based on shareable link

        GET /api/v2/workforcemanagement/calendar/data/ics
        Query params: calendarId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-calendar-data-ics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/calendar/data/ics',
            query=query,
            accept='text/calendar',
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_calendar_url_ics(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CalendarUrlResponse:
        """Get existing calendar link for the current user

        GET /api/v2/workforcemanagement/calendar/url/ics
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:agentSchedule:sync, wfm:agentSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-calendar-url-ics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/calendar/url/ics',
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_calendar_url_ics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CalendarUrlResponse:
        """Create a newly generated calendar link for the current user; if the current user has previously generated one, the generated link will be returned

        POST /api/v2/workforcemanagement/calendar/url/ics
        OAuth Scopes: workforce-management
        Permissions (ALL): wfm:agentSchedule:sync, wfm:agentSchedule:view
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-calendar-url-ics
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/calendar/url/ics',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_calendar_url_ics(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Disable generated calendar link for the current user

        DELETE /api/v2/workforcemanagement/calendar/url/ics
        OAuth Scopes: workforce-management
        Permissions (ALL): wfm:agentSchedule:sync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-calendar-url-ics
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/calendar/url/ics',
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_historicaldata_bulk_remove_jobs(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoricalImportOverallDeleteStatusResponse:
        """Retrieves all delete job status for historical data

        GET /api/v2/workforcemanagement/historicaldata/bulk/remove/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-historicaldata-bulk-remove-jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/historicaldata/bulk/remove/jobs',
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_historicaldata_bulk_remove_jobs(
        self,
        *,
        body: _schemas.HistoricalImportDeleteFilesJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoricalImportDeleteFilesJobResponse:
        """Delete the list of the historical data import entries

        POST /api/v2/workforcemanagement/historicaldata/bulk/remove/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-historicaldata-bulk-remove-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/historicaldata/bulk/remove/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_historicaldata_bulk_remove_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoricalImportDeleteFilesJobResponse:
        """Retrieves delete job status for historical data imports associated with the job id

        GET /api/v2/workforcemanagement/historicaldata/bulk/remove/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-historicaldata-bulk-remove-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/historicaldata/bulk/remove/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_historicaldata_importstatus(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoricalImportStatusListing:
        """Retrieves status of the historical data imports of the organization

        GET /api/v2/workforcemanagement/historicaldata/importstatus
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-historicaldata-importstatus
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/historicaldata/importstatus',
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_historicaldata_importstatus_job_id(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoricalImportStatusJobResponse:
        """Retrieves status of the historical data imports associated with job id

        GET /api/v2/workforcemanagement/historicaldata/importstatus/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-historicaldata-importstatus--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/historicaldata/importstatus/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_historicaldata_validate(
        self,
        *,
        body: _schemas.ValidationServiceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ValidationServiceAsyncResponse:
        """Trigger validation process for historical import

        POST /api/v2/workforcemanagement/historicaldata/validate
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-historicaldata-validate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/historicaldata/validate',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_integrations_hris(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmIntegrationListing:
        """Get integrations

        GET /api/v2/workforcemanagement/integrations/hris
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-integrations-hris
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/integrations/hris',
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_integrations_hris_timeofftypes_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HrisTimeOffTypesJobResponse:
        """Query the results of time off types job

        GET /api/v2/workforcemanagement/integrations/hris/timeofftypes/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-integrations-hris-timeofftypes-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/integrations/hris/timeofftypes/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_integrations_hri_timeofftypes_jobs(
        self,
        *,
        hris_integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HrisTimeOffTypesResponse:
        """Get list of time off types configured in integration

        POST /api/v2/workforcemanagement/integrations/hris/{hrisIntegrationId}/timeofftypes/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-integrations-hris--hrisIntegrationId--timeofftypes-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/integrations/hris/{hrisIntegrationId}/timeofftypes/jobs',
            path_params={'hrisIntegrationId': hris_integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunits(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnitListing:
        """Get management units

        GET /api/v2/workforcemanagement/managementunits
        OAuth Scopes: workforce-management, workforce-management:readonly
        Query params: pageSize, pageNumber, expand, feature, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunits(
        self,
        *,
        body: _schemas.CreateManagementUnitApiRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnit:
        """Add a management unit

        POST /api/v2/workforcemanagement/managementunits
        OAuth Scopes: workforce-management
        Permissions (ALL): wfm:managementUnit:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunits_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnitListing:
        """Get management units across divisions

        GET /api/v2/workforcemanagement/managementunits/divisionviews
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:managementUnit:search
        Query params: divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/divisionviews',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit(
        self,
        *,
        management_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnit:
        """Get management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentShiftTradeRequest:participate, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:planningGroup:add, wfm:planningGroup:delete, wfm:planningGroup:edit, wfm:planningGroup:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:serviceGoalTemplate:add, wfm:serviceGoalTemplate:delete, wfm:serviceGoalTemplate:edit, wfm:serviceGoalTemplate:view, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:shrinkage:view, wfm:staffingGroup:add, wfm:staffingGroup:delete, wfm:staffingGroup:edit, wfm:staffingGroup:view, wfm:timeOffLimit:add, wfm:timeOffLimit:delete, wfm:timeOffLimit:edit, wfm:timeOffLimit:view, wfm:timeOffPlan:add, wfm:timeOffPlan:delete, wfm:timeOffPlan:edit, wfm:timeOffPlan:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_managementunit(
        self,
        *,
        management_unit_id: str,
        body: _schemas.UpdateManagementUnitRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnit:
        """Update the requested management unit

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:managementUnit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_managementunit(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete management unit

        DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:managementUnit:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_activitycodes(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivityCodeContainer:
        """Deprecated: Instead use /api/v2/workforcemanagement/businessunits/{businessUnitId}/activitycodes. Get the list of activity codes

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/activitycodes
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:activityCode:add, wfm:activityCode:delete, wfm:activityCode:edit, wfm:activityCode:view, wfm:agent:edit, wfm:agent:view, wfm:agentSchedule:view, wfm:agentSchedulingPreferences:edit, wfm:agentSchedulingPreferencesQuery:view, wfm:agentSchedulingPreferencesSettings:view, wfm:agentTimeOffRequest:submit, wfm:businessUnit:add, wfm:businessUnit:delete, wfm:businessUnit:edit, wfm:businessUnit:view, wfm:historicalAdherence:view, wfm:intraday:view, wfm:managementUnit:add, wfm:managementUnit:delete, wfm:managementUnit:edit, wfm:managementUnit:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:add, wfm:schedule:delete, wfm:schedule:edit, wfm:schedule:generate, wfm:schedule:view, wfm:schedulingPreferencesQuery:view, wfm:schedulingPreferencesSchedulesQuery:view, wfm:schedulingPreferencesSettings:edit, wfm:schedulingPreferencesSettings:view, wfm:schedulingPreferencesSettingsQuery:view, wfm:shortTermForecast:add, wfm:shortTermForecast:delete, wfm:shortTermForecast:edit, wfm:shortTermForecast:view, wfm:shrinkage:view, wfm:timeOffRequest:add, wfm:timeOffRequest:edit, wfm:timeOffRequest:view, wfm:workPlan:add, wfm:workPlan:delete, wfm:workPlan:edit, wfm:workPlan:view, wfm:workPlanRotation:add, wfm:workPlanRotation:delete, wfm:workPlanRotation:edit, wfm:workPlanRotation:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--activitycodes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/activitycodes',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_adherence(
        self,
        *,
        management_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserScheduleAdherenceListing:
        """Get a list of user schedule adherence records for the requested management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/adherence
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:realtimeAdherence:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--adherence
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/adherence',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_managementunit_agents(
        self,
        *,
        management_unit_id: str,
        body: _schemas.UpdateMuAgentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update agent configurations

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--agents
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_managementunit_agents_workplans_bulk(
        self,
        *,
        management_unit_id: str,
        body: _schemas.UpdateMuAgentWorkPlansBatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdateMuAgentWorkPlansBatchResponse:
        """Updates agent work plan configuration

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/workplans/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--agents-workplans-bulk
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/workplans/bulk',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_agents_workplans_query(
        self,
        *,
        management_unit_id: str,
        body: _schemas.GetAgentsWorkPlansRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentsWorkPlansResponse:
        """Get agents work plans configuration

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/workplans/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlan:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--agents-workplans-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/workplans/query',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_agent(
        self,
        *,
        management_unit_id: str,
        agent_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmAgent:
        """Get data for agent in the management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/{agentId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view
        Query params: excludeCapabilities, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--agents--agentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/{agentId}',
            path_params={'managementUnitId': management_unit_id, 'agentId': agent_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_agent_shifttrades(
        self,
        *,
        management_unit_id: str,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeListResponse:
        """Gets all the shift trades for a given agent

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/{agentId}/shifttrades
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--agents--agentId--shifttrades
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/agents/{agentId}/shifttrades',
            path_params={'managementUnitId': management_unit_id, 'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_agentschedules_search(
        self,
        *,
        management_unit_id: str,
        body: _schemas.BuSearchAgentSchedulesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BuAsyncAgentSchedulesSearchResponse:
        """Query published schedules for given given time range for set of users

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/agentschedules/search
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--agentschedules-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/agentschedules/search',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_decisionmetrics(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionMetricsResponse:
        """Gets the decision metrics of all user in given management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/decisionmetrics
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:decisionMetrics:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--decisionmetrics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/decisionmetrics',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_historicaladherencequery(
        self,
        *,
        management_unit_id: str,
        body: _schemas.WfmHistoricalAdherenceQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalAdherenceResponse:
        """Request a historical adherence report

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/historicaladherencequery
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:historicalAdherence:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--historicaladherencequery
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/historicaladherencequery',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_move(
        self,
        *,
        management_unit_id: str,
        body: _schemas.MoveManagementUnitRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MoveManagementUnitResponse:
        """Move the requested management unit to a new business unit

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/move
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:managementUnit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--move
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/move',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_schedules_search(
        self,
        *,
        management_unit_id: str,
        body: _schemas.UserListScheduleRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserScheduleContainer:
        """Query published schedules for given given time range for set of users

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/schedules/search
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--schedules-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/schedules/search',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_selfschedule_settings(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleManagementUnitSettings:
        """Get admin self-scheduling settings for a management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/selfschedule/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:selfScheduleSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--selfschedule-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/selfschedule/settings',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_managementunit_selfschedule_settings(
        self,
        *,
        management_unit_id: str,
        body: _schemas.SelfScheduleManagementUnitSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleManagementUnitSettings:
        """Update admin self-scheduling settings for a management unit

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/selfschedule/settings
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:selfScheduleSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--selfschedule-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/selfschedule/settings',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_shifttrades_matched(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeMatchesSummaryResponse:
        """Gets a summary of all shift trades in the matched state

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/shifttrades/matched
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--shifttrades-matched
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/shifttrades/matched',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_shifttrades_users(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmUserEntityListing:
        """Gets list of users available for whom you can send direct shift trade requests

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/shifttrades/users
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--shifttrades-users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/shifttrades/users',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_shrinkage_jobs(
        self,
        *,
        management_unit_id: str,
        body: _schemas.WfmHistoricalShrinkageRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalShrinkageResponse:
        """Request a historical shrinkage report

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/shrinkage/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shrinkage:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--shrinkage-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/shrinkage/jobs',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_timeofflimits(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffLimitListing:
        """Gets a list of time off limit objects under management unit.

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view, wfm:timeOffPlan:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_timeofflimits(
        self,
        *,
        management_unit_id: str,
        body: _schemas.CreateTimeOffLimitRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffLimit:
        """Creates a new time off limit object under management unit.

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_timeofflimits_values_query(
        self,
        *,
        management_unit_id: str,
        body: _schemas.QueryTimeOffLimitValuesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryTimeOffLimitValuesResponse:
        """Retrieves time off limit related values based on a given set of filters. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId}/values/query instead

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/values/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits-values-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/values/query',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_timeofflimit(
        self,
        *,
        management_unit_id: str,
        time_off_limit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffLimit:
        """Gets a time off limit object

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffLimit:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits--timeOffLimitId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}',
            path_params={'managementUnitId': management_unit_id, 'timeOffLimitId': time_off_limit_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_managementunit_timeofflimit(
        self,
        *,
        management_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.UpdateTimeOffLimitRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffLimit:
        """Updates a time off limit object.

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits--timeOffLimitId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}',
            path_params={'managementUnitId': management_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_managementunit_timeofflimit(
        self,
        *,
        management_unit_id: str,
        time_off_limit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a time off limit object. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeofflimits/{timeOffLimitId} instead

        DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits--timeOffLimitId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}',
            path_params={'managementUnitId': management_unit_id, 'timeOffLimitId': time_off_limit_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_workforcemanagement_managementunit_timeofflimit_values(
        self,
        *,
        management_unit_id: str,
        time_off_limit_id: str,
        body: _schemas.SetTimeOffLimitValuesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffLimit:
        """Sets daily values for a date range of time off limit object

        PUT /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}/values
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffLimit:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-workforcemanagement-managementunits--managementUnitId--timeofflimits--timeOffLimitId--values
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeofflimits/{timeOffLimitId}/values',
            path_params={'managementUnitId': management_unit_id, 'timeOffLimitId': time_off_limit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_timeoffplans(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffPlanListing:
        """Gets a list of time off plans. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans instead

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffPlan:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_timeoffplans(
        self,
        *,
        management_unit_id: str,
        body: _schemas.CreateTimeOffPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffPlan:
        """Creates a new time off plan. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans instead

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffPlan:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_timeoffplan(
        self,
        *,
        management_unit_id: str,
        time_off_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffPlan:
        """Gets a time off plan. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId} instead

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffPlan:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans--timeOffPlanId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}',
            path_params={'managementUnitId': management_unit_id, 'timeOffPlanId': time_off_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_managementunit_timeoffplan(
        self,
        *,
        management_unit_id: str,
        time_off_plan_id: str,
        body: _schemas.UpdateTimeOffPlanRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffPlan:
        """Updates a time off plan. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId} instead

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffPlan:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans--timeOffPlanId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}',
            path_params={'managementUnitId': management_unit_id, 'timeOffPlanId': time_off_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_managementunit_timeoffplan(
        self,
        *,
        management_unit_id: str,
        time_off_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a time off plan. Deprecated: Use /api/v2/workforcemanagement/businessunits/{businessUnitId}/timeoffplans/{timeOffPlanId} instead

        DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffPlan:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffplans--timeOffPlanId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffplans/{timeOffPlanId}',
            path_params={'managementUnitId': management_unit_id, 'timeOffPlanId': time_off_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_timeoffrequests(
        self,
        *,
        management_unit_id: str,
        body: _schemas.CreateAdminTimeOffRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestList:
        """Create a new time off request

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffRequest:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_timeoffrequests_evaluate_jobs(
        self,
        *,
        management_unit_id: str,
        body: _schemas.EvaluateTimeOffRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluateTimeOffJobResponse:
        """Evaluate a list of time-off requests for auto-approval

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/evaluate/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffRequest:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests-evaluate-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/evaluate/jobs',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_timeoffrequests_integrationstatus_query(
        self,
        *,
        management_unit_id: str,
        body: _schemas.QueryTimeOffIntegrationStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserTimeOffIntegrationStatusResponseListing:
        """Retrieves integration statuses for a list of time off requests

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/integrationstatus/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests-integrationstatus-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/integrationstatus/query',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_timeoffrequests_query(
        self,
        *,
        management_unit_id: str,
        body: _schemas.TimeOffRequestQueryBody | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestListing:
        """Fetches time off requests matching the conditions specified in the request body

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Query params: forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/query',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_timeoffrequests_waitlistpositions_query(
        self,
        *,
        management_unit_id: str,
        body: _schemas.QueryWaitlistPositionsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WaitlistPositionListing:
        """Retrieves daily waitlist position for a list of time off requests

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/waitlistpositions/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests-waitlistpositions-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/waitlistpositions/query',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_managementunit_timeoffrequest_user_integrationstatus(
        self,
        *,
        management_unit_id: str,
        time_off_request_id: str,
        user_id: str,
        body: _schemas.SetTimeOffIntegrationStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserTimeOffIntegrationStatusResponse:
        """Set integration status for a time off request.

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/{timeOffRequestId}/users/{userId}/integrationstatus
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffRequest:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--timeoffrequests--timeOffRequestId--users--userId--integrationstatus
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/timeoffrequests/{timeOffRequestId}/users/{userId}/integrationstatus',
            path_params={'managementUnitId': management_unit_id, 'timeOffRequestId': time_off_request_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_managementunit_unavailabletimes_settings(
        self,
        *,
        management_unit_id: str,
        body: _schemas.UpdateManagementUnitsSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnitAvailabilitySettingsResponse:
        """Update management unit availability settings

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/unavailabletimes/settings
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:managementUnit:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--unavailabletimes-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/unavailabletimes/settings',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_users(
        self,
        *,
        management_unit_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmUserEntityListing:
        """Get users in the management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/users
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view, wfm:historicalAdherence:view, wfm:publishedSchedule:view, wfm:realtimeAdherence:view, wfm:schedule:view, wfm:staffingGroup:view, wfm:timeOffRequest:view, wfm:workPlan:view, wfm:workPlanRotation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users',
            path_params={'managementUnitId': management_unit_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_user_timeoffbalance_jobs(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        body: _schemas.TimeOffBalanceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffBalancesResponse:
        """Query time off balances for a given user for specified activity code and dates

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffbalance/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffbalance-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffbalance/jobs',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_user_timeoffrequests(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestList:
        """Get a list of time off requests for a given user

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_user_timeoffrequests_estimate(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        body: _schemas.EstimateAvailableTimeOffRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EstimateAvailableTimeOffResponse:
        """Estimates available time off for an agent

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/estimate
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Query params: includeOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests-estimate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/estimate',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_user_timeoffrequest(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        time_off_request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestResponse:
        """Get a time off request

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests--timeOffRequestId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id, 'timeOffRequestId': time_off_request_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_managementunit_user_timeoffrequest(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        time_off_request_id: str,
        body: _schemas.AdminTimeOffRequestPatch | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestResponse:
        """Update a time off request

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:timeOffRequest:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests--timeOffRequestId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id, 'timeOffRequestId': time_off_request_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_user_timeoffrequest_timeoffbalance_jobs(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        time_off_request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffBalancesResponse:
        """Query time off balances for dates spanned by a given time off request

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}/timeoffbalance/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests--timeOffRequestId--timeoffbalance-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}/timeoffbalance/jobs',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id, 'timeOffRequestId': time_off_request_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_user_timeoffrequest_timeofflimits(
        self,
        *,
        management_unit_id: str,
        user_id: str,
        time_off_request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryTimeOffLimitValuesResponse:
        """Retrieves time off limit, allocated and waitlisted values according to specific time off request

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}/timeofflimits
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ALL): wfm:timeOffLimit:view, wfm:timeOffRequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--users--userId--timeoffrequests--timeOffRequestId--timeofflimits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/users/{userId}/timeoffrequests/{timeOffRequestId}/timeofflimits',
            path_params={'managementUnitId': management_unit_id, 'userId': user_id, 'timeOffRequestId': time_off_request_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_week_shifttrades(
        self,
        *,
        management_unit_id: str,
        week_date_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WeekShiftTradeListResponse:
        """Gets all the shift trades for a given week

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        Query params: evaluateMatches, includeCrossWeekShifts, forceDownloadService
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades',
            path_params={'managementUnitId': management_unit_id, 'weekDateId': week_date_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_week_shifttrades(
        self,
        *,
        management_unit_id: str,
        week_date_id: str,
        body: _schemas.AddShiftTradeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeResponse:
        """Adds a shift trade

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades',
            path_params={'managementUnitId': management_unit_id, 'weekDateId': week_date_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_week_shifttrades_search(
        self,
        *,
        management_unit_id: str,
        week_date_id: str,
        body: _schemas.SearchShiftTradesRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SearchShiftTradesResponse:
        """Searches for potential shift trade matches for the current agent

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/search
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceDownloadService
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/search',
            path_params={'managementUnitId': management_unit_id, 'weekDateId': week_date_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_week_shifttrades_state_bulk(
        self,
        *,
        management_unit_id: str,
        week_date_id: str,
        body: _schemas.BulkShiftTradeStateUpdateRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkUpdateShiftTradeStateResponse:
        """Updates the state of a batch of shift trades

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/state/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate, wfm:shiftTradeRequest:edit
        Query params: forceAsync
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades-state-bulk
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/state/bulk',
            path_params={'managementUnitId': management_unit_id, 'weekDateId': week_date_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_managementunit_week_shifttrade(
        self,
        *,
        management_unit_id: str,
        week_date_id: str,
        trade_id: str,
        body: _schemas.PatchShiftTradeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeResponse:
        """Updates a shift trade. This route can only be called by the initiating agent

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/{tradeId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades--tradeId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/{tradeId}',
            path_params={'managementUnitId': management_unit_id, 'weekDateId': week_date_id, 'tradeId': trade_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_week_shifttrade_match(
        self,
        *,
        management_unit_id: str,
        week_date_id: str,
        trade_id: str,
        body: _schemas.MatchShiftTradeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MatchShiftTradeResponse:
        """Matches a shift trade. This route can only be called by the receiving agent

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/{tradeId}/match
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekDateId--shifttrades--tradeId--match
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekDateId}/shifttrades/{tradeId}/match',
            path_params={'managementUnitId': management_unit_id, 'weekDateId': week_date_id, 'tradeId': trade_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_week_schedules(
        self,
        *,
        management_unit_id: str,
        week_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WeekScheduleListResponse:
        """Deprecated.  Use the equivalent business unit resource instead. Get the list of schedules in a week in management unit

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekId}/schedules
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: includeOnlyPublished, earliestWeekDate, latestWeekDate
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekId--schedules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekId}/schedules',
            path_params={'managementUnitId': management_unit_id, 'weekId': week_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_week_schedule(
        self,
        *,
        management_unit_id: str,
        week_id: str,
        schedule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WeekScheduleResponse:
        """Deprecated.  Use the equivalent business unit resource instead. Get a week schedule

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekId}/schedules/{scheduleId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:publishedSchedule:view, wfm:schedule:view
        Query params: expand, forceDownloadService
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--weeks--weekId--schedules--scheduleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/weeks/{weekId}/schedules/{scheduleId}',
            path_params={'managementUnitId': management_unit_id, 'weekId': week_id, 'scheduleId': schedule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_workplanrotations(
        self,
        *,
        management_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanRotationListResponse:
        """Get work plan rotations

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view, wfm:workPlanRotation:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_workplanrotations(
        self,
        *,
        management_unit_id: str,
        body: _schemas.AddWorkPlanRotationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanRotationResponse:
        """Create a new work plan rotation

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanRotation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations',
            path_params={'managementUnitId': management_unit_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_workplanrotation(
        self,
        *,
        management_unit_id: str,
        work_plan_rotation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanRotationResponse:
        """Get a work plan rotation

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanRotation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations--workPlanRotationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}',
            path_params={'managementUnitId': management_unit_id, 'workPlanRotationId': work_plan_rotation_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_managementunit_workplanrotation(
        self,
        *,
        management_unit_id: str,
        work_plan_rotation_id: str,
        body: _schemas.UpdateWorkPlanRotationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanRotationResponse:
        """Update a work plan rotation

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanRotation:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations--workPlanRotationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}',
            path_params={'managementUnitId': management_unit_id, 'workPlanRotationId': work_plan_rotation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_managementunit_workplanrotation(
        self,
        *,
        management_unit_id: str,
        work_plan_rotation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a work plan rotation

        DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanRotation:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations--workPlanRotationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}',
            path_params={'managementUnitId': management_unit_id, 'workPlanRotationId': work_plan_rotation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_workplanrotation_copy(
        self,
        *,
        management_unit_id: str,
        work_plan_rotation_id: str,
        body: _schemas.CopyWorkPlanRotationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanRotationResponse:
        """Create a copy of work plan rotation

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanRotation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplanrotations--workPlanRotationId--copy
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplanrotations/{workPlanRotationId}/copy',
            path_params={'managementUnitId': management_unit_id, 'workPlanRotationId': work_plan_rotation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_workplans(
        self,
        *,
        management_unit_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanListResponse:
        """Get work plans

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agent:view, wfm:publishedSchedule:view, wfm:schedule:view, wfm:workPlan:view, wfm:workPlanRotation:view
        Query params: expand, exclude, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--workplans
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            query_collection_formats={'expand': 'multi', 'exclude': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_workplans(
        self,
        *,
        management_unit_id: str,
        body: _schemas.CreateWorkPlan | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlan:
        """Create a new work plan

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlan:add
        Query params: validationMode
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplans
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans',
            path_params={'managementUnitId': management_unit_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_managementunit_workplan(
        self,
        *,
        management_unit_id: str,
        work_plan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlan:
        """Get a work plan

        GET /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedule:edit, wfm:workPlan:view, wfm:workPlanRotation:view
        Query params: includeOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}',
            path_params={'managementUnitId': management_unit_id, 'workPlanId': work_plan_id},
            query=query,
            query_collection_formats={'includeOnly': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_managementunit_workplan(
        self,
        *,
        management_unit_id: str,
        work_plan_id: str,
        body: _schemas.WorkPlan | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlan:
        """Update a work plan

        PATCH /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlan:edit
        Query params: validationMode
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}',
            path_params={'managementUnitId': management_unit_id, 'workPlanId': work_plan_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_workforcemanagement_managementunit_workplan(
        self,
        *,
        management_unit_id: str,
        work_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a work plan

        DELETE /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlan:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}',
            path_params={'managementUnitId': management_unit_id, 'workPlanId': work_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_workplan_copy(
        self,
        *,
        management_unit_id: str,
        work_plan_id: str,
        body: _schemas.CopyWorkPlan | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlan:
        """Create a copy of work plan

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}/copy
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId--copy
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}/copy',
            path_params={'managementUnitId': management_unit_id, 'workPlanId': work_plan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_managementunit_workplan_validate(
        self,
        *,
        management_unit_id: str,
        work_plan_id: str,
        body: _schemas.WorkPlanValidationRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ValidateWorkPlanResponse:
        """Validate Work Plan

        POST /api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}/validate
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlan:add, wfm:workPlan:edit
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-managementunits--managementUnitId--workplans--workPlanId--validate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/managementunits/{managementUnitId}/workplans/{workPlanId}/validate',
            path_params={'managementUnitId': management_unit_id, 'workPlanId': work_plan_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_notifications(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NotificationsResponse:
        """Get a list of notifications for the current user

        GET /api/v2/workforcemanagement/notifications
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-notifications
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/notifications',
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_notifications_update(
        self,
        *,
        body: _schemas.UpdateNotificationsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdateNotificationsResponse:
        """Mark a list of notifications as read or unread

        POST /api/v2/workforcemanagement/notifications/update
        OAuth Scopes: workforce-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-notifications-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/notifications/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_schedulebids(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScheduleBids:
        """Gets the list of schedule bids that belong to an agent. It will fetch an open bid or upcoming bid or a bid that is closed recently

        GET /api/v2/workforcemanagement/schedulebids
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentScheduleBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-schedulebids
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/schedulebids',
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_schedulebid_preference(
        self,
        *,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScheduleBiddingPreferenceResponse:
        """Gets an agent's schedule bidding preference

        GET /api/v2/workforcemanagement/schedulebids/{bidId}/preference
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentScheduleBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-schedulebids--bidId--preference
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/schedulebids/{bidId}/preference',
            path_params={'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_workforcemanagement_schedulebid_preference(
        self,
        *,
        bid_id: str,
        body: _schemas.UpdateAgentScheduleBiddingPreference | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScheduleBiddingPreferenceResponse:
        """Update an agent's schedule set preference

        PUT /api/v2/workforcemanagement/schedulebids/{bidId}/preference
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentScheduleBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-workforcemanagement-schedulebids--bidId--preference
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/workforcemanagement/schedulebids/{bidId}/preference',
            path_params={'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_schedulebid_schedulesets(
        self,
        *,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScheduleBidScheduleSetResponse:
        """Gets an agent's schedule sets for a bid

        GET /api/v2/workforcemanagement/schedulebids/{bidId}/schedulesets
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentScheduleBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-schedulebids--bidId--schedulesets
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/schedulebids/{bidId}/schedulesets',
            path_params={'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_schedules(
        self,
        *,
        body: _schemas.CurrentUserScheduleRequestBody | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserScheduleContainer:
        """Get published schedule for the current user

        POST /api/v2/workforcemanagement/schedules
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentSchedule:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-schedules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/schedules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_schedulingjob(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchedulingStatusResponse:
        """Get status of the scheduling job

        GET /api/v2/workforcemanagement/schedulingjobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:schedulingrequest:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-schedulingjobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/schedulingjobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_selfschedule_activitymove(
        self,
        *,
        activity_move_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleActivityMoveListItem:
        """Lookup a single agent activity move based on its identifier

        GET /api/v2/workforcemanagement/selfschedule/activitymoves/{activityMoveId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleActivityMove:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-activitymoves--activityMoveId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/selfschedule/activitymoves/{activityMoveId}',
            path_params={'activityMoveId': activity_move_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_selfschedule_jobs(
        self,
        *,
        body: _schemas.SelfScheduleJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleJob:
        """Agent starts an async job to edit a shift request by updating the start time of one or more activities.

        POST /api/v2/workforcemanagement/selfschedule/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-selfschedule-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/selfschedule/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_selfschedule_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleJob:
        """View result of create self-schedule activity move operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/selfschedule/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/selfschedule/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_selfschedule_offers_jobs(
        self,
        *,
        body: _schemas.SelfScheduleOffersJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleOffersJob:
        """Agent starts async job to search for best time for offers

        POST /api/v2/workforcemanagement/selfschedule/offers/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleOffers:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-selfschedule-offers-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/selfschedule/offers/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_selfschedule_offers_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleOffersJob:
        """View result of self-schedule search for best time for offer operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/selfschedule/offers/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleOffers:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-offers-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/selfschedule/offers/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_selfschedule_query(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleQuery:
        """Query self-schedule activity moves for agent

        GET /api/v2/workforcemanagement/selfschedule/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleQuery:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-query
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/selfschedule/query',
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_selfschedule_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfScheduleAgentManagementUnitSettings:
        """Agent gets the self-schedule management unit settings.

        GET /api/v2/workforcemanagement/selfschedule/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSelfScheduleSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-selfschedule-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/selfschedule/settings',
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_shifttrades(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeListResponse:
        """Gets all of my shift trades

        GET /api/v2/workforcemanagement/shifttrades
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate, wfm:shiftTradeRequest:edit, wfm:shiftTradeRequest:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrades
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shifttrades',
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_shifttrading_trades_jobs(
        self,
        *,
        body: _schemas.AddShiftTradeJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeAddTradeJobResponse:
        """Add a shift trade job

        POST /api/v2/workforcemanagement/shifttrading/trades/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/shifttrading/trades/jobs',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_shifttrading_trades_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeAddTradeJobResponse:
        """View result of create trade operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/shifttrading/trades/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shifttrading/trades/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_shifttrading_trades_mine_query_jobs(
        self,
        *,
        body: _schemas.QueryAgentShiftTradeListJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeQueryAgentTradesJobResponse:
        """Retrieve all my shift trades where I am either the initiating or receiving user

        POST /api/v2/workforcemanagement/shifttrading/trades/mine/query/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceAsync, forceDownloadService
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades-mine-query-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/shifttrading/trades/mine/query/jobs',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_shifttrading_trades_mine_query_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeQueryAgentTradesJobResponse:
        """View results of retrieve all my shift trade operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/shifttrading/trades/mine/query/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades-mine-query-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shifttrading/trades/mine/query/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_shifttrading_trade_jobs(
        self,
        *,
        trade_id: str,
        body: _schemas.UpdateShiftTradeJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeUpdateTradeJobResponse:
        """Updates a shift trade. This route can only be called by the initiating user

        POST /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades--tradeId--jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/jobs',
            path_params={'tradeId': trade_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_shifttrading_trade_job(
        self,
        *,
        trade_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeUpdateTradeJobResponse:
        """View result of update trade operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades--tradeId--jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/jobs/{jobId}',
            path_params={'tradeId': trade_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_shifttrading_trade_match_jobs(
        self,
        *,
        trade_id: str,
        body: _schemas.MatchShiftTradeJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeMatchTradeJobResponse:
        """Matches a shift trade. This route can only be called by the receiving user

        POST /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/match/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades--tradeId--match-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/match/jobs',
            path_params={'tradeId': trade_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_shifttrading_trade_match_job(
        self,
        *,
        trade_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeMatchTradeJobResponse:
        """View result of match shift trade operation. Only the receiving user who started the operation can query the status.

        GET /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/match/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades--tradeId--match-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/match/jobs/{jobId}',
            path_params={'tradeId': trade_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_shifttrading_trade_state_jobs(
        self,
        *,
        trade_id: str,
        body: _schemas.UpdateShiftTradeStateJobRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeUpdateTradeStateJobResponse:
        """Update trade state by a user

        POST /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/state/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Query params: forceAsync
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-shifttrading-trades--tradeId--state-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/state/jobs',
            path_params={'tradeId': trade_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_shifttrading_trade_state_job(
        self,
        *,
        trade_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShiftTradeUpdateTradeStateJobResponse:
        """View result of update trade state operation. Only the user who started the operation can query the status.

        GET /api/v2/workforcemanagement/shifttrading/trades/{tradeId}/state/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentShiftTradeRequest:participate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shifttrading-trades--tradeId--state-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shifttrading/trades/{tradeId}/state/jobs/{jobId}',
            path_params={'tradeId': trade_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_shrinkage_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalShrinkageResponse:
        """Request to fetch the status of the historical shrinkage query

        GET /api/v2/workforcemanagement/shrinkage/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-shrinkage-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/shrinkage/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_team_adherence(
        self,
        *,
        team_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserScheduleAdherenceListing:
        """Get a list of user schedule adherence records for the requested team

        GET /api/v2/workforcemanagement/teams/{teamId}/adherence
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:realtimeAdherence:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-teams--teamId--adherence
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/teams/{teamId}/adherence',
            path_params={'teamId': team_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_team_adherence_historical(
        self,
        *,
        team_id: str,
        body: _schemas.WfmHistoricalAdherenceQueryForTeams | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalAdherenceResponse:
        """Request a teams historical adherence report

        POST /api/v2/workforcemanagement/teams/{teamId}/adherence/historical
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:historicalAdherence:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-teams--teamId--adherence-historical
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/teams/{teamId}/adherence/historical',
            path_params={'teamId': team_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_team_shrinkage_jobs(
        self,
        *,
        team_id: str,
        body: _schemas.WfmHistoricalShrinkageTeamsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WfmHistoricalShrinkageResponse:
        """Request a historical shrinkage report

        POST /api/v2/workforcemanagement/teams/{teamId}/shrinkage/jobs
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:shrinkage:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-teams--teamId--shrinkage-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/teams/{teamId}/shrinkage/jobs',
            path_params={'teamId': team_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_timeoffbalance_jobs(
        self,
        *,
        body: _schemas.TimeOffBalanceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffBalancesResponse:
        """Query time off balances for the current user for specified activity code and dates

        POST /api/v2/workforcemanagement/timeoffbalance/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeoffbalance-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/timeoffbalance/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_timeoffbalance_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffBalanceJobResponse:
        """Query the results of time off types job

        GET /api/v2/workforcemanagement/timeoffbalance/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffbalance-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/timeoffbalance/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_timeofflimits_available_query(
        self,
        *,
        body: _schemas.AvailableTimeOffRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AvailableTimeOffResponse:
        """Queries available time off for the current user

        POST /api/v2/workforcemanagement/timeofflimits/available/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeofflimits-available-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/timeofflimits/available/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_timeoffrequests(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestList:
        """Get a list of time off requests for the current user

        GET /api/v2/workforcemanagement/timeoffrequests
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSchedule:view, wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffrequests
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/timeoffrequests',
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_timeoffrequests(
        self,
        *,
        body: _schemas.CreateAgentTimeOffRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestResponse:
        """Create a time off request for the current user

        POST /api/v2/workforcemanagement/timeoffrequests
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeoffrequests
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/timeoffrequests',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_timeoffrequests_estimate(
        self,
        *,
        body: _schemas.EstimateAvailableTimeOffRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EstimateAvailableTimeOffResponse:
        """Estimates available time off for current user

        POST /api/v2/workforcemanagement/timeoffrequests/estimate
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Query params: includeOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeoffrequests-estimate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/timeoffrequests/estimate',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_timeoffrequests_evaluate_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluateTimeOffResponse:
        """Query the status of time-off request evaluation job operation. Only the user who started the operation can query the status

        GET /api/v2/workforcemanagement/timeoffrequests/evaluate/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffrequests-evaluate-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/timeoffrequests/evaluate/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_timeoffrequests_evaluate_job_status(
        self,
        *,
        job_id: str,
        body: _schemas.UpdateEvaluateTimeOffJobStatus | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluateTimeOffJobResponse:
        """Update status of time-off request evaluation job operation

        PATCH /api/v2/workforcemanagement/timeoffrequests/evaluate/jobs/{jobId}/status
        OAuth Scopes: workforce-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-timeoffrequests-evaluate-jobs--jobId--status
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/timeoffrequests/evaluate/jobs/{jobId}/status',
            path_params={'jobId': job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_timeoffrequests_integrationstatus_query(
        self,
        *,
        body: _schemas.CurrentUserTimeOffIntegrationStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffIntegrationStatusResponseListing:
        """Retrieves integration statuses for a list of current user time off requests

        POST /api/v2/workforcemanagement/timeoffrequests/integrationstatus/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-timeoffrequests-integrationstatus-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/timeoffrequests/integrationstatus/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_timeoffrequest(
        self,
        *,
        time_off_request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestResponse:
        """Get a time off request for the current user

        GET /api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentSchedule:view, wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffrequests--timeOffRequestId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}',
            path_params={'timeOffRequestId': time_off_request_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_timeoffrequest(
        self,
        *,
        time_off_request_id: str,
        body: _schemas.AgentTimeOffRequestPatch | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeOffRequestResponse:
        """Update a time off request for the current user

        PATCH /api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-timeoffrequests--timeOffRequestId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}',
            path_params={'timeOffRequestId': time_off_request_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_timeoffrequest_waitlistpositions(
        self,
        *,
        time_off_request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WaitlistPositionListing:
        """Get the daily waitlist positions of a time off request for the current user

        GET /api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}/waitlistpositions
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentTimeOffRequest:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-timeoffrequests--timeOffRequestId--waitlistpositions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/timeoffrequests/{timeOffRequestId}/waitlistpositions',
            path_params={'timeOffRequestId': time_off_request_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_unavailabletimes(
        self,
        *,
        body: _schemas.UpdateUnavailableTimesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnavailableTimeListing:
        """Update agent unavailable times

        PATCH /api/v2/workforcemanagement/unavailabletimes
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentUnavailableTimes:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-unavailabletimes
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/unavailabletimes',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_unavailabletimes_query(
        self,
        *,
        body: _schemas.QueryAgentUnavailableTimesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnavailableTimeListing:
        """Get agent unavailable times

        POST /api/v2/workforcemanagement/unavailabletimes/query
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentUnavailableTimes:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-unavailabletimes-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/unavailabletimes/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_unavailabletimes_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManagementUnitAvailabilitySettingsResponse:
        """Get availability management unit's settings for agent

        GET /api/v2/workforcemanagement/unavailabletimes/settings
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentUnavailableTimes:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-unavailabletimes-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/unavailabletimes/settings',
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_unavailabletimes_validation_jobs(
        self,
        *,
        body: _schemas.ValidateAgentUnavailableTimesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ValidateAgentUnavailableTimesResponse:
        """Validates proposed changes to an agent's unavailable time spans against scheduling rules and constraints for a specific week

        POST /api/v2/workforcemanagement/unavailabletimes/validation/jobs
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentUnavailableTimes:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-unavailabletimes-validation-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/unavailabletimes/validation/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_unavailabletimes_validation_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryAgentUnavailableTimesValidationJobResponse:
        """Query agent unavailable times validation job

        GET /api/v2/workforcemanagement/unavailabletimes/validation/jobs/{jobId}
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentUnavailableTimes:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-unavailabletimes-validation-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/unavailabletimes/validation/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_workforcemanagement_users_activity(
        self,
        *,
        body: _schemas.UsersActivityRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserActivityListing:
        """Get a list of UserScheduleAdherence records for the requested users

        POST /api/v2/workforcemanagement/users/activity
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): analytics:userObservation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-workforcemanagement-users-activity
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/workforcemanagement/users/activity',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_users_workplanbidranks_bulk(
        self,
        *,
        body: list[_schemas.WorkPlanBidRanks] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EntityListing:
        """Update bulk work plan bid ranks on users. Max 50 users can be updated at a time.

        PATCH /api/v2/workforcemanagement/users/workplanbidranks/bulk
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBid:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-users-workplanbidranks-bulk
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/users/workplanbidranks/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_user_workplanbidranks(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidRanks:
        """Get work plan bid ranks for a user

        GET /api/v2/workforcemanagement/users/{userId}/workplanbidranks
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:workPlanBid:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-users--userId--workplanbidranks
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/users/{userId}/workplanbidranks',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_user_workplanbidranks(
        self,
        *,
        user_id: str,
        body: _schemas.WorkPlanBidRanks | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkPlanBidRanks:
        """Update work plan bid ranks for a user

        PATCH /api/v2/workforcemanagement/users/{userId}/workplanbidranks
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:workPlanBid:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-users--userId--workplanbidranks
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/users/{userId}/workplanbidranks',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_workplanbids(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentWorkPlanBids:
        """Gets the list of work plan bids that belong to an agent

        GET /api/v2/workforcemanagement/workplanbids
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentWorkPlanBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-workplanbids
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/workplanbids',
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_workplanbid_preferences(
        self,
        *,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentWorkPlanBiddingPreferenceResponse:
        """Gets an agent's work plan bidding preference

        GET /api/v2/workforcemanagement/workplanbids/{bidId}/preferences
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentWorkPlanBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-workplanbids--bidId--preferences
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/workplanbids/{bidId}/preferences',
            path_params={'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_workforcemanagement_workplanbid_preferences(
        self,
        *,
        bid_id: str,
        body: _schemas.UpdateAgentWorkPlanBiddingPreference | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentWorkPlanBiddingPreferenceResponse:
        """Update an agent's work plan bidding preference

        PATCH /api/v2/workforcemanagement/workplanbids/{bidId}/preferences
        OAuth Scopes: workforce-management
        Permissions (ANY): wfm:agentWorkPlanBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-workforcemanagement-workplanbids--bidId--preferences
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/workforcemanagement/workplanbids/{bidId}/preferences',
            path_params={'bidId': bid_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_workforcemanagement_workplanbid_workplans(
        self,
        *,
        bid_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentWorkPlanListResponse:
        """Gets an agent's work plans for a bid

        GET /api/v2/workforcemanagement/workplanbids/{bidId}/workplans
        OAuth Scopes: workforce-management, workforce-management:readonly
        Permissions (ANY): wfm:agentWorkPlanBid:submit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-workforcemanagement-workplanbids--bidId--workplans
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/workforcemanagement/workplanbids/{bidId}/workplans',
            path_params={'bidId': bid_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['WorkforceManagementApi', 'AsyncWorkforceManagementApi']
