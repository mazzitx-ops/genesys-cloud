"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Infrastructure as Code (infrastructure-as-code) — 5 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class InfrastructureAsCodeApi:
    """Synchronous Infrastructure as Code API (5 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_infrastructureascode_accelerators(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AcceleratorList:
        """Get a list of available accelerators

        GET /api/v2/infrastructureascode/accelerators
        OAuth Scopes: infrastructureascode, infrastructureascode:readonly
        Permissions (ANY): infrastructureascode:accelerator:view
        Query params: pageSize, pageNumber, sortBy, sortOrder, name, description, origin, type, classification, tags
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-infrastructureascode-accelerators
        """
        return self._http.request(
            method='GET',
            path='/api/v2/infrastructureascode/accelerators',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_infrastructureascode_accelerator(
        self,
        *,
        accelerator_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AcceleratorSpecification:
        """Get information about an accelerator

        GET /api/v2/infrastructureascode/accelerators/{acceleratorId}
        OAuth Scopes: infrastructureascode, infrastructureascode:readonly
        Permissions (ANY): infrastructureascode:accelerator:view
        Query params: preferredLanguage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-infrastructureascode-accelerators--acceleratorId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/infrastructureascode/accelerators/{acceleratorId}',
            path_params={'acceleratorId': accelerator_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_infrastructureascode_jobs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InfrastructureascodeJob:
        """Get job history

        GET /api/v2/infrastructureascode/jobs
        OAuth Scopes: infrastructureascode, infrastructureascode:readonly
        Permissions (ANY): infrastructureascode:job:view
        Query params: maxResults, includeErrors, sortBy, sortOrder, acceleratorId, submittedBy, status
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-infrastructureascode-jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/infrastructureascode/jobs',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_infrastructureascode_jobs(
        self,
        *,
        body: _schemas.AcceleratorInput | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InfrastructureascodeJob:
        """Create a Job

        POST /api/v2/infrastructureascode/jobs
        OAuth Scopes: infrastructureascode
        Permissions (ANY): infrastructureascode:job:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-infrastructureascode-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/infrastructureascode/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_infrastructureascode_job(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InfrastructureascodeJob:
        """Get job status and results

        GET /api/v2/infrastructureascode/jobs/{jobId}
        OAuth Scopes: infrastructureascode, infrastructureascode:readonly
        Permissions (ALL): infrastructureascode:job:view
        Query params: details
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-infrastructureascode-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/infrastructureascode/jobs/{jobId}',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncInfrastructureAsCodeApi:
    """Asynchronous Infrastructure as Code API (5 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_infrastructureascode_accelerators(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AcceleratorList:
        """Get a list of available accelerators

        GET /api/v2/infrastructureascode/accelerators
        OAuth Scopes: infrastructureascode, infrastructureascode:readonly
        Permissions (ANY): infrastructureascode:accelerator:view
        Query params: pageSize, pageNumber, sortBy, sortOrder, name, description, origin, type, classification, tags
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-infrastructureascode-accelerators
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/infrastructureascode/accelerators',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_infrastructureascode_accelerator(
        self,
        *,
        accelerator_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AcceleratorSpecification:
        """Get information about an accelerator

        GET /api/v2/infrastructureascode/accelerators/{acceleratorId}
        OAuth Scopes: infrastructureascode, infrastructureascode:readonly
        Permissions (ANY): infrastructureascode:accelerator:view
        Query params: preferredLanguage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-infrastructureascode-accelerators--acceleratorId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/infrastructureascode/accelerators/{acceleratorId}',
            path_params={'acceleratorId': accelerator_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_infrastructureascode_jobs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InfrastructureascodeJob:
        """Get job history

        GET /api/v2/infrastructureascode/jobs
        OAuth Scopes: infrastructureascode, infrastructureascode:readonly
        Permissions (ANY): infrastructureascode:job:view
        Query params: maxResults, includeErrors, sortBy, sortOrder, acceleratorId, submittedBy, status
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-infrastructureascode-jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/infrastructureascode/jobs',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_infrastructureascode_jobs(
        self,
        *,
        body: _schemas.AcceleratorInput | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InfrastructureascodeJob:
        """Create a Job

        POST /api/v2/infrastructureascode/jobs
        OAuth Scopes: infrastructureascode
        Permissions (ANY): infrastructureascode:job:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-infrastructureascode-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/infrastructureascode/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_infrastructureascode_job(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InfrastructureascodeJob:
        """Get job status and results

        GET /api/v2/infrastructureascode/jobs/{jobId}
        OAuth Scopes: infrastructureascode, infrastructureascode:readonly
        Permissions (ALL): infrastructureascode:job:view
        Query params: details
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-infrastructureascode-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/infrastructureascode/jobs/{jobId}',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['InfrastructureAsCodeApi', 'AsyncInfrastructureAsCodeApi']
