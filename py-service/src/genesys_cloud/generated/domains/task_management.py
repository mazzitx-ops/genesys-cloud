"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Task Management (task-management) — 76 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class TaskManagementApi:
    """Synchronous Task Management API (76 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_taskmanagement_workbins(
        self,
        *,
        body: _schemas.WorkbinCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workbin:
        """Create a workbin

        POST /api/v2/taskmanagement/workbins
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workbin:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workbins
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workbins',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_workbins_query(
        self,
        *,
        body: _schemas.WorkbinQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkbinQueryEntityListing:
        """Query for workbins

        POST /api/v2/taskmanagement/workbins/query
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ALL): workitems:workbin:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workbins-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workbins/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workbin(
        self,
        *,
        workbin_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workbin:
        """Get a workbin

        GET /api/v2/taskmanagement/workbins/{workbinId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workbin:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workbins--workbinId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workbins/{workbinId}',
            path_params={'workbinId': workbin_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_taskmanagement_workbin(
        self,
        *,
        workbin_id: str,
        body: _schemas.WorkbinUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workbin:
        """Update the attributes of a workbin

        PATCH /api/v2/taskmanagement/workbins/{workbinId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workbin:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workbins--workbinId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workbins/{workbinId}',
            path_params={'workbinId': workbin_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_taskmanagement_workbin(
        self,
        *,
        workbin_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a workbin

        DELETE /api/v2/taskmanagement/workbins/{workbinId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workbin:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workbins--workbinId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/workbins/{workbinId}',
            path_params={'workbinId': workbin_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workbin_history(
        self,
        *,
        workbin_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkbinChangeListing:
        """Get a listing of a workbin's attribute change history

        GET /api/v2/taskmanagement/workbins/{workbinId}/history
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workbin:view
        Query params: after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workbins--workbinId--history
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workbins/{workbinId}/history',
            path_params={'workbinId': workbin_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workbin_versions(
        self,
        *,
        workbin_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkbinVersionListing:
        """Get all versions of a workbin

        GET /api/v2/taskmanagement/workbins/{workbinId}/versions
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workbin:view
        Query params: after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workbins--workbinId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workbins/{workbinId}/versions',
            path_params={'workbinId': workbin_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workbin_version(
        self,
        *,
        workbin_id: str,
        entity_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkbinVersion:
        """Get a version of a workbin

        GET /api/v2/taskmanagement/workbins/{workbinId}/versions/{entityVersion}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workbin:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workbins--workbinId--versions--entityVersion-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workbins/{workbinId}/versions/{entityVersion}',
            path_params={'workbinId': workbin_id, 'entityVersion': entity_version},
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_workitems(
        self,
        *,
        body: _schemas.WorkitemCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workitem:
        """Create a workitem

        POST /api/v2/taskmanagement/workitems
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_workitems_bulk_add_jobs(
        self,
        *,
        body: _schemas.BulkJobAddRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJob:
        """Create a workitem bulk add job.

        POST /api/v2/taskmanagement/workitems/bulk/add/jobs
        OAuth Scopes: workitems
        Permissions (ANY): workitems:bulkAddJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-bulk-add-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/bulk/add/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_bulk_add_job(
        self,
        *,
        bulk_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJob:
        """Get the bulk add job associated with the job id.

        GET /api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:bulkAddJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-add-jobs--bulkJobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}',
            path_params={'bulkJobId': bulk_job_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_taskmanagement_workitems_bulk_add_job(
        self,
        *,
        bulk_job_id: str,
        body: _schemas.BulkJobUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJob:
        """Update workitem bulk add job.

        PATCH /api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:bulkAddJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems-bulk-add-jobs--bulkJobId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}',
            path_params={'bulkJobId': bulk_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_taskmanagement_workitems_bulk_add_job(
        self,
        *,
        bulk_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a bulk add job

        DELETE /api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:bulkAddJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workitems-bulk-add-jobs--bulkJobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}',
            path_params={'bulkJobId': bulk_job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_bulk_add_job_results(
        self,
        *,
        bulk_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJobAddResponse:
        """Get bulk add job results.

        GET /api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}/results
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:bulkAddJobResults:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-add-jobs--bulkJobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}/results',
            path_params={'bulkJobId': bulk_job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_bulk_jobs_users_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJobsListing:
        """Get bulk jobs created by the currently logged in user.

        GET /api/v2/taskmanagement/workitems/bulk/jobs/users/me
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:bulkJob:view
        Query params: after, pageSize, sortOrder, action
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-jobs-users-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/bulk/jobs/users/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_workitems_bulk_terminate_jobs(
        self,
        *,
        body: _schemas.BulkJobTerminateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJob:
        """Create a workitem bulk terminate job.

        POST /api/v2/taskmanagement/workitems/bulk/terminate/jobs
        OAuth Scopes: workitems
        Permissions (ALL): workitems:bulkTerminateJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-bulk-terminate-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/bulk/terminate/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_bulk_terminate_job(
        self,
        *,
        bulk_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJob:
        """Get the bulk job associated with the job id.

        GET /api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ALL): workitems:bulkTerminateJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-terminate-jobs--bulkJobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}',
            path_params={'bulkJobId': bulk_job_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_taskmanagement_workitems_bulk_terminate_job(
        self,
        *,
        bulk_job_id: str,
        body: _schemas.BulkJobUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJob:
        """Update workitem bulk terminate job.

        PATCH /api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}
        OAuth Scopes: workitems
        Permissions (ALL): workitems:bulkTerminateJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems-bulk-terminate-jobs--bulkJobId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}',
            path_params={'bulkJobId': bulk_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_taskmanagement_workitems_bulk_terminate_job(
        self,
        *,
        bulk_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Bulk job

        DELETE /api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}
        OAuth Scopes: workitems
        Permissions (ALL): workitems:bulkTerminateJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workitems-bulk-terminate-jobs--bulkJobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}',
            path_params={'bulkJobId': bulk_job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_bulk_terminate_job_results(
        self,
        *,
        bulk_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJobTerminateResultsResponse:
        """Get bulk terminate job results.

        GET /api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}/results
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ALL): workitems:bulkTerminateJobResults:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-terminate-jobs--bulkJobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}/results',
            path_params={'bulkJobId': bulk_job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_workitems_query(
        self,
        *,
        body: _schemas.WorkitemQueryPostRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemPostQueryEntityListing:
        """Query for workitems

        POST /api/v2/taskmanagement/workitems/query
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitem:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_workitems_query_jobs(
        self,
        *,
        body: _schemas.WorkitemQueryJobCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemQueryJobResponse:
        """Create a workitem query job

        POST /api/v2/taskmanagement/workitems/query/jobs
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:queryJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-query-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/query/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_query_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemQueryJobResponse:
        """Get the workitem query job associated with the job id.

        GET /api/v2/taskmanagement/workitems/query/jobs/{jobId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ALL): workitems:queryJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-query-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/query/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_query_job_results(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemPagedEntityListing:
        """Get results from for workitem query job

        GET /api/v2/taskmanagement/workitems/query/jobs/{jobId}/results
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ALL): workitems:queryJobResults:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-query-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/query/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get a list of schemas.

        GET /api/v2/taskmanagement/workitems/schemas
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas',
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_workitems_schemas(
        self,
        *,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Create a schema

        POST /api/v2/taskmanagement/workitems/schemas
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitemSchema:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-schemas
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the core types from which all schemas are built.

        GET /api/v2/taskmanagement/workitems/schemas/coretypes
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas-coretypes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get a specific named core type.

        GET /api/v2/taskmanagement/workitems/schemas/coretypes/{coreTypeName}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas-coretypes--coreTypeName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_schemas_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/taskmanagement/workitems/schemas/limits
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas-limits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas/limits',
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a schema

        GET /api/v2/taskmanagement/workitems/schemas/{schemaId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas--schemaId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def put_taskmanagement_workitems_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Update a schema

        PUT /api/v2/taskmanagement/workitems/schemas/{schemaId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitemSchema:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-taskmanagement-workitems-schemas--schemaId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/taskmanagement/workitems/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_taskmanagement_workitems_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schema

        DELETE /api/v2/taskmanagement/workitems/schemas/{schemaId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitemSchema:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workitems-schemas--schemaId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/workitems/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_schema_versions(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get all versions of a schema

        GET /api/v2/taskmanagement/workitems/schemas/{schemaId}/versions
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas--schemaId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitems_schema_version(
        self,
        *,
        schema_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a specific version of a schema

        GET /api/v2/taskmanagement/workitems/schemas/{schemaId}/versions/{versionId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas--schemaId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas/{schemaId}/versions/{versionId}',
            path_params={'schemaId': schema_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitem(
        self,
        *,
        workitem_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workitem:
        """Get a workitem

        GET /api/v2/taskmanagement/workitems/{workitemId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitem:view
        Query params: expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/{workitemId}',
            path_params={'workitemId': workitem_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_taskmanagement_workitem(
        self,
        *,
        workitem_id: str,
        body: _schemas.WorkitemUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workitem:
        """Update the attributes of a workitem

        PATCH /api/v2/taskmanagement/workitems/{workitemId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:accept, workitems:workitem:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems--workitemId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workitems/{workitemId}',
            path_params={'workitemId': workitem_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_taskmanagement_workitem(
        self,
        *,
        workitem_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a workitem

        DELETE /api/v2/taskmanagement/workitems/{workitemId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workitems--workitemId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/workitems/{workitemId}',
            path_params={'workitemId': workitem_id},
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_workitem_acd_cancel(
        self,
        *,
        workitem_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workitem:
        """Cancel the assignment process for a workitem that is currently queued for assignment through ACD.

        POST /api/v2/taskmanagement/workitems/{workitemId}/acd/cancel
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:cancelRouting
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems--workitemId--acd-cancel
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/{workitemId}/acd/cancel',
            path_params={'workitemId': workitem_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_taskmanagement_workitem_assignment(
        self,
        *,
        workitem_id: str,
        body: _schemas.WorkitemManualAssign | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Attempts to manually assign a specified workitem to a specified user.  Ignores bullseye ring, PAR score, skills, and languages.

        PATCH /api/v2/taskmanagement/workitems/{workitemId}/assignment
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:assign, workitems:workitem:pull
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems--workitemId--assignment
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workitems/{workitemId}/assignment',
            path_params={'workitemId': workitem_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_workitem_disconnect(
        self,
        *,
        workitem_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workitem:
        """Disconnect the assignee of the workitem

        POST /api/v2/taskmanagement/workitems/{workitemId}/disconnect
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems--workitemId--disconnect
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/{workitemId}/disconnect',
            path_params={'workitemId': workitem_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitem_history(
        self,
        *,
        workitem_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemChangeListing:
        """Get a listing of a workitem's attribute change history

        GET /api/v2/taskmanagement/workitems/{workitemId}/history
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitem:view
        Query params: after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--history
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/{workitemId}/history',
            path_params={'workitemId': workitem_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_workitem_terminate(
        self,
        *,
        workitem_id: str,
        body: _schemas.WorkitemTerminate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workitem:
        """Terminate a workitem

        POST /api/v2/taskmanagement/workitems/{workitemId}/terminate
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:terminate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems--workitemId--terminate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/{workitemId}/terminate',
            path_params={'workitemId': workitem_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_taskmanagement_workitem_users_me_wrapups(
        self,
        *,
        workitem_id: str,
        body: _schemas.WorkitemWrapupUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add/Remove a wrapup code for the current user in a workitem.

        PATCH /api/v2/taskmanagement/workitems/{workitemId}/users/me/wrapups
        OAuth Scopes: workitems
        Permissions (ANY): workitems:wrapupSelf:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems--workitemId--users-me-wrapups
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workitems/{workitemId}/users/me/wrapups',
            path_params={'workitemId': workitem_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitem_user_wrapups(
        self,
        *,
        workitem_id: str,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemWrapupEntityListing:
        """Get all wrapup codes added for the given user for a workitem.

        GET /api/v2/taskmanagement/workitems/{workitemId}/users/{userId}/wrapups
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:wrapup:view
        Query params: expands, after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--users--userId--wrapups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/{workitemId}/users/{userId}/wrapups',
            path_params={'workitemId': workitem_id, 'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_taskmanagement_workitem_user_wrapups(
        self,
        *,
        workitem_id: str,
        user_id: str,
        body: _schemas.WorkitemWrapupUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add/Remove a wrapup code for a given user in a workitem.

        PATCH /api/v2/taskmanagement/workitems/{workitemId}/users/{userId}/wrapups
        OAuth Scopes: workitems
        Permissions (ANY): workitems:wrapup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems--workitemId--users--userId--wrapups
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workitems/{workitemId}/users/{userId}/wrapups',
            path_params={'workitemId': workitem_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitem_versions(
        self,
        *,
        workitem_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemVersionListing:
        """Get all versions of a workitem

        GET /api/v2/taskmanagement/workitems/{workitemId}/versions
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitem:view
        Query params: after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/{workitemId}/versions',
            path_params={'workitemId': workitem_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitem_version(
        self,
        *,
        workitem_id: str,
        entity_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemVersion:
        """Get a version of a workitem

        GET /api/v2/taskmanagement/workitems/{workitemId}/versions/{entityVersion}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitem:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--versions--entityVersion-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/{workitemId}/versions/{entityVersion}',
            path_params={'workitemId': workitem_id, 'entityVersion': entity_version},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_workitem_wrapups(
        self,
        *,
        workitem_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemWrapupEntityListing:
        """Get all wrapup codes added for all users for a workitem.

        GET /api/v2/taskmanagement/workitems/{workitemId}/wrapups
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:wrapup:view
        Query params: expands, after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--wrapups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/{workitemId}/wrapups',
            path_params={'workitemId': workitem_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_worktypes(
        self,
        *,
        body: _schemas.WorktypeCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Worktype:
        """Create a worktype

        POST /api/v2/taskmanagement/worktypes
        OAuth Scopes: workitems
        Permissions (ANY): workitems:worktype:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/worktypes',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_worktypes_query(
        self,
        *,
        body: _schemas.WorktypeQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorktypeQueryEntityListing:
        """Query for worktypes

        POST /api/v2/taskmanagement/worktypes/query
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ALL): workitems:worktype:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/worktypes/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_worktype(
        self,
        *,
        worktype_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Worktype:
        """Get a worktype

        GET /api/v2/taskmanagement/worktypes/{worktypeId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:worktype:view
        Query params: expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}',
            path_params={'worktypeId': worktype_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_taskmanagement_worktype(
        self,
        *,
        worktype_id: str,
        body: _schemas.WorktypeUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Worktype:
        """Update the attributes of a worktype

        PATCH /api/v2/taskmanagement/worktypes/{worktypeId}
        OAuth Scopes: workitems
        Permissions (ALL): workitems:worktype:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}',
            path_params={'worktypeId': worktype_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_taskmanagement_worktype(
        self,
        *,
        worktype_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a worktype

        DELETE /api/v2/taskmanagement/worktypes/{worktypeId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:worktype:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}',
            path_params={'worktypeId': worktype_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_worktype_flows_datebased_rules(
        self,
        *,
        worktype_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemDateBasedRuleListing:
        """Get all date based rules for a worktype

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:flowRuleDateBased:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules',
            path_params={'worktypeId': worktype_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_worktype_flows_datebased_rules(
        self,
        *,
        worktype_id: str,
        body: _schemas.WorkitemDateBasedRuleCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemDateBasedRule:
        """Add a date based rule to a worktype

        POST /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleDateBased:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules',
            path_params={'worktypeId': worktype_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_worktype_flows_datebased_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemDateBasedRule:
        """Get a date based rule

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:flowRuleDateBased:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules--ruleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_taskmanagement_worktype_flows_datebased_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        body: _schemas.WorkitemDateBasedRuleUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemDateBasedRule:
        """Update the attributes of a date based rule

        PATCH /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleDateBased:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules--ruleId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_taskmanagement_worktype_flows_datebased_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a date based rule

        DELETE /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleDateBased:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules--ruleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_worktype_flows_onattributechange_rules(
        self,
        *,
        worktype_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnAttributeChangeRuleListing:
        """Get all attribute-change rules for a worktype

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:flowRuleOnAttributeChange:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules',
            path_params={'worktypeId': worktype_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_worktype_flows_onattributechange_rules(
        self,
        *,
        worktype_id: str,
        body: _schemas.WorkitemOnAttributeChangeRuleCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnAttributeChangeRule:
        """Add an attribute-change rule to a worktype

        POST /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleOnAttributeChange:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules',
            path_params={'worktypeId': worktype_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_worktype_flows_onattributechange_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnAttributeChangeRule:
        """Get an attribute change rule

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:flowRuleOnAttributeChange:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules--ruleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_taskmanagement_worktype_flows_onattributechange_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        body: _schemas.WorkitemOnAttributeChangeRuleUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnAttributeChangeRule:
        """Update the attributes of a rule

        PATCH /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleOnAttributeChange:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules--ruleId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_taskmanagement_worktype_flows_onattributechange_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a rule

        DELETE /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleOnAttributeChange:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules--ruleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_worktype_flows_oncreate_rules(
        self,
        *,
        worktype_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnCreateRuleListing:
        """Get all on-create rules for a worktype

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:flowRuleOnCreate:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules',
            path_params={'worktypeId': worktype_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_worktype_flows_oncreate_rules(
        self,
        *,
        worktype_id: str,
        body: _schemas.WorkitemOnCreateRuleCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnCreateRule:
        """Add an on-create rule to a worktype

        POST /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleOnCreate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules',
            path_params={'worktypeId': worktype_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_worktype_flows_oncreate_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnCreateRule:
        """Get an on-create rule

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:flowRuleOnCreate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules--ruleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_taskmanagement_worktype_flows_oncreate_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        body: _schemas.WorkitemOnCreateRuleUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnCreateRule:
        """Update the attributes of a rule

        PATCH /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleOnCreate:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules--ruleId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_taskmanagement_worktype_flows_oncreate_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a rule

        DELETE /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleOnCreate:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules--ruleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_worktype_history(
        self,
        *,
        worktype_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorktypeChangeListing:
        """Get a listing of a worktype's attribute change history

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/history
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:worktype:view
        Query params: after, pageSize, sortOrder, fields
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--history
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/history',
            path_params={'worktypeId': worktype_id},
            query=query,
            query_collection_formats={'fields': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_worktype_statuses(
        self,
        *,
        worktype_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemStatusListing:
        """Get list of statuses for this worktype.

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/statuses
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:status:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--statuses
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/statuses',
            path_params={'worktypeId': worktype_id},
            headers=headers,
            timeout=timeout,
        )

    def post_taskmanagement_worktype_statuses(
        self,
        *,
        worktype_id: str,
        body: _schemas.WorkitemStatusCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemStatus | _schemas.Worktype:
        """Add a status to a worktype

        POST /api/v2/taskmanagement/worktypes/{worktypeId}/statuses
        OAuth Scopes: workitems
        Permissions (ANY): workitems:status:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes--worktypeId--statuses
        """
        return self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/statuses',
            path_params={'worktypeId': worktype_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_worktype_status(
        self,
        *,
        worktype_id: str,
        status_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemStatus:
        """Get a status

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:status:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--statuses--statusId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}',
            path_params={'worktypeId': worktype_id, 'statusId': status_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_taskmanagement_worktype_status(
        self,
        *,
        worktype_id: str,
        status_id: str,
        body: _schemas.WorkitemStatusUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemStatus:
        """Update the attributes of a status

        PATCH /api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:status:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId--statuses--statusId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}',
            path_params={'worktypeId': worktype_id, 'statusId': status_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_taskmanagement_worktype_status(
        self,
        *,
        worktype_id: str,
        status_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a status

        DELETE /api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:status:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId--statuses--statusId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}',
            path_params={'worktypeId': worktype_id, 'statusId': status_id},
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_worktype_versions(
        self,
        *,
        worktype_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorktypeVersionListing:
        """Get all versions of a worktype

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/versions
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:worktype:view
        Query params: after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/versions',
            path_params={'worktypeId': worktype_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_taskmanagement_worktype_version(
        self,
        *,
        worktype_id: str,
        entity_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorktypeVersion:
        """Get a version of a worktype

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/versions/{entityVersion}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:worktype:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--versions--entityVersion-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/versions/{entityVersion}',
            path_params={'worktypeId': worktype_id, 'entityVersion': entity_version},
            headers=headers,
            timeout=timeout,
        )

class AsyncTaskManagementApi:
    """Asynchronous Task Management API (76 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_taskmanagement_workbins(
        self,
        *,
        body: _schemas.WorkbinCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workbin:
        """Create a workbin

        POST /api/v2/taskmanagement/workbins
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workbin:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workbins
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workbins',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_workbins_query(
        self,
        *,
        body: _schemas.WorkbinQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkbinQueryEntityListing:
        """Query for workbins

        POST /api/v2/taskmanagement/workbins/query
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ALL): workitems:workbin:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workbins-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workbins/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workbin(
        self,
        *,
        workbin_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workbin:
        """Get a workbin

        GET /api/v2/taskmanagement/workbins/{workbinId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workbin:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workbins--workbinId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workbins/{workbinId}',
            path_params={'workbinId': workbin_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_taskmanagement_workbin(
        self,
        *,
        workbin_id: str,
        body: _schemas.WorkbinUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workbin:
        """Update the attributes of a workbin

        PATCH /api/v2/taskmanagement/workbins/{workbinId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workbin:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workbins--workbinId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workbins/{workbinId}',
            path_params={'workbinId': workbin_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_taskmanagement_workbin(
        self,
        *,
        workbin_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a workbin

        DELETE /api/v2/taskmanagement/workbins/{workbinId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workbin:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workbins--workbinId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/workbins/{workbinId}',
            path_params={'workbinId': workbin_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workbin_history(
        self,
        *,
        workbin_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkbinChangeListing:
        """Get a listing of a workbin's attribute change history

        GET /api/v2/taskmanagement/workbins/{workbinId}/history
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workbin:view
        Query params: after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workbins--workbinId--history
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workbins/{workbinId}/history',
            path_params={'workbinId': workbin_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workbin_versions(
        self,
        *,
        workbin_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkbinVersionListing:
        """Get all versions of a workbin

        GET /api/v2/taskmanagement/workbins/{workbinId}/versions
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workbin:view
        Query params: after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workbins--workbinId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workbins/{workbinId}/versions',
            path_params={'workbinId': workbin_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workbin_version(
        self,
        *,
        workbin_id: str,
        entity_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkbinVersion:
        """Get a version of a workbin

        GET /api/v2/taskmanagement/workbins/{workbinId}/versions/{entityVersion}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workbin:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workbins--workbinId--versions--entityVersion-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workbins/{workbinId}/versions/{entityVersion}',
            path_params={'workbinId': workbin_id, 'entityVersion': entity_version},
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_workitems(
        self,
        *,
        body: _schemas.WorkitemCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workitem:
        """Create a workitem

        POST /api/v2/taskmanagement/workitems
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_workitems_bulk_add_jobs(
        self,
        *,
        body: _schemas.BulkJobAddRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJob:
        """Create a workitem bulk add job.

        POST /api/v2/taskmanagement/workitems/bulk/add/jobs
        OAuth Scopes: workitems
        Permissions (ANY): workitems:bulkAddJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-bulk-add-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/bulk/add/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_bulk_add_job(
        self,
        *,
        bulk_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJob:
        """Get the bulk add job associated with the job id.

        GET /api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:bulkAddJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-add-jobs--bulkJobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}',
            path_params={'bulkJobId': bulk_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_taskmanagement_workitems_bulk_add_job(
        self,
        *,
        bulk_job_id: str,
        body: _schemas.BulkJobUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJob:
        """Update workitem bulk add job.

        PATCH /api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:bulkAddJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems-bulk-add-jobs--bulkJobId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}',
            path_params={'bulkJobId': bulk_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_taskmanagement_workitems_bulk_add_job(
        self,
        *,
        bulk_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a bulk add job

        DELETE /api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:bulkAddJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workitems-bulk-add-jobs--bulkJobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}',
            path_params={'bulkJobId': bulk_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_bulk_add_job_results(
        self,
        *,
        bulk_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJobAddResponse:
        """Get bulk add job results.

        GET /api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}/results
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:bulkAddJobResults:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-add-jobs--bulkJobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/bulk/add/jobs/{bulkJobId}/results',
            path_params={'bulkJobId': bulk_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_bulk_jobs_users_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJobsListing:
        """Get bulk jobs created by the currently logged in user.

        GET /api/v2/taskmanagement/workitems/bulk/jobs/users/me
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:bulkJob:view
        Query params: after, pageSize, sortOrder, action
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-jobs-users-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/bulk/jobs/users/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_workitems_bulk_terminate_jobs(
        self,
        *,
        body: _schemas.BulkJobTerminateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJob:
        """Create a workitem bulk terminate job.

        POST /api/v2/taskmanagement/workitems/bulk/terminate/jobs
        OAuth Scopes: workitems
        Permissions (ALL): workitems:bulkTerminateJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-bulk-terminate-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/bulk/terminate/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_bulk_terminate_job(
        self,
        *,
        bulk_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJob:
        """Get the bulk job associated with the job id.

        GET /api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ALL): workitems:bulkTerminateJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-terminate-jobs--bulkJobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}',
            path_params={'bulkJobId': bulk_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_taskmanagement_workitems_bulk_terminate_job(
        self,
        *,
        bulk_job_id: str,
        body: _schemas.BulkJobUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJob:
        """Update workitem bulk terminate job.

        PATCH /api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}
        OAuth Scopes: workitems
        Permissions (ALL): workitems:bulkTerminateJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems-bulk-terminate-jobs--bulkJobId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}',
            path_params={'bulkJobId': bulk_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_taskmanagement_workitems_bulk_terminate_job(
        self,
        *,
        bulk_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Bulk job

        DELETE /api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}
        OAuth Scopes: workitems
        Permissions (ALL): workitems:bulkTerminateJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workitems-bulk-terminate-jobs--bulkJobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}',
            path_params={'bulkJobId': bulk_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_bulk_terminate_job_results(
        self,
        *,
        bulk_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkJobTerminateResultsResponse:
        """Get bulk terminate job results.

        GET /api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}/results
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ALL): workitems:bulkTerminateJobResults:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-bulk-terminate-jobs--bulkJobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/bulk/terminate/jobs/{bulkJobId}/results',
            path_params={'bulkJobId': bulk_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_workitems_query(
        self,
        *,
        body: _schemas.WorkitemQueryPostRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemPostQueryEntityListing:
        """Query for workitems

        POST /api/v2/taskmanagement/workitems/query
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitem:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_workitems_query_jobs(
        self,
        *,
        body: _schemas.WorkitemQueryJobCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemQueryJobResponse:
        """Create a workitem query job

        POST /api/v2/taskmanagement/workitems/query/jobs
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:queryJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-query-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/query/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_query_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemQueryJobResponse:
        """Get the workitem query job associated with the job id.

        GET /api/v2/taskmanagement/workitems/query/jobs/{jobId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ALL): workitems:queryJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-query-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/query/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_query_job_results(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemPagedEntityListing:
        """Get results from for workitem query job

        GET /api/v2/taskmanagement/workitems/query/jobs/{jobId}/results
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ALL): workitems:queryJobResults:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-query-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/query/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get a list of schemas.

        GET /api/v2/taskmanagement/workitems/schemas
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas',
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_workitems_schemas(
        self,
        *,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Create a schema

        POST /api/v2/taskmanagement/workitems/schemas
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitemSchema:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems-schemas
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the core types from which all schemas are built.

        GET /api/v2/taskmanagement/workitems/schemas/coretypes
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas-coretypes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get a specific named core type.

        GET /api/v2/taskmanagement/workitems/schemas/coretypes/{coreTypeName}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas-coretypes--coreTypeName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_schemas_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/taskmanagement/workitems/schemas/limits
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas-limits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas/limits',
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a schema

        GET /api/v2/taskmanagement/workitems/schemas/{schemaId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas--schemaId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_taskmanagement_workitems_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Update a schema

        PUT /api/v2/taskmanagement/workitems/schemas/{schemaId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitemSchema:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-taskmanagement-workitems-schemas--schemaId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/taskmanagement/workitems/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_taskmanagement_workitems_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schema

        DELETE /api/v2/taskmanagement/workitems/schemas/{schemaId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitemSchema:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workitems-schemas--schemaId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/workitems/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_schema_versions(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get all versions of a schema

        GET /api/v2/taskmanagement/workitems/schemas/{schemaId}/versions
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas--schemaId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitems_schema_version(
        self,
        *,
        schema_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a specific version of a schema

        GET /api/v2/taskmanagement/workitems/schemas/{schemaId}/versions/{versionId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitemSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems-schemas--schemaId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/schemas/{schemaId}/versions/{versionId}',
            path_params={'schemaId': schema_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitem(
        self,
        *,
        workitem_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workitem:
        """Get a workitem

        GET /api/v2/taskmanagement/workitems/{workitemId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitem:view
        Query params: expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/{workitemId}',
            path_params={'workitemId': workitem_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_taskmanagement_workitem(
        self,
        *,
        workitem_id: str,
        body: _schemas.WorkitemUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workitem:
        """Update the attributes of a workitem

        PATCH /api/v2/taskmanagement/workitems/{workitemId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:accept, workitems:workitem:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems--workitemId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workitems/{workitemId}',
            path_params={'workitemId': workitem_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_taskmanagement_workitem(
        self,
        *,
        workitem_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a workitem

        DELETE /api/v2/taskmanagement/workitems/{workitemId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-workitems--workitemId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/workitems/{workitemId}',
            path_params={'workitemId': workitem_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_workitem_acd_cancel(
        self,
        *,
        workitem_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workitem:
        """Cancel the assignment process for a workitem that is currently queued for assignment through ACD.

        POST /api/v2/taskmanagement/workitems/{workitemId}/acd/cancel
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:cancelRouting
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems--workitemId--acd-cancel
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/{workitemId}/acd/cancel',
            path_params={'workitemId': workitem_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_taskmanagement_workitem_assignment(
        self,
        *,
        workitem_id: str,
        body: _schemas.WorkitemManualAssign | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Attempts to manually assign a specified workitem to a specified user.  Ignores bullseye ring, PAR score, skills, and languages.

        PATCH /api/v2/taskmanagement/workitems/{workitemId}/assignment
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:assign, workitems:workitem:pull
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems--workitemId--assignment
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workitems/{workitemId}/assignment',
            path_params={'workitemId': workitem_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_workitem_disconnect(
        self,
        *,
        workitem_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workitem:
        """Disconnect the assignee of the workitem

        POST /api/v2/taskmanagement/workitems/{workitemId}/disconnect
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems--workitemId--disconnect
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/{workitemId}/disconnect',
            path_params={'workitemId': workitem_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitem_history(
        self,
        *,
        workitem_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemChangeListing:
        """Get a listing of a workitem's attribute change history

        GET /api/v2/taskmanagement/workitems/{workitemId}/history
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitem:view
        Query params: after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--history
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/{workitemId}/history',
            path_params={'workitemId': workitem_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_workitem_terminate(
        self,
        *,
        workitem_id: str,
        body: _schemas.WorkitemTerminate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workitem:
        """Terminate a workitem

        POST /api/v2/taskmanagement/workitems/{workitemId}/terminate
        OAuth Scopes: workitems
        Permissions (ANY): workitems:workitem:terminate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-workitems--workitemId--terminate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/workitems/{workitemId}/terminate',
            path_params={'workitemId': workitem_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_taskmanagement_workitem_users_me_wrapups(
        self,
        *,
        workitem_id: str,
        body: _schemas.WorkitemWrapupUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add/Remove a wrapup code for the current user in a workitem.

        PATCH /api/v2/taskmanagement/workitems/{workitemId}/users/me/wrapups
        OAuth Scopes: workitems
        Permissions (ANY): workitems:wrapupSelf:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems--workitemId--users-me-wrapups
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workitems/{workitemId}/users/me/wrapups',
            path_params={'workitemId': workitem_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitem_user_wrapups(
        self,
        *,
        workitem_id: str,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemWrapupEntityListing:
        """Get all wrapup codes added for the given user for a workitem.

        GET /api/v2/taskmanagement/workitems/{workitemId}/users/{userId}/wrapups
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:wrapup:view
        Query params: expands, after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--users--userId--wrapups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/{workitemId}/users/{userId}/wrapups',
            path_params={'workitemId': workitem_id, 'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_taskmanagement_workitem_user_wrapups(
        self,
        *,
        workitem_id: str,
        user_id: str,
        body: _schemas.WorkitemWrapupUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add/Remove a wrapup code for a given user in a workitem.

        PATCH /api/v2/taskmanagement/workitems/{workitemId}/users/{userId}/wrapups
        OAuth Scopes: workitems
        Permissions (ANY): workitems:wrapup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-workitems--workitemId--users--userId--wrapups
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/workitems/{workitemId}/users/{userId}/wrapups',
            path_params={'workitemId': workitem_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitem_versions(
        self,
        *,
        workitem_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemVersionListing:
        """Get all versions of a workitem

        GET /api/v2/taskmanagement/workitems/{workitemId}/versions
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitem:view
        Query params: after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/{workitemId}/versions',
            path_params={'workitemId': workitem_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitem_version(
        self,
        *,
        workitem_id: str,
        entity_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemVersion:
        """Get a version of a workitem

        GET /api/v2/taskmanagement/workitems/{workitemId}/versions/{entityVersion}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:workitem:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--versions--entityVersion-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/{workitemId}/versions/{entityVersion}',
            path_params={'workitemId': workitem_id, 'entityVersion': entity_version},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_workitem_wrapups(
        self,
        *,
        workitem_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemWrapupEntityListing:
        """Get all wrapup codes added for all users for a workitem.

        GET /api/v2/taskmanagement/workitems/{workitemId}/wrapups
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:wrapup:view
        Query params: expands, after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-workitems--workitemId--wrapups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/workitems/{workitemId}/wrapups',
            path_params={'workitemId': workitem_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_worktypes(
        self,
        *,
        body: _schemas.WorktypeCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Worktype:
        """Create a worktype

        POST /api/v2/taskmanagement/worktypes
        OAuth Scopes: workitems
        Permissions (ANY): workitems:worktype:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/worktypes',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_worktypes_query(
        self,
        *,
        body: _schemas.WorktypeQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorktypeQueryEntityListing:
        """Query for worktypes

        POST /api/v2/taskmanagement/worktypes/query
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ALL): workitems:worktype:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/worktypes/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_worktype(
        self,
        *,
        worktype_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Worktype:
        """Get a worktype

        GET /api/v2/taskmanagement/worktypes/{worktypeId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:worktype:view
        Query params: expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}',
            path_params={'worktypeId': worktype_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_taskmanagement_worktype(
        self,
        *,
        worktype_id: str,
        body: _schemas.WorktypeUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Worktype:
        """Update the attributes of a worktype

        PATCH /api/v2/taskmanagement/worktypes/{worktypeId}
        OAuth Scopes: workitems
        Permissions (ALL): workitems:worktype:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}',
            path_params={'worktypeId': worktype_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_taskmanagement_worktype(
        self,
        *,
        worktype_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a worktype

        DELETE /api/v2/taskmanagement/worktypes/{worktypeId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:worktype:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}',
            path_params={'worktypeId': worktype_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_worktype_flows_datebased_rules(
        self,
        *,
        worktype_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemDateBasedRuleListing:
        """Get all date based rules for a worktype

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:flowRuleDateBased:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules',
            path_params={'worktypeId': worktype_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_worktype_flows_datebased_rules(
        self,
        *,
        worktype_id: str,
        body: _schemas.WorkitemDateBasedRuleCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemDateBasedRule:
        """Add a date based rule to a worktype

        POST /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleDateBased:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules',
            path_params={'worktypeId': worktype_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_worktype_flows_datebased_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemDateBasedRule:
        """Get a date based rule

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:flowRuleDateBased:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules--ruleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_taskmanagement_worktype_flows_datebased_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        body: _schemas.WorkitemDateBasedRuleUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemDateBasedRule:
        """Update the attributes of a date based rule

        PATCH /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleDateBased:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules--ruleId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_taskmanagement_worktype_flows_datebased_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a date based rule

        DELETE /api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleDateBased:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId--flows-datebased-rules--ruleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/datebased/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_worktype_flows_onattributechange_rules(
        self,
        *,
        worktype_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnAttributeChangeRuleListing:
        """Get all attribute-change rules for a worktype

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:flowRuleOnAttributeChange:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules',
            path_params={'worktypeId': worktype_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_worktype_flows_onattributechange_rules(
        self,
        *,
        worktype_id: str,
        body: _schemas.WorkitemOnAttributeChangeRuleCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnAttributeChangeRule:
        """Add an attribute-change rule to a worktype

        POST /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleOnAttributeChange:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules',
            path_params={'worktypeId': worktype_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_worktype_flows_onattributechange_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnAttributeChangeRule:
        """Get an attribute change rule

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:flowRuleOnAttributeChange:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules--ruleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_taskmanagement_worktype_flows_onattributechange_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        body: _schemas.WorkitemOnAttributeChangeRuleUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnAttributeChangeRule:
        """Update the attributes of a rule

        PATCH /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleOnAttributeChange:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules--ruleId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_taskmanagement_worktype_flows_onattributechange_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a rule

        DELETE /api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleOnAttributeChange:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId--flows-onattributechange-rules--ruleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/onattributechange/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_worktype_flows_oncreate_rules(
        self,
        *,
        worktype_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnCreateRuleListing:
        """Get all on-create rules for a worktype

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:flowRuleOnCreate:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules',
            path_params={'worktypeId': worktype_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_worktype_flows_oncreate_rules(
        self,
        *,
        worktype_id: str,
        body: _schemas.WorkitemOnCreateRuleCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnCreateRule:
        """Add an on-create rule to a worktype

        POST /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleOnCreate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules',
            path_params={'worktypeId': worktype_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_worktype_flows_oncreate_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnCreateRule:
        """Get an on-create rule

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:flowRuleOnCreate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules--ruleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_taskmanagement_worktype_flows_oncreate_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        body: _schemas.WorkitemOnCreateRuleUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemOnCreateRule:
        """Update the attributes of a rule

        PATCH /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleOnCreate:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules--ruleId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_taskmanagement_worktype_flows_oncreate_rule(
        self,
        *,
        worktype_id: str,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a rule

        DELETE /api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:flowRuleOnCreate:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId--flows-oncreate-rules--ruleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/flows/oncreate/rules/{ruleId}',
            path_params={'worktypeId': worktype_id, 'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_worktype_history(
        self,
        *,
        worktype_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorktypeChangeListing:
        """Get a listing of a worktype's attribute change history

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/history
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:worktype:view
        Query params: after, pageSize, sortOrder, fields
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--history
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/history',
            path_params={'worktypeId': worktype_id},
            query=query,
            query_collection_formats={'fields': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_worktype_statuses(
        self,
        *,
        worktype_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemStatusListing:
        """Get list of statuses for this worktype.

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/statuses
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:status:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--statuses
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/statuses',
            path_params={'worktypeId': worktype_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_taskmanagement_worktype_statuses(
        self,
        *,
        worktype_id: str,
        body: _schemas.WorkitemStatusCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemStatus | _schemas.Worktype:
        """Add a status to a worktype

        POST /api/v2/taskmanagement/worktypes/{worktypeId}/statuses
        OAuth Scopes: workitems
        Permissions (ANY): workitems:status:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-taskmanagement-worktypes--worktypeId--statuses
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/statuses',
            path_params={'worktypeId': worktype_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_worktype_status(
        self,
        *,
        worktype_id: str,
        status_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemStatus:
        """Get a status

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:status:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--statuses--statusId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}',
            path_params={'worktypeId': worktype_id, 'statusId': status_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_taskmanagement_worktype_status(
        self,
        *,
        worktype_id: str,
        status_id: str,
        body: _schemas.WorkitemStatusUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkitemStatus:
        """Update the attributes of a status

        PATCH /api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:status:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-taskmanagement-worktypes--worktypeId--statuses--statusId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}',
            path_params={'worktypeId': worktype_id, 'statusId': status_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_taskmanagement_worktype_status(
        self,
        *,
        worktype_id: str,
        status_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a status

        DELETE /api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}
        OAuth Scopes: workitems
        Permissions (ANY): workitems:status:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-taskmanagement-worktypes--worktypeId--statuses--statusId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/statuses/{statusId}',
            path_params={'worktypeId': worktype_id, 'statusId': status_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_worktype_versions(
        self,
        *,
        worktype_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorktypeVersionListing:
        """Get all versions of a worktype

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/versions
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:worktype:view
        Query params: after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/versions',
            path_params={'worktypeId': worktype_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_taskmanagement_worktype_version(
        self,
        *,
        worktype_id: str,
        entity_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorktypeVersion:
        """Get a version of a worktype

        GET /api/v2/taskmanagement/worktypes/{worktypeId}/versions/{entityVersion}
        OAuth Scopes: workitems, workitems:readonly
        Permissions (ANY): workitems:worktype:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-taskmanagement-worktypes--worktypeId--versions--entityVersion-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/taskmanagement/worktypes/{worktypeId}/versions/{entityVersion}',
            path_params={'worktypeId': worktype_id, 'entityVersion': entity_version},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['TaskManagementApi', 'AsyncTaskManagementApi']
