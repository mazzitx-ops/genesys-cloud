"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Business Rules (business-rules) — 46 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class BusinessRulesApi:
    """Synchronous Business Rules API (46 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_businessrules_decisiontables(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableListing:
        """Get a list of decision tables.

        GET /api/v2/businessrules/decisiontables
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTable:view
        Query params: after, pageSize, divisionIds, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables',
            query=query,
            query_collection_formats={'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontables(
        self,
        *,
        body: _schemas.CreateDecisionTableRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Create a decision table

        POST /api/v2/businessrules/decisiontables
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:businessRulesSchema:view, businessrules:decisionTable:add, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_decisiontables_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableListing:
        """Search for decision tables.

        GET /api/v2/businessrules/decisiontables/search
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTable:search
        Query params: after, pageSize, schemaId, name, withPublishedVersion, expand, ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/search',
            query=query,
            query_collection_formats={'expand': 'multi', 'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_decisiontable(
        self,
        *,
        table_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTable:
        """Get a decision table

        GET /api/v2/businessrules/decisiontables/{tableId}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTable:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}',
            path_params={'tableId': table_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_businessrules_decisiontable(
        self,
        *,
        table_id: str,
        body: _schemas.UpdateDecisionTableRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTable:
        """Update a decision table

        PATCH /api/v2/businessrules/decisiontables/{tableId}
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:businessRulesSchema:view, businessrules:decisionTable:edit, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-businessrules-decisiontables--tableId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/businessrules/decisiontables/{tableId}',
            path_params={'tableId': table_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_businessrules_decisiontable(
        self,
        *,
        table_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a decision table

        DELETE /api/v2/businessrules/decisiontables/{tableId}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:delete
        Query params: forceDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/decisiontables/{tableId}',
            path_params={'tableId': table_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_execute(
        self,
        *,
        table_id: str,
        body: _schemas.DecisionTableExecutionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableExecutionResponse:
        """Execute a published decision table

        POST /api/v2/businessrules/decisiontables/{tableId}/execute
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--execute
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/execute',
            path_params={'tableId': table_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_decisiontable_exports(
        self,
        *,
        table_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableExportJobListing:
        """List export jobs for a decision table

        GET /api/v2/businessrules/decisiontables/{tableId}/exports
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableExportJob:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--exports
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/exports',
            path_params={'tableId': table_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_exports(
        self,
        *,
        table_id: str,
        body: _schemas.DecisionTableExportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableExportJob:
        """Create an export job for a decision table version

        POST /api/v2/businessrules/decisiontables/{tableId}/exports
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableExportJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--exports
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/exports',
            path_params={'tableId': table_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_decisiontable_export(
        self,
        *,
        table_id: str,
        export_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableExportJob:
        """Get an export job for a decision table

        GET /api/v2/businessrules/decisiontables/{tableId}/exports/{exportJobId}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableExportJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--exports--exportJobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/exports/{exportJobId}',
            path_params={'tableId': table_id, 'exportJobId': export_job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_businessrules_decisiontable_export(
        self,
        *,
        table_id: str,
        export_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an export job for a decision table

        DELETE /api/v2/businessrules/decisiontables/{tableId}/exports/{exportJobId}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTableExportJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--exports--exportJobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/decisiontables/{tableId}/exports/{exportJobId}',
            path_params={'tableId': table_id, 'exportJobId': export_job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_decisiontable_imports(
        self,
        *,
        table_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableImportJobListing:
        """List decision table row import jobs

        GET /api/v2/businessrules/decisiontables/{tableId}/imports
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableImportJob:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--imports
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/imports',
            path_params={'tableId': table_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_imports(
        self,
        *,
        table_id: str,
        body: _schemas.CreateDecisionTableImportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableImportJob:
        """Create a decision table row import job

        POST /api/v2/businessrules/decisiontables/{tableId}/imports
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableImportJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--imports
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/imports',
            path_params={'tableId': table_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_decisiontable_import(
        self,
        *,
        table_id: str,
        import_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableImportJob:
        """Get decision table row import job

        GET /api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableImportJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--imports--importJobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}',
            path_params={'tableId': table_id, 'importJobId': import_job_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_businessrules_decisiontable_import(
        self,
        *,
        table_id: str,
        import_job_id: str,
        body: _schemas.UpdateDecisionTableImportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableImportJob:
        """Update decision table row import job

        PATCH /api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTableImportJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-businessrules-decisiontables--tableId--imports--importJobId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}',
            path_params={'tableId': table_id, 'importJobId': import_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_businessrules_decisiontable_import(
        self,
        *,
        table_id: str,
        import_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete decision table row import job

        DELETE /api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTableImportJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--imports--importJobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}',
            path_params={'tableId': table_id, 'importJobId': import_job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_decisiontable_versions(
        self,
        *,
        table_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersionListing:
        """Get a list of decision table versions

        GET /api/v2/businessrules/decisiontables/{tableId}/versions
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTable:view
        Query params: after, pageSize, status, hasSnapshot
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions',
            path_params={'tableId': table_id},
            query=query,
            query_collection_formats={'status': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_versions(
        self,
        *,
        table_id: str,
        body: _schemas.CreateDecisionTableVersionRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Create a new decision table version. When sourceVersion is not provided, the draft is created from the published version.

        POST /api/v2/businessrules/decisiontables/{tableId}/versions
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions',
            path_params={'tableId': table_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_decisiontable_version(
        self,
        *,
        table_id: str,
        table_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Get a decision table version

        GET /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTable:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--versions--tableVersion-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            headers=headers,
            timeout=timeout,
        )

    def patch_businessrules_decisiontable_version(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.UpdateDecisionTableVersionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Update a decision table version

        PATCH /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-businessrules-decisiontables--tableId--versions--tableVersion-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_businessrules_decisiontable_version(
        self,
        *,
        table_id: str,
        table_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a decision table version

        DELETE /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--versions--tableVersion-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_version_copy(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.CopyDecisionTableRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Copy a decision table version

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/copy
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:copy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--copy
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/copy',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_version_execute(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.DecisionTableExecutionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableExecutionResponse:
        """Execute a decision table version

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/execute
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--execute
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/execute',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_businessrules_decisiontable_version_publish(
        self,
        *,
        table_id: str,
        table_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Publish a decision table version

        PUT /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/publish
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--publish
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/publish',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_version_rollback(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.RollbackDecisionTableVersionRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Re-publish a superseded decision table version as the current published version

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rollback
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:rollback
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rollback
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rollback',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_decisiontable_version_rows(
        self,
        *,
        table_id: str,
        table_version: int,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableRowListing:
        """Get a list of decision table rows.

        GET /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableRow:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_version_rows(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.CreateDecisionTableRowRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableRow:
        """Create a decision table row

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:decisionTableRow:add, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_version_rows_bulk_add(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.BulkAddDecisionTableRowsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkAddDecisionTableRowsResponse:
        """Bulk add decision table rows

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/add
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:decisionTableRow:add, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows-bulk-add
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/add',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_version_rows_bulk_remove(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.BulkDeleteDecisionTableRowsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk delete decision table rows

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/remove
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:decisionTableRow:delete, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows-bulk-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/remove',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_version_rows_bulk_update(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.BulkUpdateDecisionTableRowsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkUpdateDecisionTableRowsResponse:
        """Bulk update decision table rows

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/update
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:decisionTableRow:edit, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows-bulk-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/update',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_version_rows_search(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.SearchDecisionTableRowsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableRowListing:
        """Search for decision table rows

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/search
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableRow:search
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/search',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_decisiontable_version_row(
        self,
        *,
        table_id: str,
        table_version: int,
        row_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableRow:
        """Get a decision table row

        GET /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableRow:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows--rowId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}',
            path_params={'tableId': table_id, 'tableVersion': table_version, 'rowId': row_id},
            headers=headers,
            timeout=timeout,
        )

    def put_businessrules_decisiontable_version_row(
        self,
        *,
        table_id: str,
        table_version: int,
        row_id: str,
        body: _schemas.PutDecisionTableRowRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableRow:
        """Full update a decision table row

        PUT /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:decisionTableRow:edit, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows--rowId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}',
            path_params={'tableId': table_id, 'tableVersion': table_version, 'rowId': row_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_businessrules_decisiontable_version_row(
        self,
        *,
        table_id: str,
        table_version: int,
        row_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a decision table row

        DELETE /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:decisionTableRow:delete, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows--rowId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}',
            path_params={'tableId': table_id, 'tableVersion': table_version, 'rowId': row_id},
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_version_snapshot(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.CreateDecisionTableSnapshotRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Creates a decision table version snapshot

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/snapshot
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTableSnapshot:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--snapshot
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/snapshot',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_businessrules_decisiontable_version_snapshot(
        self,
        *,
        table_id: str,
        table_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a decision table version snapshot

        DELETE /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/snapshot
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTableSnapshot:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--snapshot
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/snapshot',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_decisiontable_version_sync(
        self,
        *,
        table_id: str,
        table_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Update the Business Rules Schema to the latest version for a given decision table version

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/sync
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--sync
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/sync',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessRulesDataSchemaListing:
        """Get a list of schemas.

        GET /api/v2/businessrules/schemas
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:businessRulesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/schemas',
            headers=headers,
            timeout=timeout,
        )

    def post_businessrules_schemas(
        self,
        *,
        body: _schemas.BusinessRulesSchemaCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessRulesDataSchema:
        """Create a schema

        POST /api/v2/businessrules/schemas
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:businessRulesSchema:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-schemas
        """
        return self._http.request(
            method='POST',
            path='/api/v2/businessrules/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the core types from which all schemas are built.

        GET /api/v2/businessrules/schemas/coretypes
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:businessRulesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas-coretypes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get a specific named core type.

        GET /api/v2/businessrules/schemas/coretypes/{coreTypeName}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:businessRulesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas-coretypes--coreTypeName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessRulesDataSchema:
        """Get a schema

        GET /api/v2/businessrules/schemas/{schemaId}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:businessRulesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas--schemaId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def put_businessrules_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.BusinessRulesSchemaUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessRulesDataSchema:
        """Update a schema

        PUT /api/v2/businessrules/schemas/{schemaId}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:businessRulesSchema:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-businessrules-schemas--schemaId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/businessrules/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_businessrules_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schema

        DELETE /api/v2/businessrules/schemas/{schemaId}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:businessRulesSchema:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-schemas--schemaId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_schema_versions(
        self,
        *,
        schema_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessRulesDataSchemaListing:
        """List schema versions

        GET /api/v2/businessrules/schemas/{schemaId}/versions
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:businessRulesSchema:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas--schemaId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_businessrules_schema_version(
        self,
        *,
        schema_id: str,
        schema_version: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessRulesDataSchema:
        """Get a schema version

        GET /api/v2/businessrules/schemas/{schemaId}/versions/{schemaVersion}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:businessRulesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas--schemaId--versions--schemaVersion-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/businessrules/schemas/{schemaId}/versions/{schemaVersion}',
            path_params={'schemaId': schema_id, 'schemaVersion': schema_version},
            headers=headers,
            timeout=timeout,
        )

class AsyncBusinessRulesApi:
    """Asynchronous Business Rules API (46 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_businessrules_decisiontables(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableListing:
        """Get a list of decision tables.

        GET /api/v2/businessrules/decisiontables
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTable:view
        Query params: after, pageSize, divisionIds, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables',
            query=query,
            query_collection_formats={'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontables(
        self,
        *,
        body: _schemas.CreateDecisionTableRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Create a decision table

        POST /api/v2/businessrules/decisiontables
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:businessRulesSchema:view, businessrules:decisionTable:add, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_decisiontables_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableListing:
        """Search for decision tables.

        GET /api/v2/businessrules/decisiontables/search
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTable:search
        Query params: after, pageSize, schemaId, name, withPublishedVersion, expand, ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/search',
            query=query,
            query_collection_formats={'expand': 'multi', 'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_decisiontable(
        self,
        *,
        table_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTable:
        """Get a decision table

        GET /api/v2/businessrules/decisiontables/{tableId}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTable:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}',
            path_params={'tableId': table_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_businessrules_decisiontable(
        self,
        *,
        table_id: str,
        body: _schemas.UpdateDecisionTableRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTable:
        """Update a decision table

        PATCH /api/v2/businessrules/decisiontables/{tableId}
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:businessRulesSchema:view, businessrules:decisionTable:edit, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-businessrules-decisiontables--tableId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/businessrules/decisiontables/{tableId}',
            path_params={'tableId': table_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_businessrules_decisiontable(
        self,
        *,
        table_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a decision table

        DELETE /api/v2/businessrules/decisiontables/{tableId}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:delete
        Query params: forceDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/decisiontables/{tableId}',
            path_params={'tableId': table_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_execute(
        self,
        *,
        table_id: str,
        body: _schemas.DecisionTableExecutionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableExecutionResponse:
        """Execute a published decision table

        POST /api/v2/businessrules/decisiontables/{tableId}/execute
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--execute
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/execute',
            path_params={'tableId': table_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_decisiontable_exports(
        self,
        *,
        table_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableExportJobListing:
        """List export jobs for a decision table

        GET /api/v2/businessrules/decisiontables/{tableId}/exports
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableExportJob:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--exports
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/exports',
            path_params={'tableId': table_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_exports(
        self,
        *,
        table_id: str,
        body: _schemas.DecisionTableExportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableExportJob:
        """Create an export job for a decision table version

        POST /api/v2/businessrules/decisiontables/{tableId}/exports
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableExportJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--exports
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/exports',
            path_params={'tableId': table_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_decisiontable_export(
        self,
        *,
        table_id: str,
        export_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableExportJob:
        """Get an export job for a decision table

        GET /api/v2/businessrules/decisiontables/{tableId}/exports/{exportJobId}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableExportJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--exports--exportJobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/exports/{exportJobId}',
            path_params={'tableId': table_id, 'exportJobId': export_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_businessrules_decisiontable_export(
        self,
        *,
        table_id: str,
        export_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an export job for a decision table

        DELETE /api/v2/businessrules/decisiontables/{tableId}/exports/{exportJobId}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTableExportJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--exports--exportJobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/decisiontables/{tableId}/exports/{exportJobId}',
            path_params={'tableId': table_id, 'exportJobId': export_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_decisiontable_imports(
        self,
        *,
        table_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableImportJobListing:
        """List decision table row import jobs

        GET /api/v2/businessrules/decisiontables/{tableId}/imports
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableImportJob:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--imports
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/imports',
            path_params={'tableId': table_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_imports(
        self,
        *,
        table_id: str,
        body: _schemas.CreateDecisionTableImportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableImportJob:
        """Create a decision table row import job

        POST /api/v2/businessrules/decisiontables/{tableId}/imports
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableImportJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--imports
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/imports',
            path_params={'tableId': table_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_decisiontable_import(
        self,
        *,
        table_id: str,
        import_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableImportJob:
        """Get decision table row import job

        GET /api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableImportJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--imports--importJobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}',
            path_params={'tableId': table_id, 'importJobId': import_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_businessrules_decisiontable_import(
        self,
        *,
        table_id: str,
        import_job_id: str,
        body: _schemas.UpdateDecisionTableImportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableImportJob:
        """Update decision table row import job

        PATCH /api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTableImportJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-businessrules-decisiontables--tableId--imports--importJobId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}',
            path_params={'tableId': table_id, 'importJobId': import_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_businessrules_decisiontable_import(
        self,
        *,
        table_id: str,
        import_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete decision table row import job

        DELETE /api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTableImportJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--imports--importJobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/decisiontables/{tableId}/imports/{importJobId}',
            path_params={'tableId': table_id, 'importJobId': import_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_decisiontable_versions(
        self,
        *,
        table_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersionListing:
        """Get a list of decision table versions

        GET /api/v2/businessrules/decisiontables/{tableId}/versions
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTable:view
        Query params: after, pageSize, status, hasSnapshot
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions',
            path_params={'tableId': table_id},
            query=query,
            query_collection_formats={'status': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_versions(
        self,
        *,
        table_id: str,
        body: _schemas.CreateDecisionTableVersionRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Create a new decision table version. When sourceVersion is not provided, the draft is created from the published version.

        POST /api/v2/businessrules/decisiontables/{tableId}/versions
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions',
            path_params={'tableId': table_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_decisiontable_version(
        self,
        *,
        table_id: str,
        table_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Get a decision table version

        GET /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTable:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--versions--tableVersion-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            headers=headers,
            timeout=timeout,
        )

    async def patch_businessrules_decisiontable_version(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.UpdateDecisionTableVersionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Update a decision table version

        PATCH /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-businessrules-decisiontables--tableId--versions--tableVersion-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_businessrules_decisiontable_version(
        self,
        *,
        table_id: str,
        table_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a decision table version

        DELETE /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--versions--tableVersion-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_version_copy(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.CopyDecisionTableRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Copy a decision table version

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/copy
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:copy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--copy
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/copy',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_version_execute(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.DecisionTableExecutionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableExecutionResponse:
        """Execute a decision table version

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/execute
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--execute
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/execute',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_businessrules_decisiontable_version_publish(
        self,
        *,
        table_id: str,
        table_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Publish a decision table version

        PUT /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/publish
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--publish
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/publish',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_version_rollback(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.RollbackDecisionTableVersionRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Re-publish a superseded decision table version as the current published version

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rollback
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:rollback
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rollback
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rollback',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_decisiontable_version_rows(
        self,
        *,
        table_id: str,
        table_version: int,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableRowListing:
        """Get a list of decision table rows.

        GET /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableRow:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_version_rows(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.CreateDecisionTableRowRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableRow:
        """Create a decision table row

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:decisionTableRow:add, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_version_rows_bulk_add(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.BulkAddDecisionTableRowsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkAddDecisionTableRowsResponse:
        """Bulk add decision table rows

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/add
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:decisionTableRow:add, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows-bulk-add
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/add',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_version_rows_bulk_remove(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.BulkDeleteDecisionTableRowsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk delete decision table rows

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/remove
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:decisionTableRow:delete, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows-bulk-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/remove',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_version_rows_bulk_update(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.BulkUpdateDecisionTableRowsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkUpdateDecisionTableRowsResponse:
        """Bulk update decision table rows

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/update
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:decisionTableRow:edit, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows-bulk-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/bulk/update',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_version_rows_search(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.SearchDecisionTableRowsRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableRowListing:
        """Search for decision table rows

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/search
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableRow:search
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/search',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_decisiontable_version_row(
        self,
        *,
        table_id: str,
        table_version: int,
        row_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableRow:
        """Get a decision table row

        GET /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:decisionTableRow:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows--rowId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}',
            path_params={'tableId': table_id, 'tableVersion': table_version, 'rowId': row_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_businessrules_decisiontable_version_row(
        self,
        *,
        table_id: str,
        table_version: int,
        row_id: str,
        body: _schemas.PutDecisionTableRowRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableRow:
        """Full update a decision table row

        PUT /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:decisionTableRow:edit, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows--rowId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}',
            path_params={'tableId': table_id, 'tableVersion': table_version, 'rowId': row_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_businessrules_decisiontable_version_row(
        self,
        *,
        table_id: str,
        table_version: int,
        row_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a decision table row

        DELETE /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}
        OAuth Scopes: business-rules
        Permissions (ALL): businessrules:decisionTableRow:delete, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--rows--rowId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/rows/{rowId}',
            path_params={'tableId': table_id, 'tableVersion': table_version, 'rowId': row_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_version_snapshot(
        self,
        *,
        table_id: str,
        table_version: int,
        body: _schemas.CreateDecisionTableSnapshotRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Creates a decision table version snapshot

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/snapshot
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTableSnapshot:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--snapshot
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/snapshot',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_businessrules_decisiontable_version_snapshot(
        self,
        *,
        table_id: str,
        table_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a decision table version snapshot

        DELETE /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/snapshot
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTableSnapshot:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--snapshot
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/snapshot',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_decisiontable_version_sync(
        self,
        *,
        table_id: str,
        table_version: int,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DecisionTableVersion:
        """Update the Business Rules Schema to the latest version for a given decision table version

        POST /api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/sync
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:decisionTable:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-decisiontables--tableId--versions--tableVersion--sync
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/decisiontables/{tableId}/versions/{tableVersion}/sync',
            path_params={'tableId': table_id, 'tableVersion': table_version},
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessRulesDataSchemaListing:
        """Get a list of schemas.

        GET /api/v2/businessrules/schemas
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:businessRulesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/schemas',
            headers=headers,
            timeout=timeout,
        )

    async def post_businessrules_schemas(
        self,
        *,
        body: _schemas.BusinessRulesSchemaCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessRulesDataSchema:
        """Create a schema

        POST /api/v2/businessrules/schemas
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:businessRulesSchema:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-businessrules-schemas
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/businessrules/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the core types from which all schemas are built.

        GET /api/v2/businessrules/schemas/coretypes
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:businessRulesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas-coretypes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get a specific named core type.

        GET /api/v2/businessrules/schemas/coretypes/{coreTypeName}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:businessRulesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas-coretypes--coreTypeName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessRulesDataSchema:
        """Get a schema

        GET /api/v2/businessrules/schemas/{schemaId}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:businessRulesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas--schemaId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_businessrules_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.BusinessRulesSchemaUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessRulesDataSchema:
        """Update a schema

        PUT /api/v2/businessrules/schemas/{schemaId}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:businessRulesSchema:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-businessrules-schemas--schemaId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/businessrules/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_businessrules_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schema

        DELETE /api/v2/businessrules/schemas/{schemaId}
        OAuth Scopes: business-rules
        Permissions (ANY): businessrules:businessRulesSchema:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-businessrules-schemas--schemaId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/businessrules/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_schema_versions(
        self,
        *,
        schema_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessRulesDataSchemaListing:
        """List schema versions

        GET /api/v2/businessrules/schemas/{schemaId}/versions
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:businessRulesSchema:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas--schemaId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_businessrules_schema_version(
        self,
        *,
        schema_id: str,
        schema_version: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BusinessRulesDataSchema:
        """Get a schema version

        GET /api/v2/businessrules/schemas/{schemaId}/versions/{schemaVersion}
        OAuth Scopes: business-rules, business-rules:readonly
        Permissions (ANY): businessrules:businessRulesSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-businessrules-schemas--schemaId--versions--schemaVersion-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/businessrules/schemas/{schemaId}/versions/{schemaVersion}',
            path_params={'schemaId': schema_id, 'schemaVersion': schema_version},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['BusinessRulesApi', 'AsyncBusinessRulesApi']
