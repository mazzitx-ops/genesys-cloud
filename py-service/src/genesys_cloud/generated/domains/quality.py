"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Quality (quality) — 76 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class QualityApi:
    """Synchronous Quality API (76 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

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

    def get_quality_agents_activity(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentActivityEntityListing:
        """Gets a list of Agent Activities

        GET /api/v2/quality/agents/activity
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluation:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, startTime, endTime, agentUserId, evaluatorUserId, name, group, agentTeamId, formContextId, userState
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-agents-activity
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/agents/activity',
            query=query,
            query_collection_formats={'expand': 'multi', 'agentUserId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_calibrations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CalibrationEntityListing:
        """Get the list of calibrations

        GET /api/v2/quality/calibrations
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:calibration:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, conversationId, startTime, endTime, calibratorId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-calibrations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/calibrations',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_quality_calibrations(
        self,
        *,
        body: _schemas.CalibrationCreate | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Calibration:
        """Create a calibration

        POST /api/v2/quality/calibrations
        OAuth Scopes: quality
        Permissions (ANY): quality:calibration:add
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-calibrations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/calibrations',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_calibration(
        self,
        *,
        calibration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Calibration:
        """Get a calibration by id.  Requires either calibrator id or conversation id

        GET /api/v2/quality/calibrations/{calibrationId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:calibration:view
        Query params: calibratorId, conversationId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-calibrations--calibrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/calibrations/{calibrationId}',
            path_params={'calibrationId': calibration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_quality_calibration(
        self,
        *,
        calibration_id: str,
        body: _schemas.Calibration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Calibration:
        """Update a calibration to the specified calibration via PUT.  Editable fields include: evaluators, expertEvaluator, and scoringIndex

        PUT /api/v2/quality/calibrations/{calibrationId}
        OAuth Scopes: quality
        Permissions (ANY): quality:calibration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-calibrations--calibrationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/quality/calibrations/{calibrationId}',
            path_params={'calibrationId': calibration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_quality_calibration(
        self,
        *,
        calibration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Calibration:
        """Delete a calibration by id.

        DELETE /api/v2/quality/calibrations/{calibrationId}
        OAuth Scopes: quality
        Permissions (ANY): quality:calibration:delete
        Query params: calibratorId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-calibrations--calibrationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/quality/calibrations/{calibrationId}',
            path_params={'calibrationId': calibration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_quality_conversations_audits_query(
        self,
        *,
        body: _schemas.QMAuditQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QualityAuditQueryExecutionStatusResponse:
        """Create audit query execution

        POST /api/v2/quality/conversations/audits/query
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): audits:interactionDetails:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-conversations-audits-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/conversations/audits/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_conversations_audits_query_transaction_id(
        self,
        *,
        transaction_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QualityAuditQueryExecutionStatusResponse:
        """Get status of audit query execution

        GET /api/v2/quality/conversations/audits/query/{transactionId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): audits:interactionDetails:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-conversations-audits-query--transactionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/conversations/audits/query/{transactionId}',
            path_params={'transactionId': transaction_id},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_conversations_audits_query_transaction_id_results(
        self,
        *,
        transaction_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QualityAuditQueryExecutionResultsResponse:
        """Get results of audit query

        GET /api/v2/quality/conversations/audits/query/{transactionId}/results
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): audits:interactionDetails:view
        Query params: cursor, pageSize, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-conversations-audits-query--transactionId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/conversations/audits/query/{transactionId}/results',
            path_params={'transactionId': transaction_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_quality_conversation_evaluations(
        self,
        *,
        conversation_id: str,
        body: _schemas.EvaluationCreateBody | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Evaluation:
        """Create an evaluation

        POST /api/v2/quality/conversations/{conversationId}/evaluations
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluation:add
        Query params: expand
        Header params: Idempotency-Key
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-conversations--conversationId--evaluations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/conversations/{conversationId}/evaluations',
            path_params={'conversationId': conversation_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_conversation_evaluation(
        self,
        *,
        conversation_id: str,
        evaluation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationResponse:
        """Get an evaluation

        GET /api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluation:assign, quality:evaluation:release, quality:evaluation:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-conversations--conversationId--evaluations--evaluationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}',
            path_params={'conversationId': conversation_id, 'evaluationId': evaluation_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_quality_conversation_evaluation(
        self,
        *,
        conversation_id: str,
        evaluation_id: str,
        body: _schemas.Evaluation | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationResponse:
        """Update an evaluation

        PUT /api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluation:edit, quality:evaluation:editAgentSignoff, quality:evaluation:editScore
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-conversations--conversationId--evaluations--evaluationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}',
            path_params={'conversationId': conversation_id, 'evaluationId': evaluation_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_quality_conversation_evaluation(
        self,
        *,
        conversation_id: str,
        evaluation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationResponse:
        """Delete an evaluation

        DELETE /api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluation:delete
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-conversations--conversationId--evaluations--evaluationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}',
            path_params={'conversationId': conversation_id, 'evaluationId': evaluation_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_conversation_surveys(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.Survey]:
        """Get the surveys for a conversation

        GET /api/v2/quality/conversations/{conversationId}/surveys
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:survey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-conversations--conversationId--surveys
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/conversations/{conversationId}/surveys',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_quality_evaluations_aggregates_query_me(
        self,
        *,
        body: _schemas.EvaluationAggregationQueryMe | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationAggregateQueryResponse:
        """Query for evaluation aggregates for the current user

        POST /api/v2/quality/evaluations/aggregates/query/me
        OAuth Scopes: quality, quality:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-evaluations-aggregates-query-me
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/evaluations/aggregates/query/me',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_evaluations_query(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationEntityListing:
        """Queries Evaluations and returns a paged list

        GET /api/v2/quality/evaluations/query
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluation:view
        Query params: pageSize, pageNumber, expand, previousPage, conversationId, agentUserId, agentTeamId, evaluatorUserId, assigneeUserId, queueId, startTime, endTime, formContextId, evaluationState, isReleased, agentHasRead, expandAnswerTotalScores, maximum, sortOrder, includeDeletedUsers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-evaluations-query
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/evaluations/query',
            query=query,
            query_collection_formats={'expand': 'multi', 'evaluationState': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_quality_evaluations_scoring(
        self,
        *,
        body: _schemas.EvaluationFormAndScoringSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationScoringSet:
        """Score evaluation

        POST /api/v2/quality/evaluations/scoring
        OAuth Scopes: quality
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-evaluations-scoring
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/evaluations/scoring',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_quality_evaluations_search(
        self,
        *,
        body: _schemas.EvaluationSearchRequestDTO | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationSearchResponse:
        """Search evaluations based along specified criteria

        POST /api/v2/quality/evaluations/search
        OAuth Scopes: quality:readonly, search:readonly
        Permissions (ANY): quality:evaluation:searchAny
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-evaluations-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/evaluations/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_evaluators_activity(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluatorActivityEntityListing:
        """Get an evaluator activity. To ensure optimal performance and prevent timeouts when processing large datasets, startTime and endTime fields are highly recommended for all requests.

        GET /api/v2/quality/evaluators/activity
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluation:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, startTime, endTime, name, permission, group, agentTeamId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-evaluators-activity
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/evaluators/activity',
            query=query,
            query_collection_formats={'expand': 'multi', 'permission': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_forms(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Get the list of evaluation forms. If you set "expand=publishHistory", then you will be able to get published versions for each corresponding evaluation form.

        GET /api/v2/quality/forms
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: pageSize, pageNumber, sortBy, nextPage, previousPage, expand, name, sortOrder, evaluationFormType
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_quality_forms(
        self,
        *,
        body: _schemas.EvaluationForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Create an evaluation form.

        POST /api/v2/quality/forms
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-forms
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/forms',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_forms_evaluations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Get the list of evaluation forms

        GET /api/v2/quality/forms/evaluations
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: pageSize, pageNumber, sortBy, nextPage, previousPage, expand, name, sortOrder, evaluationFormType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms/evaluations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_quality_forms_evaluations(
        self,
        *,
        body: _schemas.EvaluationForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Create an evaluation form.

        POST /api/v2/quality/forms/evaluations
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-forms-evaluations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/forms/evaluations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_forms_evaluations_bulk(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Retrieve a list of evaluation forms by their ids

        GET /api/v2/quality/forms/evaluations/bulk
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: id, includeLatestVersionFormName
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations-bulk
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms/evaluations/bulk',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_forms_evaluations_bulk_contexts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.EvaluationFormResponse]:
        """Retrieve a list of the latest published evaluation form versions by context ids

        GET /api/v2/quality/forms/evaluations/bulk/contexts
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: contextId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations-bulk-contexts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms/evaluations/bulk/contexts',
            query=query,
            query_collection_formats={'contextId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_forms_evaluation(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Get an evaluation form

        GET /api/v2/quality/forms/evaluations/{formId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations--formId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms/evaluations/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    def put_quality_forms_evaluation(
        self,
        *,
        form_id: str,
        body: _schemas.EvaluationForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Update an evaluation form.

        PUT /api/v2/quality/forms/evaluations/{formId}
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-forms-evaluations--formId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/quality/forms/evaluations/{formId}',
            path_params={'formId': form_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_quality_forms_evaluation(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an evaluation form.

        DELETE /api/v2/quality/forms/evaluations/{formId}
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-forms-evaluations--formId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/quality/forms/evaluations/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    def put_quality_forms_evaluation_aiscoring_settings(
        self,
        *,
        form_id: str,
        body: _schemas.AiScoringSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AiScoringSettings:
        """Update the AI Scoring settings of an evaluation form.

        PUT /api/v2/quality/forms/evaluations/{formId}/aiscoring/settings
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:aiScoringEdit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-forms-evaluations--formId--aiscoring-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/quality/forms/evaluations/{formId}/aiscoring/settings',
            path_params={'formId': form_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_forms_evaluation_versions(
        self,
        *,
        form_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Gets all the revisions for a specific evaluation.

        GET /api/v2/quality/forms/evaluations/{formId}/versions
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: pageSize, pageNumber, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations--formId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms/evaluations/{formId}/versions',
            path_params={'formId': form_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_forms_surveys(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyFormEntityListing:
        """Get the list of survey forms. If you set "expand=publishHistory", then you will be able to get published versions for each corresponding survey form.

        GET /api/v2/quality/forms/surveys
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:view
        Query params: pageSize, pageNumber, sortBy, nextPage, previousPage, expand, name, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms/surveys',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_quality_forms_surveys(
        self,
        *,
        body: _schemas.SurveyForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyForm:
        """Create a survey form.

        POST /api/v2/quality/forms/surveys
        OAuth Scopes: quality
        Permissions (ALL): quality:surveyForm:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-forms-surveys
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/forms/surveys',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_forms_surveys_bulk(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyFormEntityListing:
        """Retrieve a list of survey forms by their ids

        GET /api/v2/quality/forms/surveys/bulk
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:surveyForm:view
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys-bulk
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms/surveys/bulk',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_forms_surveys_bulk_contexts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.SurveyForm]:
        """Retrieve a list of the latest form versions by context ids

        GET /api/v2/quality/forms/surveys/bulk/contexts
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:surveyForm:view
        Query params: contextId, published
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys-bulk-contexts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms/surveys/bulk/contexts',
            query=query,
            query_collection_formats={'contextId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_forms_survey(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyForm:
        """Get a survey form

        GET /api/v2/quality/forms/surveys/{formId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys--formId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms/surveys/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    def put_quality_forms_survey(
        self,
        *,
        form_id: str,
        body: _schemas.SurveyForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyForm:
        """Update a survey form.

        PUT /api/v2/quality/forms/surveys/{formId}
        OAuth Scopes: quality
        Permissions (ALL): quality:surveyForm:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-forms-surveys--formId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/quality/forms/surveys/{formId}',
            path_params={'formId': form_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_quality_forms_survey(
        self,
        *,
        form_id: str,
        body: _schemas.SurveyForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyForm:
        """Disable a particular version of a survey form and invalidates any invitations that have already been sent to customers using this version of the form.

        PATCH /api/v2/quality/forms/surveys/{formId}
        OAuth Scopes: quality
        Permissions (ALL): quality:surveyForm:disable
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-quality-forms-surveys--formId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/quality/forms/surveys/{formId}',
            path_params={'formId': form_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_quality_forms_survey(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a survey form.

        DELETE /api/v2/quality/forms/surveys/{formId}
        OAuth Scopes: quality
        Permissions (ALL): quality:surveyForm:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-forms-surveys--formId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/quality/forms/surveys/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_forms_survey_versions(
        self,
        *,
        form_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyFormEntityListing:
        """Gets all the revisions for a specific survey.

        GET /api/v2/quality/forms/surveys/{formId}/versions
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys--formId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms/surveys/{formId}/versions',
            path_params={'formId': form_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_form(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Get an evaluation form

        GET /api/v2/quality/forms/{formId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms--formId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    def put_quality_form(
        self,
        *,
        form_id: str,
        body: _schemas.EvaluationForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Update an evaluation form.

        PUT /api/v2/quality/forms/{formId}
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-forms--formId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/quality/forms/{formId}',
            path_params={'formId': form_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_quality_form(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an evaluation form.

        DELETE /api/v2/quality/forms/{formId}
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-forms--formId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/quality/forms/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_form_versions(
        self,
        *,
        form_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Gets all the revisions for a specific evaluation.

        GET /api/v2/quality/forms/{formId}/versions
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: pageSize, pageNumber, sortOrder
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms--formId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/forms/{formId}/versions',
            path_params={'formId': form_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_program_agentscoringrules(
        self,
        *,
        program_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScoringRuleEntityListing:
        """Get Agent Scoring Rules for a program

        GET /api/v2/quality/programs/{programId}/agentscoringrules
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:scoringRule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-programs--programId--agentscoringrules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/programs/{programId}/agentscoringrules',
            path_params={'programId': program_id},
            headers=headers,
            timeout=timeout,
        )

    def post_quality_program_agentscoringrules(
        self,
        *,
        program_id: str,
        body: _schemas.AgentScoringRule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScoringRule:
        """Create an Agent Scoring Rule

        POST /api/v2/quality/programs/{programId}/agentscoringrules
        OAuth Scopes: quality
        Permissions (ANY): quality:scoringRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-programs--programId--agentscoringrules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/programs/{programId}/agentscoringrules',
            path_params={'programId': program_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_program_agentscoringrule(
        self,
        *,
        program_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScoringRule:
        """Get an Agent Scoring Rule

        GET /api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:scoringRule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-programs--programId--agentscoringrules--ruleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}',
            path_params={'programId': program_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    def put_quality_program_agentscoringrule(
        self,
        *,
        program_id: str,
        rule_id: str,
        body: _schemas.AgentScoringRule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScoringRule:
        """Update an Agent Scoring Rule

        PUT /api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}
        OAuth Scopes: quality
        Permissions (ANY): quality:scoringRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-programs--programId--agentscoringrules--ruleId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}',
            path_params={'programId': program_id, 'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_quality_program_agentscoringrule(
        self,
        *,
        program_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an Agent Scoring Rule

        DELETE /api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}
        OAuth Scopes: quality
        Permissions (ANY): quality:scoringRule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-programs--programId--agentscoringrules--ruleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}',
            path_params={'programId': program_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_publishedforms(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Get the published evaluation forms.

        GET /api/v2/quality/publishedforms
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: pageSize, pageNumber, name, onlyLatestPerContext, evaluationFormType
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_quality_publishedforms(
        self,
        *,
        body: _schemas.PublishForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Publish an evaluation form.

        POST /api/v2/quality/publishedforms
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-publishedforms
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/publishedforms',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_publishedforms_evaluations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Get the published evaluation forms.

        GET /api/v2/quality/publishedforms/evaluations
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: pageSize, pageNumber, name, onlyLatestPerContext, evaluationFormType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-evaluations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/evaluations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_quality_publishedforms_evaluations(
        self,
        *,
        body: _schemas.PublishForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Publish an evaluation form.

        POST /api/v2/quality/publishedforms/evaluations
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-publishedforms-evaluations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/publishedforms/evaluations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_publishedforms_evaluations_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormDivisionViewListing:
        """Get the published evaluation forms across any division.

        GET /api/v2/quality/publishedforms/evaluations/divisionviews
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:evaluationForm:search
        Query params: pageSize, pageNumber, name, evaluationFormType, divisionId, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-evaluations-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/evaluations/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_publishedforms_evaluations_divisionview(
        self,
        *,
        evaluation_form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormDivisionView:
        """Get the most recent published version of an evaluation form across any division.

        GET /api/v2/quality/publishedforms/evaluations/divisionviews/{evaluationFormId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:evaluationForm:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-evaluations-divisionviews--evaluationFormId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/evaluations/divisionviews/{evaluationFormId}',
            path_params={'evaluationFormId': evaluation_form_id},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_publishedforms_evaluation(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Get the most recent published version of an evaluation form.

        GET /api/v2/quality/publishedforms/evaluations/{formId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-evaluations--formId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/evaluations/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_publishedforms_surveys(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyFormEntityListing:
        """Get the published survey forms.

        GET /api/v2/quality/publishedforms/surveys
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:view
        Query params: pageSize, pageNumber, name, onlyLatestEnabledPerContext
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-surveys
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/surveys',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_quality_publishedforms_surveys(
        self,
        *,
        body: _schemas.PublishForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyForm:
        """Publish a survey form.

        POST /api/v2/quality/publishedforms/surveys
        OAuth Scopes: quality
        Permissions (ALL): quality:surveyForm:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-publishedforms-surveys
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/publishedforms/surveys',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_publishedforms_surveys_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyFormDivisionViewListing:
        """Get the published and enabled survey forms across any division.

        GET /api/v2/quality/publishedforms/surveys/divisionviews
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:search
        Query params: pageSize, pageNumber, name, divisionId, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-surveys-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/surveys/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_publishedforms_surveys_divisionview(
        self,
        *,
        survey_form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyFormDivisionView:
        """Get the most recent published version of an enabled survey form across any division.

        GET /api/v2/quality/publishedforms/surveys/divisionviews/{surveyFormId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-surveys-divisionviews--surveyFormId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/surveys/divisionviews/{surveyFormId}',
            path_params={'surveyFormId': survey_form_id},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_publishedforms_survey(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyForm:
        """Get the most recent published version of a survey form.

        GET /api/v2/quality/publishedforms/surveys/{formId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-surveys--formId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/surveys/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    def get_quality_publishedform(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Get the published evaluation forms.

        GET /api/v2/quality/publishedforms/{formId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms--formId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    def post_quality_surveys(
        self,
        *,
        body: _schemas.CreateSurveyRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateSurveyResponse:
        """Create a survey for a conversation

        POST /api/v2/quality/surveys
        OAuth Scopes: quality
        Permissions (ANY): quality:survey:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-surveys
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/surveys',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_surveys_scorable(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScorableSurvey:
        """Get a survey as an end-customer, for the purposes of scoring it.

        GET /api/v2/quality/surveys/scorable
        Query params: customerSurveyUrl
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-surveys-scorable
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/surveys/scorable',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_quality_surveys_scorable(
        self,
        *,
        body: _schemas.ScorableSurvey | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScorableSurvey:
        """Update a survey as an end-customer, for the purposes of scoring it.

        PUT /api/v2/quality/surveys/scorable
        Query params: customerSurveyUrl
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-surveys-scorable
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/quality/surveys/scorable',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_quality_surveys_scoring(
        self,
        *,
        body: _schemas.SurveyFormAndScoringSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyScoringSet:
        """Score survey

        POST /api/v2/quality/surveys/scoring
        OAuth Scopes: quality
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-surveys-scoring
        """
        return self._http.request(
            method='POST',
            path='/api/v2/quality/surveys/scoring',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_quality_survey(
        self,
        *,
        survey_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Survey:
        """Get a survey for a conversation

        GET /api/v2/quality/surveys/{surveyId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:survey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-surveys--surveyId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/quality/surveys/{surveyId}',
            path_params={'surveyId': survey_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncQualityApi:
    """Asynchronous Quality API (76 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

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

    async def get_quality_agents_activity(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentActivityEntityListing:
        """Gets a list of Agent Activities

        GET /api/v2/quality/agents/activity
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluation:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, startTime, endTime, agentUserId, evaluatorUserId, name, group, agentTeamId, formContextId, userState
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-agents-activity
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/agents/activity',
            query=query,
            query_collection_formats={'expand': 'multi', 'agentUserId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_calibrations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CalibrationEntityListing:
        """Get the list of calibrations

        GET /api/v2/quality/calibrations
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:calibration:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, conversationId, startTime, endTime, calibratorId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-calibrations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/calibrations',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_calibrations(
        self,
        *,
        body: _schemas.CalibrationCreate | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Calibration:
        """Create a calibration

        POST /api/v2/quality/calibrations
        OAuth Scopes: quality
        Permissions (ANY): quality:calibration:add
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-calibrations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/calibrations',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_calibration(
        self,
        *,
        calibration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Calibration:
        """Get a calibration by id.  Requires either calibrator id or conversation id

        GET /api/v2/quality/calibrations/{calibrationId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:calibration:view
        Query params: calibratorId, conversationId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-calibrations--calibrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/calibrations/{calibrationId}',
            path_params={'calibrationId': calibration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_quality_calibration(
        self,
        *,
        calibration_id: str,
        body: _schemas.Calibration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Calibration:
        """Update a calibration to the specified calibration via PUT.  Editable fields include: evaluators, expertEvaluator, and scoringIndex

        PUT /api/v2/quality/calibrations/{calibrationId}
        OAuth Scopes: quality
        Permissions (ANY): quality:calibration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-calibrations--calibrationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/quality/calibrations/{calibrationId}',
            path_params={'calibrationId': calibration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_quality_calibration(
        self,
        *,
        calibration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Calibration:
        """Delete a calibration by id.

        DELETE /api/v2/quality/calibrations/{calibrationId}
        OAuth Scopes: quality
        Permissions (ANY): quality:calibration:delete
        Query params: calibratorId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-calibrations--calibrationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/quality/calibrations/{calibrationId}',
            path_params={'calibrationId': calibration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_conversations_audits_query(
        self,
        *,
        body: _schemas.QMAuditQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QualityAuditQueryExecutionStatusResponse:
        """Create audit query execution

        POST /api/v2/quality/conversations/audits/query
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): audits:interactionDetails:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-conversations-audits-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/conversations/audits/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_conversations_audits_query_transaction_id(
        self,
        *,
        transaction_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QualityAuditQueryExecutionStatusResponse:
        """Get status of audit query execution

        GET /api/v2/quality/conversations/audits/query/{transactionId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): audits:interactionDetails:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-conversations-audits-query--transactionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/conversations/audits/query/{transactionId}',
            path_params={'transactionId': transaction_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_conversations_audits_query_transaction_id_results(
        self,
        *,
        transaction_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QualityAuditQueryExecutionResultsResponse:
        """Get results of audit query

        GET /api/v2/quality/conversations/audits/query/{transactionId}/results
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): audits:interactionDetails:view
        Query params: cursor, pageSize, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-conversations-audits-query--transactionId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/conversations/audits/query/{transactionId}/results',
            path_params={'transactionId': transaction_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_conversation_evaluations(
        self,
        *,
        conversation_id: str,
        body: _schemas.EvaluationCreateBody | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Evaluation:
        """Create an evaluation

        POST /api/v2/quality/conversations/{conversationId}/evaluations
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluation:add
        Query params: expand
        Header params: Idempotency-Key
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-conversations--conversationId--evaluations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/conversations/{conversationId}/evaluations',
            path_params={'conversationId': conversation_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_conversation_evaluation(
        self,
        *,
        conversation_id: str,
        evaluation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationResponse:
        """Get an evaluation

        GET /api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluation:assign, quality:evaluation:release, quality:evaluation:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-conversations--conversationId--evaluations--evaluationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}',
            path_params={'conversationId': conversation_id, 'evaluationId': evaluation_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_quality_conversation_evaluation(
        self,
        *,
        conversation_id: str,
        evaluation_id: str,
        body: _schemas.Evaluation | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationResponse:
        """Update an evaluation

        PUT /api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluation:edit, quality:evaluation:editAgentSignoff, quality:evaluation:editScore
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-conversations--conversationId--evaluations--evaluationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}',
            path_params={'conversationId': conversation_id, 'evaluationId': evaluation_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_quality_conversation_evaluation(
        self,
        *,
        conversation_id: str,
        evaluation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationResponse:
        """Delete an evaluation

        DELETE /api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluation:delete
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-conversations--conversationId--evaluations--evaluationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/quality/conversations/{conversationId}/evaluations/{evaluationId}',
            path_params={'conversationId': conversation_id, 'evaluationId': evaluation_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_conversation_surveys(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.Survey]:
        """Get the surveys for a conversation

        GET /api/v2/quality/conversations/{conversationId}/surveys
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:survey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-conversations--conversationId--surveys
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/conversations/{conversationId}/surveys',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_evaluations_aggregates_query_me(
        self,
        *,
        body: _schemas.EvaluationAggregationQueryMe | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationAggregateQueryResponse:
        """Query for evaluation aggregates for the current user

        POST /api/v2/quality/evaluations/aggregates/query/me
        OAuth Scopes: quality, quality:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-evaluations-aggregates-query-me
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/evaluations/aggregates/query/me',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_evaluations_query(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationEntityListing:
        """Queries Evaluations and returns a paged list

        GET /api/v2/quality/evaluations/query
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluation:view
        Query params: pageSize, pageNumber, expand, previousPage, conversationId, agentUserId, agentTeamId, evaluatorUserId, assigneeUserId, queueId, startTime, endTime, formContextId, evaluationState, isReleased, agentHasRead, expandAnswerTotalScores, maximum, sortOrder, includeDeletedUsers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-evaluations-query
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/evaluations/query',
            query=query,
            query_collection_formats={'expand': 'multi', 'evaluationState': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_evaluations_scoring(
        self,
        *,
        body: _schemas.EvaluationFormAndScoringSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationScoringSet:
        """Score evaluation

        POST /api/v2/quality/evaluations/scoring
        OAuth Scopes: quality
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-evaluations-scoring
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/evaluations/scoring',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_evaluations_search(
        self,
        *,
        body: _schemas.EvaluationSearchRequestDTO | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationSearchResponse:
        """Search evaluations based along specified criteria

        POST /api/v2/quality/evaluations/search
        OAuth Scopes: quality:readonly, search:readonly
        Permissions (ANY): quality:evaluation:searchAny
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-evaluations-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/evaluations/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_evaluators_activity(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluatorActivityEntityListing:
        """Get an evaluator activity. To ensure optimal performance and prevent timeouts when processing large datasets, startTime and endTime fields are highly recommended for all requests.

        GET /api/v2/quality/evaluators/activity
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluation:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, startTime, endTime, name, permission, group, agentTeamId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-evaluators-activity
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/evaluators/activity',
            query=query,
            query_collection_formats={'expand': 'multi', 'permission': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_forms(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Get the list of evaluation forms. If you set "expand=publishHistory", then you will be able to get published versions for each corresponding evaluation form.

        GET /api/v2/quality/forms
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: pageSize, pageNumber, sortBy, nextPage, previousPage, expand, name, sortOrder, evaluationFormType
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_forms(
        self,
        *,
        body: _schemas.EvaluationForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Create an evaluation form.

        POST /api/v2/quality/forms
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-forms
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/forms',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_forms_evaluations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Get the list of evaluation forms

        GET /api/v2/quality/forms/evaluations
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: pageSize, pageNumber, sortBy, nextPage, previousPage, expand, name, sortOrder, evaluationFormType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms/evaluations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_forms_evaluations(
        self,
        *,
        body: _schemas.EvaluationForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Create an evaluation form.

        POST /api/v2/quality/forms/evaluations
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-forms-evaluations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/forms/evaluations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_forms_evaluations_bulk(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Retrieve a list of evaluation forms by their ids

        GET /api/v2/quality/forms/evaluations/bulk
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: id, includeLatestVersionFormName
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations-bulk
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms/evaluations/bulk',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_forms_evaluations_bulk_contexts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.EvaluationFormResponse]:
        """Retrieve a list of the latest published evaluation form versions by context ids

        GET /api/v2/quality/forms/evaluations/bulk/contexts
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: contextId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations-bulk-contexts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms/evaluations/bulk/contexts',
            query=query,
            query_collection_formats={'contextId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_forms_evaluation(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Get an evaluation form

        GET /api/v2/quality/forms/evaluations/{formId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations--formId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms/evaluations/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_quality_forms_evaluation(
        self,
        *,
        form_id: str,
        body: _schemas.EvaluationForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Update an evaluation form.

        PUT /api/v2/quality/forms/evaluations/{formId}
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-forms-evaluations--formId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/quality/forms/evaluations/{formId}',
            path_params={'formId': form_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_quality_forms_evaluation(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an evaluation form.

        DELETE /api/v2/quality/forms/evaluations/{formId}
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-forms-evaluations--formId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/quality/forms/evaluations/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_quality_forms_evaluation_aiscoring_settings(
        self,
        *,
        form_id: str,
        body: _schemas.AiScoringSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AiScoringSettings:
        """Update the AI Scoring settings of an evaluation form.

        PUT /api/v2/quality/forms/evaluations/{formId}/aiscoring/settings
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:aiScoringEdit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-forms-evaluations--formId--aiscoring-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/quality/forms/evaluations/{formId}/aiscoring/settings',
            path_params={'formId': form_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_forms_evaluation_versions(
        self,
        *,
        form_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Gets all the revisions for a specific evaluation.

        GET /api/v2/quality/forms/evaluations/{formId}/versions
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: pageSize, pageNumber, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-evaluations--formId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms/evaluations/{formId}/versions',
            path_params={'formId': form_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_forms_surveys(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyFormEntityListing:
        """Get the list of survey forms. If you set "expand=publishHistory", then you will be able to get published versions for each corresponding survey form.

        GET /api/v2/quality/forms/surveys
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:view
        Query params: pageSize, pageNumber, sortBy, nextPage, previousPage, expand, name, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms/surveys',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_forms_surveys(
        self,
        *,
        body: _schemas.SurveyForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyForm:
        """Create a survey form.

        POST /api/v2/quality/forms/surveys
        OAuth Scopes: quality
        Permissions (ALL): quality:surveyForm:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-forms-surveys
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/forms/surveys',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_forms_surveys_bulk(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyFormEntityListing:
        """Retrieve a list of survey forms by their ids

        GET /api/v2/quality/forms/surveys/bulk
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:surveyForm:view
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys-bulk
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms/surveys/bulk',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_forms_surveys_bulk_contexts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.SurveyForm]:
        """Retrieve a list of the latest form versions by context ids

        GET /api/v2/quality/forms/surveys/bulk/contexts
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:surveyForm:view
        Query params: contextId, published
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys-bulk-contexts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms/surveys/bulk/contexts',
            query=query,
            query_collection_formats={'contextId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_forms_survey(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyForm:
        """Get a survey form

        GET /api/v2/quality/forms/surveys/{formId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys--formId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms/surveys/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_quality_forms_survey(
        self,
        *,
        form_id: str,
        body: _schemas.SurveyForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyForm:
        """Update a survey form.

        PUT /api/v2/quality/forms/surveys/{formId}
        OAuth Scopes: quality
        Permissions (ALL): quality:surveyForm:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-forms-surveys--formId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/quality/forms/surveys/{formId}',
            path_params={'formId': form_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_quality_forms_survey(
        self,
        *,
        form_id: str,
        body: _schemas.SurveyForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyForm:
        """Disable a particular version of a survey form and invalidates any invitations that have already been sent to customers using this version of the form.

        PATCH /api/v2/quality/forms/surveys/{formId}
        OAuth Scopes: quality
        Permissions (ALL): quality:surveyForm:disable
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-quality-forms-surveys--formId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/quality/forms/surveys/{formId}',
            path_params={'formId': form_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_quality_forms_survey(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a survey form.

        DELETE /api/v2/quality/forms/surveys/{formId}
        OAuth Scopes: quality
        Permissions (ALL): quality:surveyForm:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-forms-surveys--formId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/quality/forms/surveys/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_forms_survey_versions(
        self,
        *,
        form_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyFormEntityListing:
        """Gets all the revisions for a specific survey.

        GET /api/v2/quality/forms/surveys/{formId}/versions
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms-surveys--formId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms/surveys/{formId}/versions',
            path_params={'formId': form_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_form(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Get an evaluation form

        GET /api/v2/quality/forms/{formId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms--formId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_quality_form(
        self,
        *,
        form_id: str,
        body: _schemas.EvaluationForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Update an evaluation form.

        PUT /api/v2/quality/forms/{formId}
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-forms--formId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/quality/forms/{formId}',
            path_params={'formId': form_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_quality_form(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an evaluation form.

        DELETE /api/v2/quality/forms/{formId}
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-forms--formId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/quality/forms/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_form_versions(
        self,
        *,
        form_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Gets all the revisions for a specific evaluation.

        GET /api/v2/quality/forms/{formId}/versions
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: pageSize, pageNumber, sortOrder
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-forms--formId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/forms/{formId}/versions',
            path_params={'formId': form_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_program_agentscoringrules(
        self,
        *,
        program_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScoringRuleEntityListing:
        """Get Agent Scoring Rules for a program

        GET /api/v2/quality/programs/{programId}/agentscoringrules
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:scoringRule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-programs--programId--agentscoringrules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/programs/{programId}/agentscoringrules',
            path_params={'programId': program_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_program_agentscoringrules(
        self,
        *,
        program_id: str,
        body: _schemas.AgentScoringRule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScoringRule:
        """Create an Agent Scoring Rule

        POST /api/v2/quality/programs/{programId}/agentscoringrules
        OAuth Scopes: quality
        Permissions (ANY): quality:scoringRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-programs--programId--agentscoringrules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/programs/{programId}/agentscoringrules',
            path_params={'programId': program_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_program_agentscoringrule(
        self,
        *,
        program_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScoringRule:
        """Get an Agent Scoring Rule

        GET /api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:scoringRule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-programs--programId--agentscoringrules--ruleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}',
            path_params={'programId': program_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_quality_program_agentscoringrule(
        self,
        *,
        program_id: str,
        rule_id: str,
        body: _schemas.AgentScoringRule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentScoringRule:
        """Update an Agent Scoring Rule

        PUT /api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}
        OAuth Scopes: quality
        Permissions (ANY): quality:scoringRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-programs--programId--agentscoringrules--ruleId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}',
            path_params={'programId': program_id, 'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_quality_program_agentscoringrule(
        self,
        *,
        program_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an Agent Scoring Rule

        DELETE /api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}
        OAuth Scopes: quality
        Permissions (ANY): quality:scoringRule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-quality-programs--programId--agentscoringrules--ruleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/quality/programs/{programId}/agentscoringrules/{ruleId}',
            path_params={'programId': program_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_publishedforms(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Get the published evaluation forms.

        GET /api/v2/quality/publishedforms
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: pageSize, pageNumber, name, onlyLatestPerContext, evaluationFormType
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_publishedforms(
        self,
        *,
        body: _schemas.PublishForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Publish an evaluation form.

        POST /api/v2/quality/publishedforms
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-publishedforms
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/publishedforms',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_publishedforms_evaluations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponseEntityListing:
        """Get the published evaluation forms.

        GET /api/v2/quality/publishedforms/evaluations
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Query params: pageSize, pageNumber, name, onlyLatestPerContext, evaluationFormType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-evaluations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/evaluations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_publishedforms_evaluations(
        self,
        *,
        body: _schemas.PublishForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Publish an evaluation form.

        POST /api/v2/quality/publishedforms/evaluations
        OAuth Scopes: quality
        Permissions (ANY): quality:evaluationForm:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-publishedforms-evaluations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/publishedforms/evaluations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_publishedforms_evaluations_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormDivisionViewListing:
        """Get the published evaluation forms across any division.

        GET /api/v2/quality/publishedforms/evaluations/divisionviews
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:evaluationForm:search
        Query params: pageSize, pageNumber, name, evaluationFormType, divisionId, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-evaluations-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/evaluations/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_publishedforms_evaluations_divisionview(
        self,
        *,
        evaluation_form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormDivisionView:
        """Get the most recent published version of an evaluation form across any division.

        GET /api/v2/quality/publishedforms/evaluations/divisionviews/{evaluationFormId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:evaluationForm:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-evaluations-divisionviews--evaluationFormId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/evaluations/divisionviews/{evaluationFormId}',
            path_params={'evaluationFormId': evaluation_form_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_publishedforms_evaluation(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Get the most recent published version of an evaluation form.

        GET /api/v2/quality/publishedforms/evaluations/{formId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-evaluations--formId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/evaluations/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_publishedforms_surveys(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyFormEntityListing:
        """Get the published survey forms.

        GET /api/v2/quality/publishedforms/surveys
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:view
        Query params: pageSize, pageNumber, name, onlyLatestEnabledPerContext
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-surveys
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/surveys',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_publishedforms_surveys(
        self,
        *,
        body: _schemas.PublishForm | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyForm:
        """Publish a survey form.

        POST /api/v2/quality/publishedforms/surveys
        OAuth Scopes: quality
        Permissions (ALL): quality:surveyForm:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-publishedforms-surveys
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/publishedforms/surveys',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_publishedforms_surveys_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyFormDivisionViewListing:
        """Get the published and enabled survey forms across any division.

        GET /api/v2/quality/publishedforms/surveys/divisionviews
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:search
        Query params: pageSize, pageNumber, name, divisionId, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-surveys-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/surveys/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_publishedforms_surveys_divisionview(
        self,
        *,
        survey_form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyFormDivisionView:
        """Get the most recent published version of an enabled survey form across any division.

        GET /api/v2/quality/publishedforms/surveys/divisionviews/{surveyFormId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-surveys-divisionviews--surveyFormId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/surveys/divisionviews/{surveyFormId}',
            path_params={'surveyFormId': survey_form_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_publishedforms_survey(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyForm:
        """Get the most recent published version of a survey form.

        GET /api/v2/quality/publishedforms/surveys/{formId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ALL): quality:surveyForm:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms-surveys--formId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/surveys/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_publishedform(
        self,
        *,
        form_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EvaluationFormResponse:
        """Get the published evaluation forms.

        GET /api/v2/quality/publishedforms/{formId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:evaluationForm:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-publishedforms--formId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/publishedforms/{formId}',
            path_params={'formId': form_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_surveys(
        self,
        *,
        body: _schemas.CreateSurveyRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateSurveyResponse:
        """Create a survey for a conversation

        POST /api/v2/quality/surveys
        OAuth Scopes: quality
        Permissions (ANY): quality:survey:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-surveys
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/surveys',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_surveys_scorable(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScorableSurvey:
        """Get a survey as an end-customer, for the purposes of scoring it.

        GET /api/v2/quality/surveys/scorable
        Query params: customerSurveyUrl
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-surveys-scorable
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/surveys/scorable',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_quality_surveys_scorable(
        self,
        *,
        body: _schemas.ScorableSurvey | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScorableSurvey:
        """Update a survey as an end-customer, for the purposes of scoring it.

        PUT /api/v2/quality/surveys/scorable
        Query params: customerSurveyUrl
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-quality-surveys-scorable
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/quality/surveys/scorable',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_quality_surveys_scoring(
        self,
        *,
        body: _schemas.SurveyFormAndScoringSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SurveyScoringSet:
        """Score survey

        POST /api/v2/quality/surveys/scoring
        OAuth Scopes: quality
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-quality-surveys-scoring
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/quality/surveys/scoring',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_quality_survey(
        self,
        *,
        survey_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Survey:
        """Get a survey for a conversation

        GET /api/v2/quality/surveys/{surveyId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): quality:survey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-quality-surveys--surveyId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/quality/surveys/{surveyId}',
            path_params={'surveyId': survey_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['QualityApi', 'AsyncQualityApi']
