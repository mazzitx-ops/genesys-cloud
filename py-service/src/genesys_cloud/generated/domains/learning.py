"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Learning (learning) — 37 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class LearningApi:
    """Synchronous Learning API (37 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_learning_assessments_scoring(
        self,
        *,
        body: _schemas.LearningAssessmentScoringRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssessmentScoringSet:
        """Score learning assessment for preview

        POST /api/v2/learning/assessments/scoring
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:module:add, learning:module:edit, learning:module:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assessments-scoring
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/assessments/scoring',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_learning_assignments(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentsDomainEntity:
        """List of Learning module Assignments

        GET /api/v2/learning/assignments
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:assignment:view
        Query params: moduleId, interval, completionInterval, overdue, pageSize, pageNumber, pass, minPercentageScore, maxPercentageScore, sortOrder, sortBy, userId, types, states, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-assignments
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/assignments',
            query=query,
            query_collection_formats={'userId': 'multi', 'types': 'multi', 'states': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_learning_assignments(
        self,
        *,
        body: _schemas.LearningAssignmentCreate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Create Learning Assignment

        POST /api/v2/learning/assignments
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:add, learning:assignmentOnSchedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/assignments',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_learning_assignments_aggregates_query(
        self,
        *,
        body: _schemas.LearningAssignmentAggregateParam | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentAggregateResponse:
        """Retrieve aggregated assignment data

        POST /api/v2/learning/assignments/aggregates/query
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:assignment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/assignments/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_learning_assignments_bulkadd(
        self,
        *,
        body: list[_schemas.LearningAssignmentItem] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentBulkAddResponse:
        """Add multiple learning assignments

        POST /api/v2/learning/assignments/bulkadd
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments-bulkadd
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/assignments/bulkadd',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_learning_assignments_bulkremove(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentBulkRemoveResponse:
        """Remove multiple Learning Assignments

        POST /api/v2/learning/assignments/bulkremove
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments-bulkremove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/assignments/bulkremove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_learning_assignments_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentsDomainEntity:
        """List of Learning Assignments assigned to current user

        GET /api/v2/learning/assignments/me
        OAuth Scopes: learning, learning:readonly
        Query params: moduleId, interval, completionInterval, overdue, pageSize, pageNumber, pass, minPercentageScore, maxPercentageScore, sortOrder, sortBy, types, states, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-assignments-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/assignments/me',
            query=query,
            query_collection_formats={'types': 'multi', 'states': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_learning_assignment(
        self,
        *,
        assignment_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Get Learning Assignment

        GET /api/v2/learning/assignments/{assignmentId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:assignment:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-assignments--assignmentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/assignments/{assignmentId}',
            path_params={'assignmentId': assignment_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_learning_assignment(
        self,
        *,
        assignment_id: str,
        body: _schemas.LearningAssignmentUpdate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Update Learning Assignment

        PATCH /api/v2/learning/assignments/{assignmentId}
        OAuth Scopes: learning
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-learning-assignments--assignmentId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/learning/assignments/{assignmentId}',
            path_params={'assignmentId': assignment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_learning_assignment(
        self,
        *,
        assignment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a learning assignment

        DELETE /api/v2/learning/assignments/{assignmentId}
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-learning-assignments--assignmentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/learning/assignments/{assignmentId}',
            path_params={'assignmentId': assignment_id},
            headers=headers,
            timeout=timeout,
        )

    def post_learning_assignment_reassign(
        self,
        *,
        assignment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Reassign Learning Assignment

        POST /api/v2/learning/assignments/{assignmentId}/reassign
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments--assignmentId--reassign
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/assignments/{assignmentId}/reassign',
            path_params={'assignmentId': assignment_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_learning_assignment_reschedule(
        self,
        *,
        assignment_id: str,
        body: _schemas.LearningAssignmentReschedule | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Reschedule Learning Assignment

        PATCH /api/v2/learning/assignments/{assignmentId}/reschedule
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:reschedule
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-learning-assignments--assignmentId--reschedule
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/learning/assignments/{assignmentId}/reschedule',
            path_params={'assignmentId': assignment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_learning_assignment_reset(
        self,
        *,
        assignment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Reset Learning Assignment

        POST /api/v2/learning/assignments/{assignmentId}/reset
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:reset
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments--assignmentId--reset
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/assignments/{assignmentId}/reset',
            path_params={'assignmentId': assignment_id},
            headers=headers,
            timeout=timeout,
        )

    def get_learning_assignment_step(
        self,
        *,
        assignment_id: str,
        step_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentStep:
        """Get Learning Assignment Step

        GET /api/v2/learning/assignments/{assignmentId}/steps/{stepId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:assignment:viewOwn
        Query params: shareableContentObjectId, defaultShareableContentObject, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-assignments--assignmentId--steps--stepId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/assignments/{assignmentId}/steps/{stepId}',
            path_params={'assignmentId': assignment_id, 'stepId': step_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_learning_assignment_step(
        self,
        *,
        assignment_id: str,
        step_id: str,
        body: _schemas.LearningAssignmentStep | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentStep:
        """Update Learning Assignment Step

        PATCH /api/v2/learning/assignments/{assignmentId}/steps/{stepId}
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:editOwn
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-learning-assignments--assignmentId--steps--stepId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/learning/assignments/{assignmentId}/steps/{stepId}',
            path_params={'assignmentId': assignment_id, 'stepId': step_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_learning_modules(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModuleList:
        """Get all learning modules of an organization

        GET /api/v2/learning/modules
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:module:view
        Query params: types, pageSize, pageNumber, sortOrder, sortBy, searchTerm, expand, statuses, externalIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/modules',
            query=query,
            query_collection_formats={'types': 'multi', 'expand': 'multi', 'statuses': 'multi', 'externalIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_learning_modules(
        self,
        *,
        body: _schemas.LearningModuleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModule:
        """Create a new learning module

        POST /api/v2/learning/modules
        OAuth Scopes: learning
        Permissions (ANY): learning:module:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-modules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/modules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_learning_modules_assignments(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedLearningModuleDomainEntityListing:
        """Get all learning modules of an organization including assignments for a specific user

        GET /api/v2/learning/modules/assignments
        OAuth Scopes: learning, learning:readonly
        Permissions (ALL): learning:assignment:view, learning:module:view
        Query params: userIds, pageSize, pageNumber, searchTerm, overdue, assignmentStates, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules-assignments
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/modules/assignments',
            query=query,
            query_collection_formats={'userIds': 'multi', 'assignmentStates': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_learning_modules_coverart_cover_art_id(
        self,
        *,
        cover_art_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModuleCoverArtResponse:
        """Get a specific Learning Module cover art using ID

        GET /api/v2/learning/modules/coverart/{coverArtId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:coverart:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules-coverart--coverArtId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/modules/coverart/{coverArtId}',
            path_params={'coverArtId': cover_art_id},
            headers=headers,
            timeout=timeout,
        )

    def get_learning_module(
        self,
        *,
        module_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModule:
        """Get a learning module

        GET /api/v2/learning/modules/{moduleId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:module:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/modules/{moduleId}',
            path_params={'moduleId': module_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_learning_module(
        self,
        *,
        module_id: str,
        body: _schemas.LearningModuleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModule:
        """Update a learning module

        PUT /api/v2/learning/modules/{moduleId}
        OAuth Scopes: learning
        Permissions (ANY): learning:module:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-learning-modules--moduleId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/learning/modules/{moduleId}',
            path_params={'moduleId': module_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_learning_module(
        self,
        *,
        module_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a learning module

        DELETE /api/v2/learning/modules/{moduleId}
        OAuth Scopes: learning
        Permissions (ANY): learning:module:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-learning-modules--moduleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/learning/modules/{moduleId}',
            path_params={'moduleId': module_id},
            headers=headers,
            timeout=timeout,
        )

    def post_learning_module_jobs(
        self,
        *,
        module_id: str,
        body: _schemas.LearningModuleJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModuleJobResponse:
        """Starts a specified operation on learning module

        POST /api/v2/learning/modules/{moduleId}/jobs
        OAuth Scopes: learning
        Permissions (ANY): learning:module:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-modules--moduleId--jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/modules/{moduleId}/jobs',
            path_params={'moduleId': module_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_learning_module_job(
        self,
        *,
        module_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModuleJobResponse:
        """Get a specific Learning Module job status

        GET /api/v2/learning/modules/{moduleId}/jobs/{jobId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:module:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId--jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/modules/{moduleId}/jobs/{jobId}',
            path_params={'moduleId': module_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_learning_module_preview(
        self,
        *,
        module_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModulePreviewGetResponse:
        """Get a learning module preview

        GET /api/v2/learning/modules/{moduleId}/preview
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:module:preview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId--preview
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/modules/{moduleId}/preview',
            path_params={'moduleId': module_id},
            headers=headers,
            timeout=timeout,
        )

    def put_learning_module_preview(
        self,
        *,
        module_id: str,
        body: _schemas.LearningModulePreviewUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModulePreviewUpdateResponse:
        """Update a learning module preview

        PUT /api/v2/learning/modules/{moduleId}/preview
        OAuth Scopes: learning
        Permissions (ANY): learning:module:preview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-learning-modules--moduleId--preview
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/learning/modules/{moduleId}/preview',
            path_params={'moduleId': module_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_learning_module_publish(
        self,
        *,
        module_id: str,
        body: _schemas.LearningModulePublishRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModulePublishResponse:
        """Publish a Learning module

        POST /api/v2/learning/modules/{moduleId}/publish
        OAuth Scopes: learning
        Permissions (ANY): learning:module:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-modules--moduleId--publish
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/modules/{moduleId}/publish',
            path_params={'moduleId': module_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_learning_module_rule(
        self,
        *,
        module_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModuleRule:
        """Get a learning module rule

        GET /api/v2/learning/modules/{moduleId}/rule
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:rule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId--rule
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/modules/{moduleId}/rule',
            path_params={'moduleId': module_id},
            headers=headers,
            timeout=timeout,
        )

    def put_learning_module_rule(
        self,
        *,
        module_id: str,
        body: _schemas.LearningModuleRule | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModuleRule:
        """Update a learning module rule

        PUT /api/v2/learning/modules/{moduleId}/rule
        OAuth Scopes: learning
        Permissions (ANY): learning:rule:edit
        Query params: assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-learning-modules--moduleId--rule
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/learning/modules/{moduleId}/rule',
            path_params={'moduleId': module_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_learning_module_user_assignments(
        self,
        *,
        module_id: str,
        user_id: str,
        body: _schemas.LearningAssignmentExternalUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Update an external assignment for a specific user

        PATCH /api/v2/learning/modules/{moduleId}/users/{userId}/assignments
        OAuth Scopes: learning
        Permissions (ALL): learning:externalAssignment:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-learning-modules--moduleId--users--userId--assignments
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/learning/modules/{moduleId}/users/{userId}/assignments',
            path_params={'moduleId': module_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_learning_module_version(
        self,
        *,
        module_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModule:
        """Get specific version of a published module

        GET /api/v2/learning/modules/{moduleId}/versions/{versionId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:module:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/modules/{moduleId}/versions/{versionId}',
            path_params={'moduleId': module_id, 'versionId': version_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_learning_rules_query(
        self,
        *,
        body: _schemas.LearningAssignmentUserQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentUserListing:
        """Get users for learning module rule

        POST /api/v2/learning/rules/query
        OAuth Scopes: learning
        Permissions (ANY): learning:rule:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-rules-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/rules/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_learning_scheduleslots_jobs(
        self,
        *,
        body: _schemas.LearningScheduleSlotsJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningScheduleSlotsJobResponse:
        """Start job to retrieve slots where a learning activity can be scheduled.

        POST /api/v2/learning/scheduleslots/jobs
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:scheduleSlotJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-scheduleslots-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/scheduleslots/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_learning_scheduleslots_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningScheduleSlotsJobResponse:
        """Retrieve the status of the job for the slots where a learning activity can be scheduled.

        GET /api/v2/learning/scheduleslots/jobs/{jobId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:scheduleSlotJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-scheduleslots-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/scheduleslots/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_learning_scheduleslots_query(
        self,
        *,
        body: _schemas.LearningScheduleSlotsQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningScheduleSlotsQueryResponse:
        """Get list of possible slots where a learning activity can be scheduled.

        POST /api/v2/learning/scheduleslots/query
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:scheduleSlot:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-scheduleslots-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/scheduleslots/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_learning_scorm(
        self,
        *,
        body: _schemas.LearningScormUploadRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningScormUploadResponse:
        """Create a SCORM package upload request

        POST /api/v2/learning/scorm
        OAuth Scopes: learning
        Permissions (ANY): learning:scorm:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-scorm
        """
        return self._http.request(
            method='POST',
            path='/api/v2/learning/scorm',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_learning_scorm_scorm_id(
        self,
        *,
        scorm_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningScormResponse:
        """Get Learning SCORM Result

        GET /api/v2/learning/scorm/{scormId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:scorm:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-scorm--scormId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/learning/scorm/{scormId}',
            path_params={'scormId': scorm_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncLearningApi:
    """Asynchronous Learning API (37 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_learning_assessments_scoring(
        self,
        *,
        body: _schemas.LearningAssessmentScoringRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssessmentScoringSet:
        """Score learning assessment for preview

        POST /api/v2/learning/assessments/scoring
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:module:add, learning:module:edit, learning:module:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assessments-scoring
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/assessments/scoring',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_assignments(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentsDomainEntity:
        """List of Learning module Assignments

        GET /api/v2/learning/assignments
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:assignment:view
        Query params: moduleId, interval, completionInterval, overdue, pageSize, pageNumber, pass, minPercentageScore, maxPercentageScore, sortOrder, sortBy, userId, types, states, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-assignments
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/assignments',
            query=query,
            query_collection_formats={'userId': 'multi', 'types': 'multi', 'states': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_assignments(
        self,
        *,
        body: _schemas.LearningAssignmentCreate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Create Learning Assignment

        POST /api/v2/learning/assignments
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:add, learning:assignmentOnSchedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/assignments',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_assignments_aggregates_query(
        self,
        *,
        body: _schemas.LearningAssignmentAggregateParam | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentAggregateResponse:
        """Retrieve aggregated assignment data

        POST /api/v2/learning/assignments/aggregates/query
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:assignment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/assignments/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_assignments_bulkadd(
        self,
        *,
        body: list[_schemas.LearningAssignmentItem] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentBulkAddResponse:
        """Add multiple learning assignments

        POST /api/v2/learning/assignments/bulkadd
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments-bulkadd
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/assignments/bulkadd',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_assignments_bulkremove(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentBulkRemoveResponse:
        """Remove multiple Learning Assignments

        POST /api/v2/learning/assignments/bulkremove
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments-bulkremove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/assignments/bulkremove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_assignments_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentsDomainEntity:
        """List of Learning Assignments assigned to current user

        GET /api/v2/learning/assignments/me
        OAuth Scopes: learning, learning:readonly
        Query params: moduleId, interval, completionInterval, overdue, pageSize, pageNumber, pass, minPercentageScore, maxPercentageScore, sortOrder, sortBy, types, states, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-assignments-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/assignments/me',
            query=query,
            query_collection_formats={'types': 'multi', 'states': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_assignment(
        self,
        *,
        assignment_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Get Learning Assignment

        GET /api/v2/learning/assignments/{assignmentId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:assignment:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-assignments--assignmentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/assignments/{assignmentId}',
            path_params={'assignmentId': assignment_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_learning_assignment(
        self,
        *,
        assignment_id: str,
        body: _schemas.LearningAssignmentUpdate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Update Learning Assignment

        PATCH /api/v2/learning/assignments/{assignmentId}
        OAuth Scopes: learning
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-learning-assignments--assignmentId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/learning/assignments/{assignmentId}',
            path_params={'assignmentId': assignment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_learning_assignment(
        self,
        *,
        assignment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a learning assignment

        DELETE /api/v2/learning/assignments/{assignmentId}
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-learning-assignments--assignmentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/learning/assignments/{assignmentId}',
            path_params={'assignmentId': assignment_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_assignment_reassign(
        self,
        *,
        assignment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Reassign Learning Assignment

        POST /api/v2/learning/assignments/{assignmentId}/reassign
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments--assignmentId--reassign
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/assignments/{assignmentId}/reassign',
            path_params={'assignmentId': assignment_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_learning_assignment_reschedule(
        self,
        *,
        assignment_id: str,
        body: _schemas.LearningAssignmentReschedule | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Reschedule Learning Assignment

        PATCH /api/v2/learning/assignments/{assignmentId}/reschedule
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:reschedule
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-learning-assignments--assignmentId--reschedule
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/learning/assignments/{assignmentId}/reschedule',
            path_params={'assignmentId': assignment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_assignment_reset(
        self,
        *,
        assignment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Reset Learning Assignment

        POST /api/v2/learning/assignments/{assignmentId}/reset
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:reset
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-assignments--assignmentId--reset
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/assignments/{assignmentId}/reset',
            path_params={'assignmentId': assignment_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_assignment_step(
        self,
        *,
        assignment_id: str,
        step_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentStep:
        """Get Learning Assignment Step

        GET /api/v2/learning/assignments/{assignmentId}/steps/{stepId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:assignment:viewOwn
        Query params: shareableContentObjectId, defaultShareableContentObject, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-assignments--assignmentId--steps--stepId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/assignments/{assignmentId}/steps/{stepId}',
            path_params={'assignmentId': assignment_id, 'stepId': step_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_learning_assignment_step(
        self,
        *,
        assignment_id: str,
        step_id: str,
        body: _schemas.LearningAssignmentStep | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentStep:
        """Update Learning Assignment Step

        PATCH /api/v2/learning/assignments/{assignmentId}/steps/{stepId}
        OAuth Scopes: learning
        Permissions (ANY): learning:assignment:editOwn
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-learning-assignments--assignmentId--steps--stepId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/learning/assignments/{assignmentId}/steps/{stepId}',
            path_params={'assignmentId': assignment_id, 'stepId': step_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_modules(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModuleList:
        """Get all learning modules of an organization

        GET /api/v2/learning/modules
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:module:view
        Query params: types, pageSize, pageNumber, sortOrder, sortBy, searchTerm, expand, statuses, externalIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/modules',
            query=query,
            query_collection_formats={'types': 'multi', 'expand': 'multi', 'statuses': 'multi', 'externalIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_modules(
        self,
        *,
        body: _schemas.LearningModuleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModule:
        """Create a new learning module

        POST /api/v2/learning/modules
        OAuth Scopes: learning
        Permissions (ANY): learning:module:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-modules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/modules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_modules_assignments(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedLearningModuleDomainEntityListing:
        """Get all learning modules of an organization including assignments for a specific user

        GET /api/v2/learning/modules/assignments
        OAuth Scopes: learning, learning:readonly
        Permissions (ALL): learning:assignment:view, learning:module:view
        Query params: userIds, pageSize, pageNumber, searchTerm, overdue, assignmentStates, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules-assignments
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/modules/assignments',
            query=query,
            query_collection_formats={'userIds': 'multi', 'assignmentStates': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_modules_coverart_cover_art_id(
        self,
        *,
        cover_art_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModuleCoverArtResponse:
        """Get a specific Learning Module cover art using ID

        GET /api/v2/learning/modules/coverart/{coverArtId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:coverart:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules-coverart--coverArtId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/modules/coverart/{coverArtId}',
            path_params={'coverArtId': cover_art_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_module(
        self,
        *,
        module_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModule:
        """Get a learning module

        GET /api/v2/learning/modules/{moduleId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:module:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/modules/{moduleId}',
            path_params={'moduleId': module_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_learning_module(
        self,
        *,
        module_id: str,
        body: _schemas.LearningModuleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModule:
        """Update a learning module

        PUT /api/v2/learning/modules/{moduleId}
        OAuth Scopes: learning
        Permissions (ANY): learning:module:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-learning-modules--moduleId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/learning/modules/{moduleId}',
            path_params={'moduleId': module_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_learning_module(
        self,
        *,
        module_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a learning module

        DELETE /api/v2/learning/modules/{moduleId}
        OAuth Scopes: learning
        Permissions (ANY): learning:module:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-learning-modules--moduleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/learning/modules/{moduleId}',
            path_params={'moduleId': module_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_module_jobs(
        self,
        *,
        module_id: str,
        body: _schemas.LearningModuleJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModuleJobResponse:
        """Starts a specified operation on learning module

        POST /api/v2/learning/modules/{moduleId}/jobs
        OAuth Scopes: learning
        Permissions (ANY): learning:module:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-modules--moduleId--jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/modules/{moduleId}/jobs',
            path_params={'moduleId': module_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_module_job(
        self,
        *,
        module_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModuleJobResponse:
        """Get a specific Learning Module job status

        GET /api/v2/learning/modules/{moduleId}/jobs/{jobId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:module:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId--jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/modules/{moduleId}/jobs/{jobId}',
            path_params={'moduleId': module_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_module_preview(
        self,
        *,
        module_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModulePreviewGetResponse:
        """Get a learning module preview

        GET /api/v2/learning/modules/{moduleId}/preview
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:module:preview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId--preview
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/modules/{moduleId}/preview',
            path_params={'moduleId': module_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_learning_module_preview(
        self,
        *,
        module_id: str,
        body: _schemas.LearningModulePreviewUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModulePreviewUpdateResponse:
        """Update a learning module preview

        PUT /api/v2/learning/modules/{moduleId}/preview
        OAuth Scopes: learning
        Permissions (ANY): learning:module:preview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-learning-modules--moduleId--preview
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/learning/modules/{moduleId}/preview',
            path_params={'moduleId': module_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_module_publish(
        self,
        *,
        module_id: str,
        body: _schemas.LearningModulePublishRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModulePublishResponse:
        """Publish a Learning module

        POST /api/v2/learning/modules/{moduleId}/publish
        OAuth Scopes: learning
        Permissions (ANY): learning:module:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-modules--moduleId--publish
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/modules/{moduleId}/publish',
            path_params={'moduleId': module_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_module_rule(
        self,
        *,
        module_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModuleRule:
        """Get a learning module rule

        GET /api/v2/learning/modules/{moduleId}/rule
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:rule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId--rule
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/modules/{moduleId}/rule',
            path_params={'moduleId': module_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_learning_module_rule(
        self,
        *,
        module_id: str,
        body: _schemas.LearningModuleRule | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModuleRule:
        """Update a learning module rule

        PUT /api/v2/learning/modules/{moduleId}/rule
        OAuth Scopes: learning
        Permissions (ANY): learning:rule:edit
        Query params: assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-learning-modules--moduleId--rule
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/learning/modules/{moduleId}/rule',
            path_params={'moduleId': module_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_learning_module_user_assignments(
        self,
        *,
        module_id: str,
        user_id: str,
        body: _schemas.LearningAssignmentExternalUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignment:
        """Update an external assignment for a specific user

        PATCH /api/v2/learning/modules/{moduleId}/users/{userId}/assignments
        OAuth Scopes: learning
        Permissions (ALL): learning:externalAssignment:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-learning-modules--moduleId--users--userId--assignments
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/learning/modules/{moduleId}/users/{userId}/assignments',
            path_params={'moduleId': module_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_module_version(
        self,
        *,
        module_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningModule:
        """Get specific version of a published module

        GET /api/v2/learning/modules/{moduleId}/versions/{versionId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:module:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-modules--moduleId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/modules/{moduleId}/versions/{versionId}',
            path_params={'moduleId': module_id, 'versionId': version_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_rules_query(
        self,
        *,
        body: _schemas.LearningAssignmentUserQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningAssignmentUserListing:
        """Get users for learning module rule

        POST /api/v2/learning/rules/query
        OAuth Scopes: learning
        Permissions (ANY): learning:rule:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-rules-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/rules/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_scheduleslots_jobs(
        self,
        *,
        body: _schemas.LearningScheduleSlotsJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningScheduleSlotsJobResponse:
        """Start job to retrieve slots where a learning activity can be scheduled.

        POST /api/v2/learning/scheduleslots/jobs
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:scheduleSlotJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-scheduleslots-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/scheduleslots/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_scheduleslots_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningScheduleSlotsJobResponse:
        """Retrieve the status of the job for the slots where a learning activity can be scheduled.

        GET /api/v2/learning/scheduleslots/jobs/{jobId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:scheduleSlotJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-scheduleslots-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/scheduleslots/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_scheduleslots_query(
        self,
        *,
        body: _schemas.LearningScheduleSlotsQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningScheduleSlotsQueryResponse:
        """Get list of possible slots where a learning activity can be scheduled.

        POST /api/v2/learning/scheduleslots/query
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:scheduleSlot:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-scheduleslots-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/scheduleslots/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_learning_scorm(
        self,
        *,
        body: _schemas.LearningScormUploadRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningScormUploadResponse:
        """Create a SCORM package upload request

        POST /api/v2/learning/scorm
        OAuth Scopes: learning
        Permissions (ANY): learning:scorm:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-learning-scorm
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/learning/scorm',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_learning_scorm_scorm_id(
        self,
        *,
        scorm_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LearningScormResponse:
        """Get Learning SCORM Result

        GET /api/v2/learning/scorm/{scormId}
        OAuth Scopes: learning, learning:readonly
        Permissions (ANY): learning:scorm:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-learning-scorm--scormId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/learning/scorm/{scormId}',
            path_params={'scormId': scorm_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['LearningApi', 'AsyncLearningApi']
