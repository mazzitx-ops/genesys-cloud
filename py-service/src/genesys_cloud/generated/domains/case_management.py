"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Case Management (case-management) — 50 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class CaseManagementApi:
    """Synchronous Case Management API (50 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_casemanagement_caseplans(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseplanListing:
        """Get a list of Caseplans.

        GET /api/v2/casemanagement/caseplans
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseplan:view
        Query params: after, pageSize, customerIntentId, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_caseplans(
        self,
        *,
        body: _schemas.CaseplanCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseplanCreateResponse:
        """Create a Caseplan.

        POST /api/v2/casemanagement/caseplans
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseplan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_caseplans_query(
        self,
        *,
        body: _schemas.CaseplanQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseplanQueryEntityListing:
        """Query for Caseplans.

        POST /api/v2/casemanagement/caseplans/query
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseplan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_caseplan(
        self,
        *,
        caseplan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Caseplan:
        """Get a Caseplan.

        GET /api/v2/casemanagement/caseplans/{caseplanId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseplan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}',
            path_params={'caseplanId': caseplan_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_casemanagement_caseplan(
        self,
        *,
        caseplan_id: str,
        body: _schemas.CaseplanUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Caseplan:
        """Update the attributes of a Caseplan.

        PATCH /api/v2/casemanagement/caseplans/{caseplanId}
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:caseplan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-caseplans--caseplanId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/caseplans/{caseplanId}',
            path_params={'caseplanId': caseplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_casemanagement_caseplan(
        self,
        *,
        caseplan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a Caseplan.

        DELETE /api/v2/casemanagement/caseplans/{caseplanId}
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:caseplan:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-caseplans--caseplanId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/casemanagement/caseplans/{caseplanId}',
            path_params={'caseplanId': caseplan_id},
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_caseplan_dataschemas(
        self,
        *,
        caseplan_id: str,
        body: _schemas.CaseplanDataSchemaRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseplanDataSchema:
        """Add a data schema to a draft Caseplan.

        POST /api/v2/casemanagement/caseplans/{caseplanId}/dataschemas
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:caseplanDataSchemas:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--dataschemas
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/dataschemas',
            path_params={'caseplanId': caseplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_casemanagement_caseplan_dataschema(
        self,
        *,
        caseplan_id: str,
        schema_key_name: str,
        body: _schemas.CaseplanDataSchemaRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseplanDataSchema:
        """Update a data schema on a draft Caseplan.

        PUT /api/v2/casemanagement/caseplans/{caseplanId}/dataschemas/{schemaKeyName}
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:caseplanDataSchemas:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-casemanagement-caseplans--caseplanId--dataschemas--schemaKeyName-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/dataschemas/{schemaKeyName}',
            path_params={'caseplanId': caseplan_id, 'schemaKeyName': schema_key_name},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_casemanagement_caseplan_dataschema(
        self,
        *,
        caseplan_id: str,
        schema_key_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Remove a data schema from a draft Caseplan.

        DELETE /api/v2/casemanagement/caseplans/{caseplanId}/dataschemas/{schemaKeyName}
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:caseplanDataSchemas:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-caseplans--caseplanId--dataschemas--schemaKeyName-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/dataschemas/{schemaKeyName}',
            path_params={'caseplanId': caseplan_id, 'schemaKeyName': schema_key_name},
            headers=headers,
            timeout=timeout,
        )

    def put_casemanagement_caseplan_intakesettings(
        self,
        *,
        caseplan_id: str,
        body: _schemas.IntakeSettingsUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntakeSettingsListing:
        """Update the intake settings for a Caseplan.

        PUT /api/v2/casemanagement/caseplans/{caseplanId}/intakesettings
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseplanIntakeSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-casemanagement-caseplans--caseplanId--intakesettings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/intakesettings',
            path_params={'caseplanId': caseplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_caseplan_publish(
        self,
        *,
        caseplan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Caseplan:
        """Publish Caseplan.

        POST /api/v2/casemanagement/caseplans/{caseplanId}/publish
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseplan:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--publish
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/publish',
            path_params={'caseplanId': caseplan_id},
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_caseplan_stageplans(
        self,
        *,
        caseplan_id: str,
        body: _schemas.StageplanCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Stageplan:
        """Create a Stageplan on a draft Caseplan.

        POST /api/v2/casemanagement/caseplans/{caseplanId}/stageplans
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:stageplan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--stageplans
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/stageplans',
            path_params={'caseplanId': caseplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_casemanagement_caseplan_stageplan(
        self,
        *,
        caseplan_id: str,
        stageplan_id: str,
        body: _schemas.StageplanUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Stageplan:
        """Update the attributes of a Stageplan.

        PATCH /api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:stageplan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-caseplans--caseplanId--stageplans--stageplanId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}',
            path_params={'caseplanId': caseplan_id, 'stageplanId': stageplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_casemanagement_caseplan_stageplan(
        self,
        *,
        caseplan_id: str,
        stageplan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a Stageplan from a draft Caseplan.

        DELETE /api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:stageplan:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-caseplans--caseplanId--stageplans--stageplanId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}',
            path_params={'caseplanId': caseplan_id, 'stageplanId': stageplan_id},
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_caseplan_stageplan_reposition(
        self,
        *,
        caseplan_id: str,
        stageplan_id: str,
        body: _schemas.StageplanReposition | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Reposition a Stageplan within a draft Caseplan.

        POST /api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}/reposition
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:stageplan:reposition
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--stageplans--stageplanId--reposition
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}/reposition',
            path_params={'caseplanId': caseplan_id, 'stageplanId': stageplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_casemanagement_caseplan_stageplan_stepplan(
        self,
        *,
        caseplan_id: str,
        stageplan_id: str,
        stepplan_id: str,
        body: _schemas.StepplanUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Stepplan:
        """Update the attributes of a Stepplan.

        PATCH /api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}/stepplans/{stepplanId}
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:stepplan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-caseplans--caseplanId--stageplans--stageplanId--stepplans--stepplanId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}/stepplans/{stepplanId}',
            path_params={'caseplanId': caseplan_id, 'stageplanId': stageplan_id, 'stepplanId': stepplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_caseplan_versions(
        self,
        *,
        caseplan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Caseplan:
        """Create Caseplan version.

        POST /api/v2/casemanagement/caseplans/{caseplanId}/versions
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:caseplan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--versions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions',
            path_params={'caseplanId': caseplan_id},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_caseplan_version(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Caseplan:
        """Get a Caseplan version.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseplan:version
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_caseplan_version_dataschemas(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseplanDataSchemaListing:
        """Get the data schemas for a Caseplan version.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/dataschemas
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseplanDataSchemas:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--dataschemas
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/dataschemas',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_caseplan_version_intakesettings(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntakeSettingsListing:
        """Get the intake settings for a Caseplan version.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/intakesettings
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseplanIntakeSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--intakesettings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/intakesettings',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_caseplan_version_stageplans(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StageplanListing:
        """Get a list of Stageplans.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:stageplan:view
        Query params: after, pageSize, expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--stageplans
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_caseplan_version_stageplan(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        stageplan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Stageplan:
        """Get a Stageplan.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:stageplan:view
        Query params: expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--stageplans--stageplanId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id, 'stageplanId': stageplan_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_caseplan_version_stageplan_stepplans(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        stageplan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StepplanListing:
        """Get a list of Stepplans.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}/stepplans
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:stepplan:view
        Query params: after, pageSize, expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--stageplans--stageplanId--stepplans
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}/stepplans',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id, 'stageplanId': stageplan_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_caseplan_version_stageplan_stepplan(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        stageplan_id: str,
        stepplan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Stepplan:
        """Get a Stepplan.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}/stepplans/{stepplanId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:stepplan:view
        Query params: expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--stageplans--stageplanId--stepplans--stepplanId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}/stepplans/{stepplanId}',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id, 'stageplanId': stageplan_id, 'stepplanId': stepplan_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_cases(
        self,
        *,
        body: _schemas.CaseCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Create a Case.

        POST /api/v2/casemanagement/cases
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:case:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/cases',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_cases_associations_query(
        self,
        *,
        body: _schemas.CaseAssociationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseAssociationQueryEntityListing:
        """Query for Case associations by interaction.

        POST /api/v2/casemanagement/cases/associations/query
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseAssociation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases-associations-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/cases/associations/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_cases_externalcontact(
        self,
        *,
        external_contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseListing:
        """Get a list of Cases for an External Contact.

        GET /api/v2/casemanagement/cases/externalcontacts/{externalContactId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseExternalContact:view
        Query params: after, pageSize, divisionIds, expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases-externalcontacts--externalContactId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/externalcontacts/{externalContactId}',
            path_params={'externalContactId': external_contact_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_cases_query_jobs(
        self,
        *,
        body: _schemas.CaseQueryJobCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseQueryJobResponse:
        """Create a Case query job.

        POST /api/v2/casemanagement/cases/query/jobs
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:queryJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases-query-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/cases/query/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_cases_query_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseQueryJobResponse:
        """Get a case query job by id

        GET /api/v2/casemanagement/cases/query/jobs/{jobId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ALL): caseManagement:queryJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases-query-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/query/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_cases_query_job_results(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseQueryJobResultsResponse:
        """Get results for a case query job

        GET /api/v2/casemanagement/cases/query/jobs/{jobId}/results
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ALL): caseManagement:queryJobResults:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases-query-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/query/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_cases_reference(
        self,
        *,
        reference_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Get a Case by reference.

        GET /api/v2/casemanagement/cases/references/{referenceId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseReference:view
        Query params: expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases-references--referenceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/references/{referenceId}',
            path_params={'referenceId': reference_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_case(
        self,
        *,
        case_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Get a Case.

        GET /api/v2/casemanagement/cases/{caseId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:case:view
        Query params: expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}',
            path_params={'caseId': case_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def delete_casemanagement_case(
        self,
        *,
        case_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a Case.

        DELETE /api/v2/casemanagement/cases/{caseId}
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:case:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-cases--caseId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/casemanagement/cases/{caseId}',
            path_params={'caseId': case_id},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_case_associations(
        self,
        *,
        case_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseAssociationListing:
        """Get a list of Case associations for the Case.

        GET /api/v2/casemanagement/cases/{caseId}/associations
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseAssociation:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--associations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/associations',
            path_params={'caseId': case_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_case_associations(
        self,
        *,
        case_id: str,
        body: _schemas.CaseAssociationCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseAssociation:
        """Create a Case association.

        POST /api/v2/casemanagement/cases/{caseId}/associations
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseAssociation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases--caseId--associations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/cases/{caseId}/associations',
            path_params={'caseId': case_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_case_association(
        self,
        *,
        case_id: str,
        association_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseAssociation:
        """Get a Case Association.

        GET /api/v2/casemanagement/cases/{caseId}/associations/{associationId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseAssociation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--associations--associationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/associations/{associationId}',
            path_params={'caseId': case_id, 'associationId': association_id},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_case_comments(
        self,
        *,
        case_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommentListing:
        """Get comments for a Case.

        GET /api/v2/casemanagement/cases/{caseId}/comments
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:comment:view
        Query params: after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--comments
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/comments',
            path_params={'caseId': case_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_case_comments(
        self,
        *,
        case_id: str,
        body: _schemas.CommentCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Comment:
        """Add a comment to a Case.

        POST /api/v2/casemanagement/cases/{caseId}/comments
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:comment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases--caseId--comments
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/cases/{caseId}/comments',
            path_params={'caseId': case_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_casemanagement_case_comments_me_comment_id(
        self,
        *,
        case_id: str,
        comment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete my Comment.

        DELETE /api/v2/casemanagement/cases/{caseId}/comments/me/{commentId}
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:commentSelf:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-cases--caseId--comments-me--commentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/casemanagement/cases/{caseId}/comments/me/{commentId}',
            path_params={'caseId': case_id, 'commentId': comment_id},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_case_comment(
        self,
        *,
        case_id: str,
        comment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Comment:
        """Get a Comment.

        GET /api/v2/casemanagement/cases/{caseId}/comments/{commentId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:comment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--comments--commentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/comments/{commentId}',
            path_params={'caseId': case_id, 'commentId': comment_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_casemanagement_case_datedue(
        self,
        *,
        case_id: str,
        body: _schemas.CaseDateDueUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Update the due date of a Case.

        PATCH /api/v2/casemanagement/cases/{caseId}/datedue
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseDateDue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-cases--caseId--datedue
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/cases/{caseId}/datedue',
            path_params={'caseId': case_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_casemanagement_case_owner(
        self,
        *,
        case_id: str,
        body: _schemas.CaseOwnerUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Update the ownerId of a Case

        PATCH /api/v2/casemanagement/cases/{caseId}/owner
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseOwner:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-cases--caseId--owner
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/cases/{caseId}/owner',
            path_params={'caseId': case_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_casemanagement_case_priority(
        self,
        *,
        case_id: str,
        body: _schemas.CasePriorityUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Update priority of a Case.

        PATCH /api/v2/casemanagement/cases/{caseId}/priority
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:casePriority:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-cases--caseId--priority
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/cases/{caseId}/priority',
            path_params={'caseId': case_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_case_stages(
        self,
        *,
        case_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StageListing:
        """Get a list of Stages.

        GET /api/v2/casemanagement/cases/{caseId}/stages
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:stage:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--stages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/stages',
            path_params={'caseId': case_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_case_stage(
        self,
        *,
        case_id: str,
        stage_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Stage:
        """Get a Stage.

        GET /api/v2/casemanagement/cases/{caseId}/stages/{stageId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:stage:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--stages--stageId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/stages/{stageId}',
            path_params={'caseId': case_id, 'stageId': stage_id},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_case_stage_steps(
        self,
        *,
        case_id: str,
        stage_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StepListing:
        """Get a list of Steps.

        GET /api/v2/casemanagement/cases/{caseId}/stages/{stageId}/steps
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:step:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--stages--stageId--steps
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/stages/{stageId}/steps',
            path_params={'caseId': case_id, 'stageId': stage_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_case_stage_step(
        self,
        *,
        case_id: str,
        stage_id: str,
        step_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Step:
        """Get a Step.

        GET /api/v2/casemanagement/cases/{caseId}/stages/{stageId}/steps/{stepId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:step:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--stages--stageId--steps--stepId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/stages/{stageId}/steps/{stepId}',
            path_params={'caseId': case_id, 'stageId': stage_id, 'stepId': step_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_casemanagement_case_summary(
        self,
        *,
        case_id: str,
        body: _schemas.CaseSummaryUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Update summary of a Case.

        PATCH /api/v2/casemanagement/cases/{caseId}/summary
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseSummary:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-cases--caseId--summary
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/cases/{caseId}/summary',
            path_params={'caseId': case_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_casemanagement_case_terminate_jobs(
        self,
        *,
        case_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TerminateJob:
        """Create a Terminate Job for a Case.

        POST /api/v2/casemanagement/cases/{caseId}/terminate/jobs
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:terminateJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases--caseId--terminate-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/casemanagement/cases/{caseId}/terminate/jobs',
            path_params={'caseId': case_id},
            headers=headers,
            timeout=timeout,
        )

    def get_casemanagement_case_terminate_job(
        self,
        *,
        case_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TerminateJob:
        """Get a Terminate Job for a Case.

        GET /api/v2/casemanagement/cases/{caseId}/terminate/jobs/{jobId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:terminateJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--terminate-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/terminate/jobs/{jobId}',
            path_params={'caseId': case_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncCaseManagementApi:
    """Asynchronous Case Management API (50 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_casemanagement_caseplans(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseplanListing:
        """Get a list of Caseplans.

        GET /api/v2/casemanagement/caseplans
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseplan:view
        Query params: after, pageSize, customerIntentId, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_caseplans(
        self,
        *,
        body: _schemas.CaseplanCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseplanCreateResponse:
        """Create a Caseplan.

        POST /api/v2/casemanagement/caseplans
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseplan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_caseplans_query(
        self,
        *,
        body: _schemas.CaseplanQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseplanQueryEntityListing:
        """Query for Caseplans.

        POST /api/v2/casemanagement/caseplans/query
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseplan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_caseplan(
        self,
        *,
        caseplan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Caseplan:
        """Get a Caseplan.

        GET /api/v2/casemanagement/caseplans/{caseplanId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseplan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}',
            path_params={'caseplanId': caseplan_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_casemanagement_caseplan(
        self,
        *,
        caseplan_id: str,
        body: _schemas.CaseplanUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Caseplan:
        """Update the attributes of a Caseplan.

        PATCH /api/v2/casemanagement/caseplans/{caseplanId}
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:caseplan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-caseplans--caseplanId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/caseplans/{caseplanId}',
            path_params={'caseplanId': caseplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_casemanagement_caseplan(
        self,
        *,
        caseplan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a Caseplan.

        DELETE /api/v2/casemanagement/caseplans/{caseplanId}
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:caseplan:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-caseplans--caseplanId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/casemanagement/caseplans/{caseplanId}',
            path_params={'caseplanId': caseplan_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_caseplan_dataschemas(
        self,
        *,
        caseplan_id: str,
        body: _schemas.CaseplanDataSchemaRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseplanDataSchema:
        """Add a data schema to a draft Caseplan.

        POST /api/v2/casemanagement/caseplans/{caseplanId}/dataschemas
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:caseplanDataSchemas:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--dataschemas
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/dataschemas',
            path_params={'caseplanId': caseplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_casemanagement_caseplan_dataschema(
        self,
        *,
        caseplan_id: str,
        schema_key_name: str,
        body: _schemas.CaseplanDataSchemaRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseplanDataSchema:
        """Update a data schema on a draft Caseplan.

        PUT /api/v2/casemanagement/caseplans/{caseplanId}/dataschemas/{schemaKeyName}
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:caseplanDataSchemas:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-casemanagement-caseplans--caseplanId--dataschemas--schemaKeyName-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/dataschemas/{schemaKeyName}',
            path_params={'caseplanId': caseplan_id, 'schemaKeyName': schema_key_name},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_casemanagement_caseplan_dataschema(
        self,
        *,
        caseplan_id: str,
        schema_key_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Remove a data schema from a draft Caseplan.

        DELETE /api/v2/casemanagement/caseplans/{caseplanId}/dataschemas/{schemaKeyName}
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:caseplanDataSchemas:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-caseplans--caseplanId--dataschemas--schemaKeyName-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/dataschemas/{schemaKeyName}',
            path_params={'caseplanId': caseplan_id, 'schemaKeyName': schema_key_name},
            headers=headers,
            timeout=timeout,
        )

    async def put_casemanagement_caseplan_intakesettings(
        self,
        *,
        caseplan_id: str,
        body: _schemas.IntakeSettingsUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntakeSettingsListing:
        """Update the intake settings for a Caseplan.

        PUT /api/v2/casemanagement/caseplans/{caseplanId}/intakesettings
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseplanIntakeSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-casemanagement-caseplans--caseplanId--intakesettings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/intakesettings',
            path_params={'caseplanId': caseplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_caseplan_publish(
        self,
        *,
        caseplan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Caseplan:
        """Publish Caseplan.

        POST /api/v2/casemanagement/caseplans/{caseplanId}/publish
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseplan:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--publish
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/publish',
            path_params={'caseplanId': caseplan_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_caseplan_stageplans(
        self,
        *,
        caseplan_id: str,
        body: _schemas.StageplanCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Stageplan:
        """Create a Stageplan on a draft Caseplan.

        POST /api/v2/casemanagement/caseplans/{caseplanId}/stageplans
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:stageplan:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--stageplans
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/stageplans',
            path_params={'caseplanId': caseplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_casemanagement_caseplan_stageplan(
        self,
        *,
        caseplan_id: str,
        stageplan_id: str,
        body: _schemas.StageplanUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Stageplan:
        """Update the attributes of a Stageplan.

        PATCH /api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:stageplan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-caseplans--caseplanId--stageplans--stageplanId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}',
            path_params={'caseplanId': caseplan_id, 'stageplanId': stageplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_casemanagement_caseplan_stageplan(
        self,
        *,
        caseplan_id: str,
        stageplan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a Stageplan from a draft Caseplan.

        DELETE /api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:stageplan:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-caseplans--caseplanId--stageplans--stageplanId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}',
            path_params={'caseplanId': caseplan_id, 'stageplanId': stageplan_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_caseplan_stageplan_reposition(
        self,
        *,
        caseplan_id: str,
        stageplan_id: str,
        body: _schemas.StageplanReposition | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Reposition a Stageplan within a draft Caseplan.

        POST /api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}/reposition
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:stageplan:reposition
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--stageplans--stageplanId--reposition
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}/reposition',
            path_params={'caseplanId': caseplan_id, 'stageplanId': stageplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_casemanagement_caseplan_stageplan_stepplan(
        self,
        *,
        caseplan_id: str,
        stageplan_id: str,
        stepplan_id: str,
        body: _schemas.StepplanUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Stepplan:
        """Update the attributes of a Stepplan.

        PATCH /api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}/stepplans/{stepplanId}
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:stepplan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-caseplans--caseplanId--stageplans--stageplanId--stepplans--stepplanId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/stageplans/{stageplanId}/stepplans/{stepplanId}',
            path_params={'caseplanId': caseplan_id, 'stageplanId': stageplan_id, 'stepplanId': stepplan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_caseplan_versions(
        self,
        *,
        caseplan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Caseplan:
        """Create Caseplan version.

        POST /api/v2/casemanagement/caseplans/{caseplanId}/versions
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:caseplan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-caseplans--caseplanId--versions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions',
            path_params={'caseplanId': caseplan_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_caseplan_version(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Caseplan:
        """Get a Caseplan version.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseplan:version
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_caseplan_version_dataschemas(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseplanDataSchemaListing:
        """Get the data schemas for a Caseplan version.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/dataschemas
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseplanDataSchemas:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--dataschemas
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/dataschemas',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_caseplan_version_intakesettings(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntakeSettingsListing:
        """Get the intake settings for a Caseplan version.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/intakesettings
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseplanIntakeSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--intakesettings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/intakesettings',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_caseplan_version_stageplans(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StageplanListing:
        """Get a list of Stageplans.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:stageplan:view
        Query params: after, pageSize, expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--stageplans
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_caseplan_version_stageplan(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        stageplan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Stageplan:
        """Get a Stageplan.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:stageplan:view
        Query params: expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--stageplans--stageplanId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id, 'stageplanId': stageplan_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_caseplan_version_stageplan_stepplans(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        stageplan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StepplanListing:
        """Get a list of Stepplans.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}/stepplans
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:stepplan:view
        Query params: after, pageSize, expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--stageplans--stageplanId--stepplans
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}/stepplans',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id, 'stageplanId': stageplan_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_caseplan_version_stageplan_stepplan(
        self,
        *,
        caseplan_id: str,
        version_id: str,
        stageplan_id: str,
        stepplan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Stepplan:
        """Get a Stepplan.

        GET /api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}/stepplans/{stepplanId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:stepplan:view
        Query params: expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-caseplans--caseplanId--versions--versionId--stageplans--stageplanId--stepplans--stepplanId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/caseplans/{caseplanId}/versions/{versionId}/stageplans/{stageplanId}/stepplans/{stepplanId}',
            path_params={'caseplanId': caseplan_id, 'versionId': version_id, 'stageplanId': stageplan_id, 'stepplanId': stepplan_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_cases(
        self,
        *,
        body: _schemas.CaseCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Create a Case.

        POST /api/v2/casemanagement/cases
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:case:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/cases',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_cases_associations_query(
        self,
        *,
        body: _schemas.CaseAssociationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseAssociationQueryEntityListing:
        """Query for Case associations by interaction.

        POST /api/v2/casemanagement/cases/associations/query
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseAssociation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases-associations-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/cases/associations/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_cases_externalcontact(
        self,
        *,
        external_contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseListing:
        """Get a list of Cases for an External Contact.

        GET /api/v2/casemanagement/cases/externalcontacts/{externalContactId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseExternalContact:view
        Query params: after, pageSize, divisionIds, expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases-externalcontacts--externalContactId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/externalcontacts/{externalContactId}',
            path_params={'externalContactId': external_contact_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_cases_query_jobs(
        self,
        *,
        body: _schemas.CaseQueryJobCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseQueryJobResponse:
        """Create a Case query job.

        POST /api/v2/casemanagement/cases/query/jobs
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:queryJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases-query-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/cases/query/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_cases_query_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseQueryJobResponse:
        """Get a case query job by id

        GET /api/v2/casemanagement/cases/query/jobs/{jobId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ALL): caseManagement:queryJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases-query-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/query/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_cases_query_job_results(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseQueryJobResultsResponse:
        """Get results for a case query job

        GET /api/v2/casemanagement/cases/query/jobs/{jobId}/results
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ALL): caseManagement:queryJobResults:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases-query-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/query/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_cases_reference(
        self,
        *,
        reference_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Get a Case by reference.

        GET /api/v2/casemanagement/cases/references/{referenceId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseReference:view
        Query params: expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases-references--referenceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/references/{referenceId}',
            path_params={'referenceId': reference_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_case(
        self,
        *,
        case_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Get a Case.

        GET /api/v2/casemanagement/cases/{caseId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:case:view
        Query params: expands
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}',
            path_params={'caseId': case_id},
            query=query,
            query_collection_formats={'expands': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def delete_casemanagement_case(
        self,
        *,
        case_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a Case.

        DELETE /api/v2/casemanagement/cases/{caseId}
        OAuth Scopes: case-management
        Permissions (ALL): caseManagement:case:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-cases--caseId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/casemanagement/cases/{caseId}',
            path_params={'caseId': case_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_case_associations(
        self,
        *,
        case_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseAssociationListing:
        """Get a list of Case associations for the Case.

        GET /api/v2/casemanagement/cases/{caseId}/associations
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseAssociation:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--associations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/associations',
            path_params={'caseId': case_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_case_associations(
        self,
        *,
        case_id: str,
        body: _schemas.CaseAssociationCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseAssociation:
        """Create a Case association.

        POST /api/v2/casemanagement/cases/{caseId}/associations
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseAssociation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases--caseId--associations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/cases/{caseId}/associations',
            path_params={'caseId': case_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_case_association(
        self,
        *,
        case_id: str,
        association_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CaseAssociation:
        """Get a Case Association.

        GET /api/v2/casemanagement/cases/{caseId}/associations/{associationId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:caseAssociation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--associations--associationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/associations/{associationId}',
            path_params={'caseId': case_id, 'associationId': association_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_case_comments(
        self,
        *,
        case_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommentListing:
        """Get comments for a Case.

        GET /api/v2/casemanagement/cases/{caseId}/comments
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:comment:view
        Query params: after, pageSize, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--comments
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/comments',
            path_params={'caseId': case_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_case_comments(
        self,
        *,
        case_id: str,
        body: _schemas.CommentCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Comment:
        """Add a comment to a Case.

        POST /api/v2/casemanagement/cases/{caseId}/comments
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:comment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases--caseId--comments
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/cases/{caseId}/comments',
            path_params={'caseId': case_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_casemanagement_case_comments_me_comment_id(
        self,
        *,
        case_id: str,
        comment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete my Comment.

        DELETE /api/v2/casemanagement/cases/{caseId}/comments/me/{commentId}
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:commentSelf:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-casemanagement-cases--caseId--comments-me--commentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/casemanagement/cases/{caseId}/comments/me/{commentId}',
            path_params={'caseId': case_id, 'commentId': comment_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_case_comment(
        self,
        *,
        case_id: str,
        comment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Comment:
        """Get a Comment.

        GET /api/v2/casemanagement/cases/{caseId}/comments/{commentId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:comment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--comments--commentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/comments/{commentId}',
            path_params={'caseId': case_id, 'commentId': comment_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_casemanagement_case_datedue(
        self,
        *,
        case_id: str,
        body: _schemas.CaseDateDueUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Update the due date of a Case.

        PATCH /api/v2/casemanagement/cases/{caseId}/datedue
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseDateDue:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-cases--caseId--datedue
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/cases/{caseId}/datedue',
            path_params={'caseId': case_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_casemanagement_case_owner(
        self,
        *,
        case_id: str,
        body: _schemas.CaseOwnerUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Update the ownerId of a Case

        PATCH /api/v2/casemanagement/cases/{caseId}/owner
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseOwner:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-cases--caseId--owner
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/cases/{caseId}/owner',
            path_params={'caseId': case_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_casemanagement_case_priority(
        self,
        *,
        case_id: str,
        body: _schemas.CasePriorityUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Update priority of a Case.

        PATCH /api/v2/casemanagement/cases/{caseId}/priority
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:casePriority:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-cases--caseId--priority
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/cases/{caseId}/priority',
            path_params={'caseId': case_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_case_stages(
        self,
        *,
        case_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StageListing:
        """Get a list of Stages.

        GET /api/v2/casemanagement/cases/{caseId}/stages
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:stage:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--stages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/stages',
            path_params={'caseId': case_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_case_stage(
        self,
        *,
        case_id: str,
        stage_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Stage:
        """Get a Stage.

        GET /api/v2/casemanagement/cases/{caseId}/stages/{stageId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:stage:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--stages--stageId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/stages/{stageId}',
            path_params={'caseId': case_id, 'stageId': stage_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_case_stage_steps(
        self,
        *,
        case_id: str,
        stage_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StepListing:
        """Get a list of Steps.

        GET /api/v2/casemanagement/cases/{caseId}/stages/{stageId}/steps
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:step:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--stages--stageId--steps
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/stages/{stageId}/steps',
            path_params={'caseId': case_id, 'stageId': stage_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_case_stage_step(
        self,
        *,
        case_id: str,
        stage_id: str,
        step_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Step:
        """Get a Step.

        GET /api/v2/casemanagement/cases/{caseId}/stages/{stageId}/steps/{stepId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:step:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--stages--stageId--steps--stepId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/stages/{stageId}/steps/{stepId}',
            path_params={'caseId': case_id, 'stageId': stage_id, 'stepId': step_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_casemanagement_case_summary(
        self,
        *,
        case_id: str,
        body: _schemas.CaseSummaryUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Case:
        """Update summary of a Case.

        PATCH /api/v2/casemanagement/cases/{caseId}/summary
        OAuth Scopes: case-management
        Permissions (ANY): caseManagement:caseSummary:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-casemanagement-cases--caseId--summary
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/casemanagement/cases/{caseId}/summary',
            path_params={'caseId': case_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_casemanagement_case_terminate_jobs(
        self,
        *,
        case_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TerminateJob:
        """Create a Terminate Job for a Case.

        POST /api/v2/casemanagement/cases/{caseId}/terminate/jobs
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:terminateJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-casemanagement-cases--caseId--terminate-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/casemanagement/cases/{caseId}/terminate/jobs',
            path_params={'caseId': case_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_casemanagement_case_terminate_job(
        self,
        *,
        case_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TerminateJob:
        """Get a Terminate Job for a Case.

        GET /api/v2/casemanagement/cases/{caseId}/terminate/jobs/{jobId}
        OAuth Scopes: case-management, case-management:readonly
        Permissions (ANY): caseManagement:terminateJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-casemanagement-cases--caseId--terminate-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/casemanagement/cases/{caseId}/terminate/jobs/{jobId}',
            path_params={'caseId': case_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['CaseManagementApi', 'AsyncCaseManagementApi']
