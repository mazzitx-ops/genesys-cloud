"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Agent Assistants (agent-assistants) — 23 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class AgentAssistantsApi:
    """Synchronous Agent Assistants API (23 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_assistants(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantListing:
        """Get all assistants.

        GET /api/v2/assistants
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:assistant:view
        Query params: before, after, limit, pageSize, name, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_assistants(
        self,
        *,
        body: _schemas.Assistant | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Assistant:
        """Create an Assistant.

        POST /api/v2/assistants
        OAuth Scopes: assistants
        Permissions (ALL): assistants:assistant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants
        """
        return self._http.request(
            method='POST',
            path='/api/v2/assistants',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_assistants_agentchecklists(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklistListing:
        """Get the list of agent checklists

        GET /api/v2/assistants/agentchecklists
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:agentchecklist:view
        Query params: before, after, pageSize, namePrefix, language, sortOrder, sortBy, agentChecklistIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-agentchecklists
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants/agentchecklists',
            query=query,
            query_collection_formats={'agentChecklistIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_assistants_agentchecklists(
        self,
        *,
        body: _schemas.AgentChecklist | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklist:
        """Create an agent checklist

        POST /api/v2/assistants/agentchecklists
        OAuth Scopes: assistants
        Permissions (ALL): assistants:agentchecklist:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants-agentchecklists
        """
        return self._http.request(
            method='POST',
            path='/api/v2/assistants/agentchecklists',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_assistants_agentchecklists_languages(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EntityListing:
        """Get the list of supported languages

        GET /api/v2/assistants/agentchecklists/languages
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:agentchecklist:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-agentchecklists-languages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants/agentchecklists/languages',
            headers=headers,
            timeout=timeout,
        )

    def get_assistants_agentchecklist(
        self,
        *,
        agent_checklist_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklist:
        """Get an agent checklist

        GET /api/v2/assistants/agentchecklists/{agentChecklistId}
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:agentchecklist:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-agentchecklists--agentChecklistId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants/agentchecklists/{agentChecklistId}',
            path_params={'agentChecklistId': agent_checklist_id},
            headers=headers,
            timeout=timeout,
        )

    def put_assistants_agentchecklist(
        self,
        *,
        agent_checklist_id: str,
        body: _schemas.AgentChecklist | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklist:
        """Update an agent checklist

        PUT /api/v2/assistants/agentchecklists/{agentChecklistId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:agentchecklist:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-assistants-agentchecklists--agentChecklistId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/assistants/agentchecklists/{agentChecklistId}',
            path_params={'agentChecklistId': agent_checklist_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_assistants_agentchecklist(
        self,
        *,
        agent_checklist_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an agent checklist

        DELETE /api/v2/assistants/agentchecklists/{agentChecklistId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:agentchecklist:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants-agentchecklists--agentChecklistId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/assistants/agentchecklists/{agentChecklistId}',
            path_params={'agentChecklistId': agent_checklist_id},
            headers=headers,
            timeout=timeout,
        )

    def get_assistants_queues(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueueListing:
        """Get all queues assigned to any assistant.

        GET /api/v2/assistants/queues
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:queue:view
        Query params: before, after, pageSize, queueIds, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-queues
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants/queues',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_assistant(
        self,
        *,
        assistant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Assistant:
        """Get an assistant.

        GET /api/v2/assistants/{assistantId}
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:assistant:view
        Query params: expand, languageVariation, fallbackToPrimaryAssistant
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}',
            path_params={'assistantId': assistant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_assistant(
        self,
        *,
        assistant_id: str,
        body: _schemas.Assistant | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Assistant:
        """Update an assistant.

        PATCH /api/v2/assistants/{assistantId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:assistant:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-assistants--assistantId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/assistants/{assistantId}',
            path_params={'assistantId': assistant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_assistant(
        self,
        *,
        assistant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an assistant.

        DELETE /api/v2/assistants/{assistantId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:assistant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants--assistantId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/assistants/{assistantId}',
            path_params={'assistantId': assistant_id},
            headers=headers,
            timeout=timeout,
        )

    def get_assistant_queues(
        self,
        *,
        assistant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueueListing:
        """Get all the queues associated with an assistant.

        GET /api/v2/assistants/{assistantId}/queues
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:queue:view
        Query params: before, after, pageSize, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--queues
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}/queues',
            path_params={'assistantId': assistant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_assistant_queues(
        self,
        *,
        assistant_id: str,
        body: list[_schemas.AssistantQueue] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueueListing:
        """Update Queues for an Assistant.

        PATCH /api/v2/assistants/{assistantId}/queues
        OAuth Scopes: assistants
        Permissions (ALL): assistants:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-assistants--assistantId--queues
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/assistants/{assistantId}/queues',
            path_params={'assistantId': assistant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_assistant_queues(
        self,
        *,
        assistant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Disassociate the queues from an assistant for the given assistant ID and queue IDs.

        DELETE /api/v2/assistants/{assistantId}/queues
        OAuth Scopes: assistants
        Permissions (ALL): assistants:queue:delete
        Query params: queueIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants--assistantId--queues
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/assistants/{assistantId}/queues',
            path_params={'assistantId': assistant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_assistant_queue(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueue:
        """Get queue Information for an assistant.

        GET /api/v2/assistants/{assistantId}/queues/{queueId}
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:queue:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--queues--queueId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_assistant_queue(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        body: _schemas.AssistantQueue | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueue:
        """Create a queue assistant association.

        PUT /api/v2/assistants/{assistantId}/queues/{queueId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-assistants--assistantId--queues--queueId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_assistant_queue(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Disassociate a queue from an assistant.

        DELETE /api/v2/assistants/{assistantId}/queues/{queueId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:queue:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants--assistantId--queues--queueId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            headers=headers,
            timeout=timeout,
        )

    def post_assistant_queue_users_bulk_add(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        body: _schemas.AssistantQueueUsersBulkAddRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse | None:
        """Bulk add users to assistant-queue (requires manual assignment mode).

        POST /api/v2/assistants/{assistantId}/queues/{queueId}/users/bulk/add
        OAuth Scopes: assistants
        Permissions (ANY): assistants:queueUserAssignment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--queues--queueId--users-bulk-add
        """
        return self._http.request(
            method='POST',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}/users/bulk/add',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_assistant_queue_users_bulk_remove(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        body: _schemas.AssistantQueueUsersBulkRemoveRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse | None:
        """Bulk remove users from assistant-queue (requires manual assignment mode).

        POST /api/v2/assistants/{assistantId}/queues/{queueId}/users/bulk/remove
        OAuth Scopes: assistants
        Permissions (ANY): assistants:queueUserAssignment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--queues--queueId--users-bulk-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}/users/bulk/remove',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_assistant_queue_users_jobs(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        body: _schemas.AssistantQueueUsersJobsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueueUsersJobsResponse:
        """Start a new job to assistant-queue.

        POST /api/v2/assistants/{assistantId}/queues/{queueId}/users/jobs
        OAuth Scopes: assistants
        Permissions (ANY): assistants:queueUserJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--queues--queueId--users-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}/users/jobs',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_assistant_queue_users_job(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueueUsersJobsResponse:
        """Get job details.

        GET /api/v2/assistants/{assistantId}/queues/{queueId}/users/jobs/{jobId}
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ANY): assistants:queueUserJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--queues--queueId--users-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}/users/jobs/{jobId}',
            path_params={'assistantId': assistant_id, 'queueId': queue_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_assistant_queue_users_query(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        body: _schemas.AssistantQueueUsersQueryRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueueUsersQueryResponse:
        """Query for users in the assistant-queue (requires manual assignment mode).

        POST /api/v2/assistants/{assistantId}/queues/{queueId}/users/query
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ANY): assistants:queueUserAssignment:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--queues--queueId--users-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}/users/query',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncAgentAssistantsApi:
    """Asynchronous Agent Assistants API (23 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_assistants(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantListing:
        """Get all assistants.

        GET /api/v2/assistants
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:assistant:view
        Query params: before, after, limit, pageSize, name, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_assistants(
        self,
        *,
        body: _schemas.Assistant | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Assistant:
        """Create an Assistant.

        POST /api/v2/assistants
        OAuth Scopes: assistants
        Permissions (ALL): assistants:assistant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/assistants',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_assistants_agentchecklists(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklistListing:
        """Get the list of agent checklists

        GET /api/v2/assistants/agentchecklists
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:agentchecklist:view
        Query params: before, after, pageSize, namePrefix, language, sortOrder, sortBy, agentChecklistIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-agentchecklists
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants/agentchecklists',
            query=query,
            query_collection_formats={'agentChecklistIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_assistants_agentchecklists(
        self,
        *,
        body: _schemas.AgentChecklist | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklist:
        """Create an agent checklist

        POST /api/v2/assistants/agentchecklists
        OAuth Scopes: assistants
        Permissions (ALL): assistants:agentchecklist:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants-agentchecklists
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/assistants/agentchecklists',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_assistants_agentchecklists_languages(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EntityListing:
        """Get the list of supported languages

        GET /api/v2/assistants/agentchecklists/languages
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:agentchecklist:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-agentchecklists-languages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants/agentchecklists/languages',
            headers=headers,
            timeout=timeout,
        )

    async def get_assistants_agentchecklist(
        self,
        *,
        agent_checklist_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklist:
        """Get an agent checklist

        GET /api/v2/assistants/agentchecklists/{agentChecklistId}
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:agentchecklist:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-agentchecklists--agentChecklistId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants/agentchecklists/{agentChecklistId}',
            path_params={'agentChecklistId': agent_checklist_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_assistants_agentchecklist(
        self,
        *,
        agent_checklist_id: str,
        body: _schemas.AgentChecklist | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklist:
        """Update an agent checklist

        PUT /api/v2/assistants/agentchecklists/{agentChecklistId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:agentchecklist:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-assistants-agentchecklists--agentChecklistId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/assistants/agentchecklists/{agentChecklistId}',
            path_params={'agentChecklistId': agent_checklist_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_assistants_agentchecklist(
        self,
        *,
        agent_checklist_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an agent checklist

        DELETE /api/v2/assistants/agentchecklists/{agentChecklistId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:agentchecklist:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants-agentchecklists--agentChecklistId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/assistants/agentchecklists/{agentChecklistId}',
            path_params={'agentChecklistId': agent_checklist_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_assistants_queues(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueueListing:
        """Get all queues assigned to any assistant.

        GET /api/v2/assistants/queues
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:queue:view
        Query params: before, after, pageSize, queueIds, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-queues
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants/queues',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_assistant(
        self,
        *,
        assistant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Assistant:
        """Get an assistant.

        GET /api/v2/assistants/{assistantId}
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:assistant:view
        Query params: expand, languageVariation, fallbackToPrimaryAssistant
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}',
            path_params={'assistantId': assistant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_assistant(
        self,
        *,
        assistant_id: str,
        body: _schemas.Assistant | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Assistant:
        """Update an assistant.

        PATCH /api/v2/assistants/{assistantId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:assistant:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-assistants--assistantId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/assistants/{assistantId}',
            path_params={'assistantId': assistant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_assistant(
        self,
        *,
        assistant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an assistant.

        DELETE /api/v2/assistants/{assistantId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:assistant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants--assistantId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/assistants/{assistantId}',
            path_params={'assistantId': assistant_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_assistant_queues(
        self,
        *,
        assistant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueueListing:
        """Get all the queues associated with an assistant.

        GET /api/v2/assistants/{assistantId}/queues
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:queue:view
        Query params: before, after, pageSize, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--queues
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}/queues',
            path_params={'assistantId': assistant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_assistant_queues(
        self,
        *,
        assistant_id: str,
        body: list[_schemas.AssistantQueue] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueueListing:
        """Update Queues for an Assistant.

        PATCH /api/v2/assistants/{assistantId}/queues
        OAuth Scopes: assistants
        Permissions (ALL): assistants:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-assistants--assistantId--queues
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/assistants/{assistantId}/queues',
            path_params={'assistantId': assistant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_assistant_queues(
        self,
        *,
        assistant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Disassociate the queues from an assistant for the given assistant ID and queue IDs.

        DELETE /api/v2/assistants/{assistantId}/queues
        OAuth Scopes: assistants
        Permissions (ALL): assistants:queue:delete
        Query params: queueIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants--assistantId--queues
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/assistants/{assistantId}/queues',
            path_params={'assistantId': assistant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_assistant_queue(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueue:
        """Get queue Information for an assistant.

        GET /api/v2/assistants/{assistantId}/queues/{queueId}
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:queue:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--queues--queueId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_assistant_queue(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        body: _schemas.AssistantQueue | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueue:
        """Create a queue assistant association.

        PUT /api/v2/assistants/{assistantId}/queues/{queueId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:queue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-assistants--assistantId--queues--queueId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_assistant_queue(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Disassociate a queue from an assistant.

        DELETE /api/v2/assistants/{assistantId}/queues/{queueId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:queue:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants--assistantId--queues--queueId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_assistant_queue_users_bulk_add(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        body: _schemas.AssistantQueueUsersBulkAddRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse | None:
        """Bulk add users to assistant-queue (requires manual assignment mode).

        POST /api/v2/assistants/{assistantId}/queues/{queueId}/users/bulk/add
        OAuth Scopes: assistants
        Permissions (ANY): assistants:queueUserAssignment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--queues--queueId--users-bulk-add
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}/users/bulk/add',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_assistant_queue_users_bulk_remove(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        body: _schemas.AssistantQueueUsersBulkRemoveRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse | None:
        """Bulk remove users from assistant-queue (requires manual assignment mode).

        POST /api/v2/assistants/{assistantId}/queues/{queueId}/users/bulk/remove
        OAuth Scopes: assistants
        Permissions (ANY): assistants:queueUserAssignment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--queues--queueId--users-bulk-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}/users/bulk/remove',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_assistant_queue_users_jobs(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        body: _schemas.AssistantQueueUsersJobsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueueUsersJobsResponse:
        """Start a new job to assistant-queue.

        POST /api/v2/assistants/{assistantId}/queues/{queueId}/users/jobs
        OAuth Scopes: assistants
        Permissions (ANY): assistants:queueUserJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--queues--queueId--users-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}/users/jobs',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_assistant_queue_users_job(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueueUsersJobsResponse:
        """Get job details.

        GET /api/v2/assistants/{assistantId}/queues/{queueId}/users/jobs/{jobId}
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ANY): assistants:queueUserJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--queues--queueId--users-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}/users/jobs/{jobId}',
            path_params={'assistantId': assistant_id, 'queueId': queue_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_assistant_queue_users_query(
        self,
        *,
        assistant_id: str,
        queue_id: str,
        body: _schemas.AssistantQueueUsersQueryRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantQueueUsersQueryResponse:
        """Query for users in the assistant-queue (requires manual assignment mode).

        POST /api/v2/assistants/{assistantId}/queues/{queueId}/users/query
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ANY): assistants:queueUserAssignment:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--queues--queueId--users-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/assistants/{assistantId}/queues/{queueId}/users/query',
            path_params={'assistantId': assistant_id, 'queueId': queue_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['AgentAssistantsApi', 'AsyncAgentAssistantsApi']
