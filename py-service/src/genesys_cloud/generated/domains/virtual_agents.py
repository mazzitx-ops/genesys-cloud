"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Virtual Agents (virtual-agents) — 11 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class VirtualAgentsApi:
    """Synchronous Virtual Agents API (11 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_agentic_virtualagents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentEntityListing:
        """Get all virtual agents.

        GET /api/v2/agentic/virtualagents
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgent:view
        Query params: name, nameContains, status, sortBy, sortOrder, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_agentic_virtualagents(
        self,
        *,
        body: _schemas.CreateAgenticVirtualAgent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgent:
        """Create a virtual agent.

        POST /api/v2/agentic/virtualagents
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgent:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents
        """
        return self._http.request(
            method='POST',
            path='/api/v2/agentic/virtualagents',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_agentic_virtualagent(
        self,
        *,
        virtual_agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgent:
        """Get virtual agent.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgent:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}',
            path_params={'virtualAgentId': virtual_agent_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_agentic_virtualagent(
        self,
        *,
        virtual_agent_id: str,
        body: _schemas.UpdateAgenticVirtualAgent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgent:
        """Update a virtual agent.

        PATCH /api/v2/agentic/virtualagents/{virtualAgentId}
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-agentic-virtualagents--virtualAgentId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}',
            path_params={'virtualAgentId': virtual_agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_agentic_virtualagent_jobs(
        self,
        *,
        virtual_agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentJob:
        """Start the deletion of a virtualAgent.

        DELETE /api/v2/agentic/virtualagents/{virtualAgentId}/jobs
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-agentic-virtualagents--virtualAgentId--jobs
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/jobs',
            path_params={'virtualAgentId': virtual_agent_id},
            headers=headers,
            timeout=timeout,
        )

    def get_agentic_virtualagent_job(
        self,
        *,
        virtual_agent_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentJob:
        """Get a virtualAgent job.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}/jobs/{jobId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgentJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/jobs/{jobId}',
            path_params={'virtualAgentId': virtual_agent_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_agentic_virtualagent_versions(
        self,
        *,
        virtual_agent_id: str,
        body: _schemas.CreateAgenticVirtualAgentVersion | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersion:
        """Create a virtual agent version.

        POST /api/v2/agentic/virtualagents/{virtualAgentId}/versions
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentVersion:add
        Query params: validateOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents--virtualAgentId--versions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions',
            path_params={'virtualAgentId': virtual_agent_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_agentic_virtualagent_version(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersion:
        """Get a virtual agent version.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgentVersion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_agentic_virtualagent_version(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        body: _schemas.UpdateAgenticVirtualAgentVersion | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersion:
        """Update a virtual agent version.

        PATCH /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentVersion:edit
        Query params: validateOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_agentic_virtualagent_version_jobs(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        body: _schemas.AgenticVirtualAgentVersionPublishJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersionPublishJob:
        """Start the publishing of a virtual agent version.

        POST /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentVersionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId--jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_agentic_virtualagent_version_job(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersionJob:
        """Get the status of the publishing job for this virtual agent version.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs/{jobId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgentVersionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId--jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs/{jobId}',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncVirtualAgentsApi:
    """Asynchronous Virtual Agents API (11 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_agentic_virtualagents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentEntityListing:
        """Get all virtual agents.

        GET /api/v2/agentic/virtualagents
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgent:view
        Query params: name, nameContains, status, sortBy, sortOrder, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_agentic_virtualagents(
        self,
        *,
        body: _schemas.CreateAgenticVirtualAgent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgent:
        """Create a virtual agent.

        POST /api/v2/agentic/virtualagents
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgent:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/agentic/virtualagents',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_agentic_virtualagent(
        self,
        *,
        virtual_agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgent:
        """Get virtual agent.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgent:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}',
            path_params={'virtualAgentId': virtual_agent_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_agentic_virtualagent(
        self,
        *,
        virtual_agent_id: str,
        body: _schemas.UpdateAgenticVirtualAgent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgent:
        """Update a virtual agent.

        PATCH /api/v2/agentic/virtualagents/{virtualAgentId}
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-agentic-virtualagents--virtualAgentId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}',
            path_params={'virtualAgentId': virtual_agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_agentic_virtualagent_jobs(
        self,
        *,
        virtual_agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentJob:
        """Start the deletion of a virtualAgent.

        DELETE /api/v2/agentic/virtualagents/{virtualAgentId}/jobs
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-agentic-virtualagents--virtualAgentId--jobs
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/jobs',
            path_params={'virtualAgentId': virtual_agent_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_agentic_virtualagent_job(
        self,
        *,
        virtual_agent_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentJob:
        """Get a virtualAgent job.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}/jobs/{jobId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgentJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/jobs/{jobId}',
            path_params={'virtualAgentId': virtual_agent_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_agentic_virtualagent_versions(
        self,
        *,
        virtual_agent_id: str,
        body: _schemas.CreateAgenticVirtualAgentVersion | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersion:
        """Create a virtual agent version.

        POST /api/v2/agentic/virtualagents/{virtualAgentId}/versions
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentVersion:add
        Query params: validateOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents--virtualAgentId--versions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions',
            path_params={'virtualAgentId': virtual_agent_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_agentic_virtualagent_version(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersion:
        """Get a virtual agent version.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgentVersion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_agentic_virtualagent_version(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        body: _schemas.UpdateAgenticVirtualAgentVersion | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersion:
        """Update a virtual agent version.

        PATCH /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentVersion:edit
        Query params: validateOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_agentic_virtualagent_version_jobs(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        body: _schemas.AgenticVirtualAgentVersionPublishJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersionPublishJob:
        """Start the publishing of a virtual agent version.

        POST /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentVersionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId--jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_agentic_virtualagent_version_job(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersionJob:
        """Get the status of the publishing job for this virtual agent version.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs/{jobId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgentVersionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId--jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs/{jobId}',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['VirtualAgentsApi', 'AsyncVirtualAgentsApi']
