"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Integrations (integrations) — 86 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class IntegrationsApi:
    """Synchronous Integrations API (86 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_integrations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntegrationEntityListing:
        """List integrations

        GET /api/v2/integrations
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, ids, integrationType, reportedState, credentialId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations',
            query=query,
            query_collection_formats={'expand': 'multi', 'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_integrations(
        self,
        *,
        body: _schemas.CreateIntegrationRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Integration:
        """Create an integration.

        POST /api/v2/integrations
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_actions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionEntityListing:
        """Retrieves all actions associated with filters passed in via query param.

        GET /api/v2/integrations/actions
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: pageSize, pageNumber, nextPage, previousPage, sortBy, sortOrder, category, name, ids, secure, includeAuthActions, includeConfig
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_actions(
        self,
        *,
        body: _schemas.PostActionInput | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Create a new Action. Not supported for 'Function Integration' actions. Function integrations must be created as drafts to allow managing of uploading required ZIP function package before they may be used as a published action.

        POST /api/v2/integrations/actions
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/actions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_actions_categories(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoryEntityListing:
        """Retrieves all categories of available Actions

        GET /api/v2/integrations/actions/categories
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: pageSize, pageNumber, nextPage, previousPage, sortBy, sortOrder, secure
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-categories
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/categories',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_actions_certificates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionCertificateListing:
        """Retrieves the available mTLS client certificates in use. This endpoint will return inconsistent results while a certificate rotation is in progress.

        GET /api/v2/integrations/actions/certificates
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:actionCertificate:view
        Query params: status, type
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-certificates
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/certificates',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_actions_certificates_truststore(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustedCertificates:
        """Retrieves basic info about trusted root CA certificates

        GET /api/v2/integrations/actions/certificates/truststore
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:actionCertificate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-certificates-truststore
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/certificates/truststore',
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_actions_drafts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionEntityListing:
        """Retrieves all action drafts associated with the filters passed in via query param.

        GET /api/v2/integrations/actions/drafts
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: pageSize, pageNumber, nextPage, previousPage, sortBy, sortOrder, category, name, ids, secure, includeAuthActions, includeConfig
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-drafts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/drafts',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_actions_drafts(
        self,
        *,
        body: _schemas.PostActionInput | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Create a new Draft

        POST /api/v2/integrations/actions/drafts
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions-drafts
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/drafts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_actions_functions_runtimes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.FunctionRuntime]:
        """Get action function settings for Action

        GET /api/v2/integrations/actions/functions/runtimes
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:actionFunction:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-functions-runtimes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/functions/runtimes',
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_action(
        self,
        *,
        action_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Retrieves a single Action matching id.

        GET /api/v2/integrations/actions/{actionId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: expand, flatten, includeConfig
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}',
            path_params={'actionId': action_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_integrations_action(
        self,
        *,
        action_id: str,
        body: _schemas.UpdateActionInput | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Patch an Action

        PATCH /api/v2/integrations/actions/{actionId}
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-integrations-actions--actionId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/integrations/actions/{actionId}',
            path_params={'actionId': action_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_integrations_action(
        self,
        *,
        action_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an Action

        DELETE /api/v2/integrations/actions/{actionId}
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-integrations-actions--actionId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/integrations/actions/{actionId}',
            path_params={'actionId': action_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_action_draft(
        self,
        *,
        action_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Retrieve a Draft

        GET /api/v2/integrations/actions/{actionId}/draft
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: expand, flatten, includeConfig
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/draft',
            path_params={'actionId': action_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_action_draft(
        self,
        *,
        action_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Create a new Draft from existing Action

        POST /api/v2/integrations/actions/{actionId}/draft
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/draft',
            path_params={'actionId': action_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_integrations_action_draft(
        self,
        *,
        action_id: str,
        body: _schemas.UpdateDraftInput | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Update an existing Draft

        PATCH /api/v2/integrations/actions/{actionId}/draft
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-integrations-actions--actionId--draft
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/integrations/actions/{actionId}/draft',
            path_params={'actionId': action_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_integrations_action_draft(
        self,
        *,
        action_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Draft

        DELETE /api/v2/integrations/actions/{actionId}/draft
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-integrations-actions--actionId--draft
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/integrations/actions/{actionId}/draft',
            path_params={'actionId': action_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_action_draft_function(
        self,
        *,
        action_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FunctionConfig:
        """Get draft function settings for Action

        GET /api/v2/integrations/actions/{actionId}/draft/function
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:actionFunction:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft-function
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/draft/function',
            path_params={'actionId': action_id},
            headers=headers,
            timeout=timeout,
        )

    def put_integrations_action_draft_function(
        self,
        *,
        action_id: str,
        body: _schemas.Function | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FunctionConfig:
        """Update draft function settings.

        PUT /api/v2/integrations/actions/{actionId}/draft/function
        OAuth Scopes: integrations
        Permissions (ANY): integrations:actionFunction:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-actions--actionId--draft-function
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/integrations/actions/{actionId}/draft/function',
            path_params={'actionId': action_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_action_draft_function_upload(
        self,
        *,
        action_id: str,
        body: _schemas.FunctionUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FunctionUploadResponse:
        """Create upload presigned URL for draft function package file.

        POST /api/v2/integrations/actions/{actionId}/draft/function/upload
        OAuth Scopes: upload
        Permissions (ANY): integrations:actionFunction:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft-function-upload
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/draft/function/upload',
            path_params={'actionId': action_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_action_draft_publish(
        self,
        *,
        action_id: str,
        body: _schemas.PublishDraftInput | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Publish a Draft and make it the active Action configuration

        POST /api/v2/integrations/actions/{actionId}/draft/publish
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft-publish
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/draft/publish',
            path_params={'actionId': action_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_action_draft_schema(
        self,
        *,
        action_id: str,
        file_name: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSchemaDocument:
        """Retrieve schema for a Draft based on filename.

        GET /api/v2/integrations/actions/{actionId}/draft/schemas/{fileName}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: flatten
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft-schemas--fileName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/draft/schemas/{fileName}',
            path_params={'actionId': action_id, 'fileName': file_name},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_action_draft_template(
        self,
        *,
        action_id: str,
        file_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Retrieve templates for a Draft based on filename.

        GET /api/v2/integrations/actions/{actionId}/draft/templates/{fileName}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft-templates--fileName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/draft/templates/{fileName}',
            path_params={'actionId': action_id, 'fileName': file_name},
            accept='text/plain',
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_action_draft_test(
        self,
        *,
        action_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestExecutionResult:
        """Test the execution of a draft. Responses will show execution steps broken out with intermediate results to help in debugging.

        POST /api/v2/integrations/actions/{actionId}/draft/test
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:execute
        Query params: flatten
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft-test
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/draft/test',
            path_params={'actionId': action_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_action_draft_validation(
        self,
        *,
        action_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DraftValidationResult:
        """Validate current Draft configuration.

        GET /api/v2/integrations/actions/{actionId}/draft/validation
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:action:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft-validation
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/draft/validation',
            path_params={'actionId': action_id},
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_action_execute(
        self,
        *,
        action_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, _t.Any]:
        """Execute Action and return response from 3rd party.  Responses will follow the schemas defined on the Action for success and error.

        POST /api/v2/integrations/actions/{actionId}/execute
        OAuth Scopes: integrations
        Permissions (ANY): bridge:actions:execute, integrations:action:execute
        Query params: flatten
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--execute
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/execute',
            path_params={'actionId': action_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_action_function(
        self,
        *,
        action_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FunctionConfig:
        """Get published function settings for Action

        GET /api/v2/integrations/actions/{actionId}/function
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:actionFunction:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--function
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/function',
            path_params={'actionId': action_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_action_schema(
        self,
        *,
        action_id: str,
        file_name: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSchemaDocument:
        """Retrieve schema for an action based on filename.

        GET /api/v2/integrations/actions/{actionId}/schemas/{fileName}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: flatten
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--schemas--fileName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/schemas/{fileName}',
            path_params={'actionId': action_id, 'fileName': file_name},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_action_template(
        self,
        *,
        action_id: str,
        file_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Retrieve text of templates for an action based on filename.

        GET /api/v2/integrations/actions/{actionId}/templates/{fileName}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--templates--fileName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/templates/{fileName}',
            path_params={'actionId': action_id, 'fileName': file_name},
            accept='text/plain',
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_action_test(
        self,
        *,
        action_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestExecutionResult:
        """Test the execution of an action. Responses will show execution steps broken out with intermediate results to help in debugging.

        POST /api/v2/integrations/actions/{actionId}/test
        OAuth Scopes: integrations
        Permissions (ANY): bridge:actions:execute, integrations:action:execute
        Query params: flatten
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--test
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/test',
            path_params={'actionId': action_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_botconnector_integration_id_bots(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotList:
        """Get a list of botConnector bots for this integration

        GET /api/v2/integrations/botconnector/{integrationId}/bots
        OAuth Scopes: textbots, textbots:readonly
        Permissions (ANY): integration:botconnector:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-botconnector--integrationId--bots
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/botconnector/{integrationId}/bots',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def put_integrations_botconnector_integration_id_bots(
        self,
        *,
        integration_id: str,
        body: _schemas.BotList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set a list of botConnector bots plus versions for this integration

        PUT /api/v2/integrations/botconnector/{integrationId}/bots
        OAuth Scopes: textbots
        Permissions (ANY): integration:botconnector:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-botconnector--integrationId--bots
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/integrations/botconnector/{integrationId}/bots',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_botconnector_integration_id_bots_summaries(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotConnectorBotSummaryEntityListing:
        """Get a summary list of botConnector bots for this integration

        GET /api/v2/integrations/botconnector/{integrationId}/bots/summaries
        OAuth Scopes: textbots, textbots:readonly
        Permissions (ANY): integration:botconnector:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-botconnector--integrationId--bots-summaries
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/botconnector/{integrationId}/bots/summaries',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_botconnector_integration_id_bot(
        self,
        *,
        integration_id: str,
        bot_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotConnectorBot:
        """Get a specific botConnector bot, plus versions, for this integration

        GET /api/v2/integrations/botconnector/{integrationId}/bots/{botId}
        OAuth Scopes: textbots, textbots:readonly
        Permissions (ANY): integration:botconnector:view
        Query params: version
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-botconnector--integrationId--bots--botId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/botconnector/{integrationId}/bots/{botId}',
            path_params={'integrationId': integration_id, 'botId': bot_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_botconnector_integration_id_bot_versions(
        self,
        *,
        integration_id: str,
        bot_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotConnectorBotVersionSummaryEntityListing:
        """Get a list of bot versions for a bot

        GET /api/v2/integrations/botconnector/{integrationId}/bots/{botId}/versions
        OAuth Scopes: textbots, textbots:readonly
        Permissions (ANY): integration:botconnector:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-botconnector--integrationId--bots--botId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/botconnector/{integrationId}/bots/{botId}/versions',
            path_params={'integrationId': integration_id, 'botId': bot_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_clientapps(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClientAppEntityListing:
        """List permitted client app integrations for the logged in user

        GET /api/v2/integrations/clientapps
        OAuth Scopes: integrations, integrations:readonly
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-clientapps
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/clientapps',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_credentials(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CredentialInfoListing:
        """List multiple sets of credentials

        GET /api/v2/integrations/credentials
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-credentials
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/credentials',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_credentials(
        self,
        *,
        body: _schemas.Credential | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CredentialInfo:
        """Create a set of credentials

        POST /api/v2/integrations/credentials
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-credentials
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/credentials',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_credentials_listing(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CredentialInfoCursorListing:
        """List multiple sets of credentials using cursor-based paging

        GET /api/v2/integrations/credentials/listing
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-credentials-listing
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/credentials/listing',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_credentials_types(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.CredentialType]:
        """List all credential types

        GET /api/v2/integrations/credentials/types
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-credentials-types
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/credentials/types',
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_credential(
        self,
        *,
        credential_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Credential:
        """Get a single credential with sensitive fields redacted

        GET /api/v2/integrations/credentials/{credentialId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-credentials--credentialId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/credentials/{credentialId}',
            path_params={'credentialId': credential_id},
            headers=headers,
            timeout=timeout,
        )

    def put_integrations_credential(
        self,
        *,
        credential_id: str,
        body: _schemas.Credential | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CredentialInfo:
        """Update a set of credentials

        PUT /api/v2/integrations/credentials/{credentialId}
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-credentials--credentialId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/integrations/credentials/{credentialId}',
            path_params={'credentialId': credential_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_integrations_credential(
        self,
        *,
        credential_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a set of credentials

        DELETE /api/v2/integrations/credentials/{credentialId}
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-integrations-credentials--credentialId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/integrations/credentials/{credentialId}',
            path_params={'credentialId': credential_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_audioconnector(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AudioConnectorIntegrationEntityListing:
        """Get a list of Audio Connector integrations

        GET /api/v2/integrations/speech/audioconnector
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-audioconnector
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/audioconnector',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_audioconnector_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AudioConnectorIntegration:
        """Get an Audio Connector integration

        GET /api/v2/integrations/speech/audioconnector/{integrationId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-audioconnector--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/audioconnector/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_dialogflow_agents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialogflowAgentSummaryEntityListing:
        """Get a list of Dialogflow agents in the customers' Google accounts

        GET /api/v2/integrations/speech/dialogflow/agents
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-dialogflow-agents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/dialogflow/agents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_dialogflow_agent(
        self,
        *,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialogflowAgent:
        """Get details about a Dialogflow agent

        GET /api/v2/integrations/speech/dialogflow/agents/{agentId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-dialogflow-agents--agentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/dialogflow/agents/{agentId}',
            path_params={'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_dialogflowcx_agents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialogflowCXAgentSummaryEntityListing:
        """Get a list of Dialogflow CX agents in the customers' Google accounts

        GET /api/v2/integrations/speech/dialogflowcx/agents
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-dialogflowcx-agents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/dialogflowcx/agents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_dialogflowcx_agent(
        self,
        *,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialogflowCXAgent:
        """Get details about a Dialogflow CX agent

        GET /api/v2/integrations/speech/dialogflowcx/agents/{agentId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-dialogflowcx-agents--agentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/dialogflowcx/agents/{agentId}',
            path_params={'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_lex_bot_alias(
        self,
        *,
        alias_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LexBotAlias:
        """Get details about a Lex bot alias

        GET /api/v2/integrations/speech/lex/bot/alias/{aliasId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lex-bot-alias--aliasId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/lex/bot/alias/{aliasId}',
            path_params={'aliasId': alias_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_lex_bot_bot_id_aliases(
        self,
        *,
        bot_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LexBotAliasEntityListing:
        """Get a list of aliases for a bot in the customer's AWS accounts

        GET /api/v2/integrations/speech/lex/bot/{botId}/aliases
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, status, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lex-bot--botId--aliases
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/lex/bot/{botId}/aliases',
            path_params={'botId': bot_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_lex_bots(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LexBotEntityListing:
        """Get a list of Lex bots in the customers' AWS accounts

        GET /api/v2/integrations/speech/lex/bots
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lex-bots
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/lex/bots',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_lexv2_bot_alias(
        self,
        *,
        alias_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LexV2BotAlias:
        """Get details about a Lex V2 bot alias

        GET /api/v2/integrations/speech/lexv2/bot/alias/{aliasId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lexv2-bot-alias--aliasId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/lexv2/bot/alias/{aliasId}',
            path_params={'aliasId': alias_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_lexv2_bot_bot_id_aliases(
        self,
        *,
        bot_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LexV2BotAliasEntityListing:
        """Get a list of aliases for a Lex V2 bot

        GET /api/v2/integrations/speech/lexv2/bot/{botId}/aliases
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, status, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lexv2-bot--botId--aliases
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/lexv2/bot/{botId}/aliases',
            path_params={'botId': bot_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_lexv2_bots(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LexV2BotEntityListing:
        """Get a list of Lex V2 bots

        GET /api/v2/integrations/speech/lexv2/bots
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lexv2-bots
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/lexv2/bots',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_nuance_nuance_integration_id_bots(
        self,
        *,
        nuance_integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NuanceBotEntityListing:
        """Get a list of Nuance bots available in the specified Integration

        GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, onlyRegisteredBots
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots',
            path_params={'nuanceIntegrationId': nuance_integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_speech_nuance_nuance_integration_id_bots_jobs(
        self,
        *,
        nuance_integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncJob:
        """Get a list of Nuance bots in the specified Integration asynchronously

        POST /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, onlyRegisteredBots
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs',
            path_params={'nuanceIntegrationId': nuance_integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_nuance_nuance_integration_id_bots_job(
        self,
        *,
        nuance_integration_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncJob:
        """Get the status of an asynchronous Nuance bots GET job

        GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs/{jobId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs/{jobId}',
            path_params={'nuanceIntegrationId': nuance_integration_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_nuance_nuance_integration_id_bots_job_results(
        self,
        *,
        nuance_integration_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NuanceBotEntityListing:
        """Get the result of an asynchronous Nuance bots GET job

        GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs/{jobId}/results
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs/{jobId}/results',
            path_params={'nuanceIntegrationId': nuance_integration_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def put_integrations_speech_nuance_nuance_integration_id_bots_launch_settings(
        self,
        *,
        nuance_integration_id: str,
        body: _schemas.NuanceBotLaunchSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the Nuance bot list for the specific bots made available to Genesys Cloud in the specified Integration

        PUT /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/launch/settings
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-launch-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/launch/settings',
            path_params={'nuanceIntegrationId': nuance_integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_speech_nuance_nuance_integration_id_bots_launch_validate(
        self,
        *,
        nuance_integration_id: str,
        body: _schemas.BotExecutionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Try out a single credential for a Nuance bot to know if the secret is correct

        POST /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/launch/validate
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-launch-validate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/launch/validate',
            path_params={'nuanceIntegrationId': nuance_integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_nuance_nuance_integration_id_bot(
        self,
        *,
        nuance_integration_id: str,
        bot_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NuanceBot:
        """Get a Nuance bot in the specified Integration

        GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: expand, targetChannel
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots--botId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}',
            path_params={'nuanceIntegrationId': nuance_integration_id, 'botId': bot_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_speech_nuance_nuance_integration_id_bot_jobs(
        self,
        *,
        nuance_integration_id: str,
        bot_id: str,
        body: str | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncJob:
        """Get a Nuance bot in the specified Integration asynchronously

        POST /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots--botId--jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs',
            path_params={'nuanceIntegrationId': nuance_integration_id, 'botId': bot_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_nuance_nuance_integration_id_bot_job(
        self,
        *,
        nuance_integration_id: str,
        bot_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncJob:
        """Get the status of an asynchronous Nuance bot GET job

        GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs/{jobId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots--botId--jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs/{jobId}',
            path_params={'nuanceIntegrationId': nuance_integration_id, 'botId': bot_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_nuance_nuance_integration_id_bot_job_results(
        self,
        *,
        nuance_integration_id: str,
        bot_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NuanceBot:
        """Get the result of an asynchronous Nuance bot GET job

        GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs/{jobId}/results
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots--botId--jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs/{jobId}/results',
            path_params={'nuanceIntegrationId': nuance_integration_id, 'botId': bot_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_stt_engines(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SttEngineEntityListing:
        """Get a list of STT engines enabled for org

        GET /api/v2/integrations/speech/stt/engines
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-stt-engines
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/stt/engines',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_stt_engine(
        self,
        *,
        engine_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SttEngineEntity:
        """Get details about a STT engine

        GET /api/v2/integrations/speech/stt/engines/{engineId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-stt-engines--engineId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/stt/engines/{engineId}',
            path_params={'engineId': engine_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_tts_engines(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TtsEngineEntityListing:
        """Get a list of TTS engines enabled for org

        GET /api/v2/integrations/speech/tts/engines
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, includeVoices, name, language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-engines
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/tts/engines',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_tts_engine(
        self,
        *,
        engine_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TtsEngineEntity:
        """Get details about a TTS engine

        GET /api/v2/integrations/speech/tts/engines/{engineId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: includeVoices
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-engines--engineId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/tts/engines/{engineId}',
            path_params={'engineId': engine_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_tts_engine_voices(
        self,
        *,
        engine_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TtsVoiceEntityListing:
        """Get a list of voices for a TTS engine

        GET /api/v2/integrations/speech/tts/engines/{engineId}/voices
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-engines--engineId--voices
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/tts/engines/{engineId}/voices',
            path_params={'engineId': engine_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_tts_engine_voice(
        self,
        *,
        engine_id: str,
        voice_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TtsVoiceEntity:
        """Get details about a specific voice for a TTS engine

        GET /api/v2/integrations/speech/tts/engines/{engineId}/voices/{voiceId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-engines--engineId--voices--voiceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/tts/engines/{engineId}/voices/{voiceId}',
            path_params={'engineId': engine_id, 'voiceId': voice_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_speech_tts_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TtsSettings:
        """Get TTS settings for an org

        GET /api/v2/integrations/speech/tts/settings
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/tts/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_integrations_speech_tts_settings(
        self,
        *,
        body: _schemas.TtsSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TtsSettings:
        """Update TTS settings for an org

        PUT /api/v2/integrations/speech/tts/settings
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-speech-tts-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/integrations/speech/tts/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_types(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntegrationTypeEntityListing:
        """List integration types

        GET /api/v2/integrations/types
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-types
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/types',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_type(
        self,
        *,
        type_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntegrationType:
        """Get integration type.

        GET /api/v2/integrations/types/{typeId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-types--typeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/types/{typeId}',
            path_params={'typeId': type_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_type_configschema(
        self,
        *,
        type_id: str,
        config_type: _t.Literal['properties', 'advanced'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSchemaDocument:
        """Get properties config schema for an integration type.

        GET /api/v2/integrations/types/{typeId}/configschemas/{configType}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-types--typeId--configschemas--configType-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/types/{typeId}/configschemas/{configType}',
            path_params={'typeId': type_id, 'configType': config_type},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_unifiedcommunications_clientapps(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnifiedCommunicationsIntegrationListing:
        """List UC integration client application configurations.

        GET /api/v2/integrations/unifiedcommunications/clientapps
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integration:unifiedCommunications:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-unifiedcommunications-clientapps
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/unifiedcommunications/clientapps',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_unifiedcommunications_clientapp(
        self,
        *,
        uc_integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnifiedCommunicationsIntegration:
        """UC integration client application configuration.

        GET /api/v2/integrations/unifiedcommunications/clientapps/{ucIntegrationId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integration:unifiedCommunications:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-unifiedcommunications-clientapps--ucIntegrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/unifiedcommunications/clientapps/{ucIntegrationId}',
            path_params={'ucIntegrationId': uc_integration_id},
            headers=headers,
            timeout=timeout,
        )

    def put_integrations_unifiedcommunication_thirdpartypresences(
        self,
        *,
        uc_integration_id: str,
        body: list[_schemas.UCThirdPartyPresence] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Bulk integration presence ingestion

        PUT /api/v2/integrations/unifiedcommunications/{ucIntegrationId}/thirdpartypresences
        OAuth Scopes: presence
        Permissions (ANY): integration:presence:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-unifiedcommunications--ucIntegrationId--thirdpartypresences
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/integrations/unifiedcommunications/{ucIntegrationId}/thirdpartypresences',
            path_params={'ucIntegrationId': uc_integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integrations_userapps(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAppEntityListing:
        """List permitted user app integrations for the logged in user

        GET /api/v2/integrations/userapps
        OAuth Scopes: integrations, integrations:readonly
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, appHost
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-userapps
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/userapps',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_integrations_webhook_events(
        self,
        *,
        token_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebhookInvocationResponse:
        """Invoke Webhook

        POST /api/v2/integrations/webhooks/{tokenId}/events
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-webhooks--tokenId--events
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/webhooks/{tokenId}/events',
            path_params={'tokenId': token_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_integration(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Integration:
        """Get integration.

        GET /api/v2/integrations/{integrationId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_integration(
        self,
        *,
        integration_id: str,
        body: _schemas.Integration | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Integration:
        """Update an integration.

        PATCH /api/v2/integrations/{integrationId}
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:edit
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-integrations--integrationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/integrations/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_integration(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Integration:
        """Delete integration.

        DELETE /api/v2/integrations/{integrationId}
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-integrations--integrationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/integrations/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_integration_config_current(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntegrationConfiguration:
        """Get integration configuration.

        GET /api/v2/integrations/{integrationId}/config/current
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations--integrationId--config-current
        """
        return self._http.request(
            method='GET',
            path='/api/v2/integrations/{integrationId}/config/current',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def put_integration_config_current(
        self,
        *,
        integration_id: str,
        body: _schemas.IntegrationConfiguration | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntegrationConfiguration:
        """Update integration configuration.

        PUT /api/v2/integrations/{integrationId}/config/current
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations--integrationId--config-current
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/integrations/{integrationId}/config/current',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncIntegrationsApi:
    """Asynchronous Integrations API (86 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_integrations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntegrationEntityListing:
        """List integrations

        GET /api/v2/integrations
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, ids, integrationType, reportedState, credentialId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations',
            query=query,
            query_collection_formats={'expand': 'multi', 'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations(
        self,
        *,
        body: _schemas.CreateIntegrationRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Integration:
        """Create an integration.

        POST /api/v2/integrations
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_actions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionEntityListing:
        """Retrieves all actions associated with filters passed in via query param.

        GET /api/v2/integrations/actions
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: pageSize, pageNumber, nextPage, previousPage, sortBy, sortOrder, category, name, ids, secure, includeAuthActions, includeConfig
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_actions(
        self,
        *,
        body: _schemas.PostActionInput | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Create a new Action. Not supported for 'Function Integration' actions. Function integrations must be created as drafts to allow managing of uploading required ZIP function package before they may be used as a published action.

        POST /api/v2/integrations/actions
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/actions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_actions_categories(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoryEntityListing:
        """Retrieves all categories of available Actions

        GET /api/v2/integrations/actions/categories
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: pageSize, pageNumber, nextPage, previousPage, sortBy, sortOrder, secure
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-categories
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/categories',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_actions_certificates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionCertificateListing:
        """Retrieves the available mTLS client certificates in use. This endpoint will return inconsistent results while a certificate rotation is in progress.

        GET /api/v2/integrations/actions/certificates
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:actionCertificate:view
        Query params: status, type
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-certificates
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/certificates',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_actions_certificates_truststore(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustedCertificates:
        """Retrieves basic info about trusted root CA certificates

        GET /api/v2/integrations/actions/certificates/truststore
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:actionCertificate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-certificates-truststore
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/certificates/truststore',
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_actions_drafts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionEntityListing:
        """Retrieves all action drafts associated with the filters passed in via query param.

        GET /api/v2/integrations/actions/drafts
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: pageSize, pageNumber, nextPage, previousPage, sortBy, sortOrder, category, name, ids, secure, includeAuthActions, includeConfig
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-drafts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/drafts',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_actions_drafts(
        self,
        *,
        body: _schemas.PostActionInput | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Create a new Draft

        POST /api/v2/integrations/actions/drafts
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions-drafts
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/drafts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_actions_functions_runtimes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.FunctionRuntime]:
        """Get action function settings for Action

        GET /api/v2/integrations/actions/functions/runtimes
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:actionFunction:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions-functions-runtimes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/functions/runtimes',
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_action(
        self,
        *,
        action_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Retrieves a single Action matching id.

        GET /api/v2/integrations/actions/{actionId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: expand, flatten, includeConfig
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}',
            path_params={'actionId': action_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_integrations_action(
        self,
        *,
        action_id: str,
        body: _schemas.UpdateActionInput | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Patch an Action

        PATCH /api/v2/integrations/actions/{actionId}
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-integrations-actions--actionId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/integrations/actions/{actionId}',
            path_params={'actionId': action_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_integrations_action(
        self,
        *,
        action_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an Action

        DELETE /api/v2/integrations/actions/{actionId}
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-integrations-actions--actionId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/integrations/actions/{actionId}',
            path_params={'actionId': action_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_action_draft(
        self,
        *,
        action_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Retrieve a Draft

        GET /api/v2/integrations/actions/{actionId}/draft
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: expand, flatten, includeConfig
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/draft',
            path_params={'actionId': action_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_action_draft(
        self,
        *,
        action_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Create a new Draft from existing Action

        POST /api/v2/integrations/actions/{actionId}/draft
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/draft',
            path_params={'actionId': action_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_integrations_action_draft(
        self,
        *,
        action_id: str,
        body: _schemas.UpdateDraftInput | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Update an existing Draft

        PATCH /api/v2/integrations/actions/{actionId}/draft
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-integrations-actions--actionId--draft
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/integrations/actions/{actionId}/draft',
            path_params={'actionId': action_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_integrations_action_draft(
        self,
        *,
        action_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Draft

        DELETE /api/v2/integrations/actions/{actionId}/draft
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-integrations-actions--actionId--draft
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/integrations/actions/{actionId}/draft',
            path_params={'actionId': action_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_action_draft_function(
        self,
        *,
        action_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FunctionConfig:
        """Get draft function settings for Action

        GET /api/v2/integrations/actions/{actionId}/draft/function
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:actionFunction:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft-function
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/draft/function',
            path_params={'actionId': action_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_integrations_action_draft_function(
        self,
        *,
        action_id: str,
        body: _schemas.Function | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FunctionConfig:
        """Update draft function settings.

        PUT /api/v2/integrations/actions/{actionId}/draft/function
        OAuth Scopes: integrations
        Permissions (ANY): integrations:actionFunction:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-actions--actionId--draft-function
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/integrations/actions/{actionId}/draft/function',
            path_params={'actionId': action_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_action_draft_function_upload(
        self,
        *,
        action_id: str,
        body: _schemas.FunctionUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FunctionUploadResponse:
        """Create upload presigned URL for draft function package file.

        POST /api/v2/integrations/actions/{actionId}/draft/function/upload
        OAuth Scopes: upload
        Permissions (ANY): integrations:actionFunction:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft-function-upload
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/draft/function/upload',
            path_params={'actionId': action_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_action_draft_publish(
        self,
        *,
        action_id: str,
        body: _schemas.PublishDraftInput | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Action:
        """Publish a Draft and make it the active Action configuration

        POST /api/v2/integrations/actions/{actionId}/draft/publish
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft-publish
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/draft/publish',
            path_params={'actionId': action_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_action_draft_schema(
        self,
        *,
        action_id: str,
        file_name: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSchemaDocument:
        """Retrieve schema for a Draft based on filename.

        GET /api/v2/integrations/actions/{actionId}/draft/schemas/{fileName}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: flatten
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft-schemas--fileName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/draft/schemas/{fileName}',
            path_params={'actionId': action_id, 'fileName': file_name},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_action_draft_template(
        self,
        *,
        action_id: str,
        file_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Retrieve templates for a Draft based on filename.

        GET /api/v2/integrations/actions/{actionId}/draft/templates/{fileName}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft-templates--fileName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/draft/templates/{fileName}',
            path_params={'actionId': action_id, 'fileName': file_name},
            accept='text/plain',
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_action_draft_test(
        self,
        *,
        action_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestExecutionResult:
        """Test the execution of a draft. Responses will show execution steps broken out with intermediate results to help in debugging.

        POST /api/v2/integrations/actions/{actionId}/draft/test
        OAuth Scopes: integrations
        Permissions (ANY): integrations:action:execute
        Query params: flatten
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft-test
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/draft/test',
            path_params={'actionId': action_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_action_draft_validation(
        self,
        *,
        action_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DraftValidationResult:
        """Validate current Draft configuration.

        GET /api/v2/integrations/actions/{actionId}/draft/validation
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:action:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--draft-validation
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/draft/validation',
            path_params={'actionId': action_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_action_execute(
        self,
        *,
        action_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, _t.Any]:
        """Execute Action and return response from 3rd party.  Responses will follow the schemas defined on the Action for success and error.

        POST /api/v2/integrations/actions/{actionId}/execute
        OAuth Scopes: integrations
        Permissions (ANY): bridge:actions:execute, integrations:action:execute
        Query params: flatten
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--execute
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/execute',
            path_params={'actionId': action_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_action_function(
        self,
        *,
        action_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FunctionConfig:
        """Get published function settings for Action

        GET /api/v2/integrations/actions/{actionId}/function
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:actionFunction:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--function
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/function',
            path_params={'actionId': action_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_action_schema(
        self,
        *,
        action_id: str,
        file_name: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSchemaDocument:
        """Retrieve schema for an action based on filename.

        GET /api/v2/integrations/actions/{actionId}/schemas/{fileName}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Query params: flatten
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--schemas--fileName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/schemas/{fileName}',
            path_params={'actionId': action_id, 'fileName': file_name},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_action_template(
        self,
        *,
        action_id: str,
        file_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Retrieve text of templates for an action based on filename.

        GET /api/v2/integrations/actions/{actionId}/templates/{fileName}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): bridge:actions:view, integrations:action:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-actions--actionId--templates--fileName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/actions/{actionId}/templates/{fileName}',
            path_params={'actionId': action_id, 'fileName': file_name},
            accept='text/plain',
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_action_test(
        self,
        *,
        action_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestExecutionResult:
        """Test the execution of an action. Responses will show execution steps broken out with intermediate results to help in debugging.

        POST /api/v2/integrations/actions/{actionId}/test
        OAuth Scopes: integrations
        Permissions (ANY): bridge:actions:execute, integrations:action:execute
        Query params: flatten
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--test
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/test',
            path_params={'actionId': action_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_botconnector_integration_id_bots(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotList:
        """Get a list of botConnector bots for this integration

        GET /api/v2/integrations/botconnector/{integrationId}/bots
        OAuth Scopes: textbots, textbots:readonly
        Permissions (ANY): integration:botconnector:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-botconnector--integrationId--bots
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/botconnector/{integrationId}/bots',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_integrations_botconnector_integration_id_bots(
        self,
        *,
        integration_id: str,
        body: _schemas.BotList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set a list of botConnector bots plus versions for this integration

        PUT /api/v2/integrations/botconnector/{integrationId}/bots
        OAuth Scopes: textbots
        Permissions (ANY): integration:botconnector:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-botconnector--integrationId--bots
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/integrations/botconnector/{integrationId}/bots',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_botconnector_integration_id_bots_summaries(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotConnectorBotSummaryEntityListing:
        """Get a summary list of botConnector bots for this integration

        GET /api/v2/integrations/botconnector/{integrationId}/bots/summaries
        OAuth Scopes: textbots, textbots:readonly
        Permissions (ANY): integration:botconnector:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-botconnector--integrationId--bots-summaries
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/botconnector/{integrationId}/bots/summaries',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_botconnector_integration_id_bot(
        self,
        *,
        integration_id: str,
        bot_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotConnectorBot:
        """Get a specific botConnector bot, plus versions, for this integration

        GET /api/v2/integrations/botconnector/{integrationId}/bots/{botId}
        OAuth Scopes: textbots, textbots:readonly
        Permissions (ANY): integration:botconnector:view
        Query params: version
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-botconnector--integrationId--bots--botId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/botconnector/{integrationId}/bots/{botId}',
            path_params={'integrationId': integration_id, 'botId': bot_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_botconnector_integration_id_bot_versions(
        self,
        *,
        integration_id: str,
        bot_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotConnectorBotVersionSummaryEntityListing:
        """Get a list of bot versions for a bot

        GET /api/v2/integrations/botconnector/{integrationId}/bots/{botId}/versions
        OAuth Scopes: textbots, textbots:readonly
        Permissions (ANY): integration:botconnector:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-botconnector--integrationId--bots--botId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/botconnector/{integrationId}/bots/{botId}/versions',
            path_params={'integrationId': integration_id, 'botId': bot_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_clientapps(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClientAppEntityListing:
        """List permitted client app integrations for the logged in user

        GET /api/v2/integrations/clientapps
        OAuth Scopes: integrations, integrations:readonly
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-clientapps
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/clientapps',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_credentials(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CredentialInfoListing:
        """List multiple sets of credentials

        GET /api/v2/integrations/credentials
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-credentials
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/credentials',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_credentials(
        self,
        *,
        body: _schemas.Credential | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CredentialInfo:
        """Create a set of credentials

        POST /api/v2/integrations/credentials
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-credentials
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/credentials',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_credentials_listing(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CredentialInfoCursorListing:
        """List multiple sets of credentials using cursor-based paging

        GET /api/v2/integrations/credentials/listing
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-credentials-listing
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/credentials/listing',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_credentials_types(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.CredentialType]:
        """List all credential types

        GET /api/v2/integrations/credentials/types
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-credentials-types
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/credentials/types',
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_credential(
        self,
        *,
        credential_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Credential:
        """Get a single credential with sensitive fields redacted

        GET /api/v2/integrations/credentials/{credentialId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-credentials--credentialId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/credentials/{credentialId}',
            path_params={'credentialId': credential_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_integrations_credential(
        self,
        *,
        credential_id: str,
        body: _schemas.Credential | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CredentialInfo:
        """Update a set of credentials

        PUT /api/v2/integrations/credentials/{credentialId}
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-credentials--credentialId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/integrations/credentials/{credentialId}',
            path_params={'credentialId': credential_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_integrations_credential(
        self,
        *,
        credential_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a set of credentials

        DELETE /api/v2/integrations/credentials/{credentialId}
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-integrations-credentials--credentialId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/integrations/credentials/{credentialId}',
            path_params={'credentialId': credential_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_audioconnector(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AudioConnectorIntegrationEntityListing:
        """Get a list of Audio Connector integrations

        GET /api/v2/integrations/speech/audioconnector
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-audioconnector
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/audioconnector',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_audioconnector_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AudioConnectorIntegration:
        """Get an Audio Connector integration

        GET /api/v2/integrations/speech/audioconnector/{integrationId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-audioconnector--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/audioconnector/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_dialogflow_agents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialogflowAgentSummaryEntityListing:
        """Get a list of Dialogflow agents in the customers' Google accounts

        GET /api/v2/integrations/speech/dialogflow/agents
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-dialogflow-agents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/dialogflow/agents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_dialogflow_agent(
        self,
        *,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialogflowAgent:
        """Get details about a Dialogflow agent

        GET /api/v2/integrations/speech/dialogflow/agents/{agentId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-dialogflow-agents--agentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/dialogflow/agents/{agentId}',
            path_params={'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_dialogflowcx_agents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialogflowCXAgentSummaryEntityListing:
        """Get a list of Dialogflow CX agents in the customers' Google accounts

        GET /api/v2/integrations/speech/dialogflowcx/agents
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-dialogflowcx-agents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/dialogflowcx/agents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_dialogflowcx_agent(
        self,
        *,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialogflowCXAgent:
        """Get details about a Dialogflow CX agent

        GET /api/v2/integrations/speech/dialogflowcx/agents/{agentId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-dialogflowcx-agents--agentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/dialogflowcx/agents/{agentId}',
            path_params={'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_lex_bot_alias(
        self,
        *,
        alias_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LexBotAlias:
        """Get details about a Lex bot alias

        GET /api/v2/integrations/speech/lex/bot/alias/{aliasId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lex-bot-alias--aliasId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/lex/bot/alias/{aliasId}',
            path_params={'aliasId': alias_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_lex_bot_bot_id_aliases(
        self,
        *,
        bot_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LexBotAliasEntityListing:
        """Get a list of aliases for a bot in the customer's AWS accounts

        GET /api/v2/integrations/speech/lex/bot/{botId}/aliases
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, status, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lex-bot--botId--aliases
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/lex/bot/{botId}/aliases',
            path_params={'botId': bot_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_lex_bots(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LexBotEntityListing:
        """Get a list of Lex bots in the customers' AWS accounts

        GET /api/v2/integrations/speech/lex/bots
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lex-bots
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/lex/bots',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_lexv2_bot_alias(
        self,
        *,
        alias_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LexV2BotAlias:
        """Get details about a Lex V2 bot alias

        GET /api/v2/integrations/speech/lexv2/bot/alias/{aliasId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lexv2-bot-alias--aliasId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/lexv2/bot/alias/{aliasId}',
            path_params={'aliasId': alias_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_lexv2_bot_bot_id_aliases(
        self,
        *,
        bot_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LexV2BotAliasEntityListing:
        """Get a list of aliases for a Lex V2 bot

        GET /api/v2/integrations/speech/lexv2/bot/{botId}/aliases
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, status, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lexv2-bot--botId--aliases
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/lexv2/bot/{botId}/aliases',
            path_params={'botId': bot_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_lexv2_bots(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LexV2BotEntityListing:
        """Get a list of Lex V2 bots

        GET /api/v2/integrations/speech/lexv2/bots
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-lexv2-bots
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/lexv2/bots',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_nuance_nuance_integration_id_bots(
        self,
        *,
        nuance_integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NuanceBotEntityListing:
        """Get a list of Nuance bots available in the specified Integration

        GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, onlyRegisteredBots
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots',
            path_params={'nuanceIntegrationId': nuance_integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_speech_nuance_nuance_integration_id_bots_jobs(
        self,
        *,
        nuance_integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncJob:
        """Get a list of Nuance bots in the specified Integration asynchronously

        POST /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, onlyRegisteredBots
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs',
            path_params={'nuanceIntegrationId': nuance_integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_nuance_nuance_integration_id_bots_job(
        self,
        *,
        nuance_integration_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncJob:
        """Get the status of an asynchronous Nuance bots GET job

        GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs/{jobId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs/{jobId}',
            path_params={'nuanceIntegrationId': nuance_integration_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_nuance_nuance_integration_id_bots_job_results(
        self,
        *,
        nuance_integration_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NuanceBotEntityListing:
        """Get the result of an asynchronous Nuance bots GET job

        GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs/{jobId}/results
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/jobs/{jobId}/results',
            path_params={'nuanceIntegrationId': nuance_integration_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_integrations_speech_nuance_nuance_integration_id_bots_launch_settings(
        self,
        *,
        nuance_integration_id: str,
        body: _schemas.NuanceBotLaunchSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the Nuance bot list for the specific bots made available to Genesys Cloud in the specified Integration

        PUT /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/launch/settings
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-launch-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/launch/settings',
            path_params={'nuanceIntegrationId': nuance_integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_speech_nuance_nuance_integration_id_bots_launch_validate(
        self,
        *,
        nuance_integration_id: str,
        body: _schemas.BotExecutionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Try out a single credential for a Nuance bot to know if the secret is correct

        POST /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/launch/validate
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots-launch-validate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/launch/validate',
            path_params={'nuanceIntegrationId': nuance_integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_nuance_nuance_integration_id_bot(
        self,
        *,
        nuance_integration_id: str,
        bot_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NuanceBot:
        """Get a Nuance bot in the specified Integration

        GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: expand, targetChannel
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots--botId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}',
            path_params={'nuanceIntegrationId': nuance_integration_id, 'botId': bot_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_speech_nuance_nuance_integration_id_bot_jobs(
        self,
        *,
        nuance_integration_id: str,
        bot_id: str,
        body: str | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncJob:
        """Get a Nuance bot in the specified Integration asynchronously

        POST /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots--botId--jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs',
            path_params={'nuanceIntegrationId': nuance_integration_id, 'botId': bot_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_nuance_nuance_integration_id_bot_job(
        self,
        *,
        nuance_integration_id: str,
        bot_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncJob:
        """Get the status of an asynchronous Nuance bot GET job

        GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs/{jobId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots--botId--jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs/{jobId}',
            path_params={'nuanceIntegrationId': nuance_integration_id, 'botId': bot_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_nuance_nuance_integration_id_bot_job_results(
        self,
        *,
        nuance_integration_id: str,
        bot_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NuanceBot:
        """Get the result of an asynchronous Nuance bot GET job

        GET /api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs/{jobId}/results
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-nuance--nuanceIntegrationId--bots--botId--jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/nuance/{nuanceIntegrationId}/bots/{botId}/jobs/{jobId}/results',
            path_params={'nuanceIntegrationId': nuance_integration_id, 'botId': bot_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_stt_engines(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SttEngineEntityListing:
        """Get a list of STT engines enabled for org

        GET /api/v2/integrations/speech/stt/engines
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-stt-engines
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/stt/engines',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_stt_engine(
        self,
        *,
        engine_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SttEngineEntity:
        """Get details about a STT engine

        GET /api/v2/integrations/speech/stt/engines/{engineId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-stt-engines--engineId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/stt/engines/{engineId}',
            path_params={'engineId': engine_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_tts_engines(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TtsEngineEntityListing:
        """Get a list of TTS engines enabled for org

        GET /api/v2/integrations/speech/tts/engines
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize, includeVoices, name, language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-engines
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/tts/engines',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_tts_engine(
        self,
        *,
        engine_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TtsEngineEntity:
        """Get details about a TTS engine

        GET /api/v2/integrations/speech/tts/engines/{engineId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: includeVoices
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-engines--engineId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/tts/engines/{engineId}',
            path_params={'engineId': engine_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_tts_engine_voices(
        self,
        *,
        engine_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TtsVoiceEntityListing:
        """Get a list of voices for a TTS engine

        GET /api/v2/integrations/speech/tts/engines/{engineId}/voices
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-engines--engineId--voices
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/tts/engines/{engineId}/voices',
            path_params={'engineId': engine_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_tts_engine_voice(
        self,
        *,
        engine_id: str,
        voice_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TtsVoiceEntity:
        """Get details about a specific voice for a TTS engine

        GET /api/v2/integrations/speech/tts/engines/{engineId}/voices/{voiceId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-engines--engineId--voices--voiceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/tts/engines/{engineId}/voices/{voiceId}',
            path_params={'engineId': engine_id, 'voiceId': voice_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_speech_tts_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TtsSettings:
        """Get TTS settings for an org

        GET /api/v2/integrations/speech/tts/settings
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-speech-tts-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/speech/tts/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_integrations_speech_tts_settings(
        self,
        *,
        body: _schemas.TtsSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TtsSettings:
        """Update TTS settings for an org

        PUT /api/v2/integrations/speech/tts/settings
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-speech-tts-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/integrations/speech/tts/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_types(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntegrationTypeEntityListing:
        """List integration types

        GET /api/v2/integrations/types
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-types
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/types',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_type(
        self,
        *,
        type_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntegrationType:
        """Get integration type.

        GET /api/v2/integrations/types/{typeId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-types--typeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/types/{typeId}',
            path_params={'typeId': type_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_type_configschema(
        self,
        *,
        type_id: str,
        config_type: _t.Literal['properties', 'advanced'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSchemaDocument:
        """Get properties config schema for an integration type.

        GET /api/v2/integrations/types/{typeId}/configschemas/{configType}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-types--typeId--configschemas--configType-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/types/{typeId}/configschemas/{configType}',
            path_params={'typeId': type_id, 'configType': config_type},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_unifiedcommunications_clientapps(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnifiedCommunicationsIntegrationListing:
        """List UC integration client application configurations.

        GET /api/v2/integrations/unifiedcommunications/clientapps
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integration:unifiedCommunications:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-unifiedcommunications-clientapps
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/unifiedcommunications/clientapps',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_unifiedcommunications_clientapp(
        self,
        *,
        uc_integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnifiedCommunicationsIntegration:
        """UC integration client application configuration.

        GET /api/v2/integrations/unifiedcommunications/clientapps/{ucIntegrationId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integration:unifiedCommunications:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-unifiedcommunications-clientapps--ucIntegrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/unifiedcommunications/clientapps/{ucIntegrationId}',
            path_params={'ucIntegrationId': uc_integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_integrations_unifiedcommunication_thirdpartypresences(
        self,
        *,
        uc_integration_id: str,
        body: list[_schemas.UCThirdPartyPresence] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Bulk integration presence ingestion

        PUT /api/v2/integrations/unifiedcommunications/{ucIntegrationId}/thirdpartypresences
        OAuth Scopes: presence
        Permissions (ANY): integration:presence:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations-unifiedcommunications--ucIntegrationId--thirdpartypresences
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/integrations/unifiedcommunications/{ucIntegrationId}/thirdpartypresences',
            path_params={'ucIntegrationId': uc_integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integrations_userapps(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAppEntityListing:
        """List permitted user app integrations for the logged in user

        GET /api/v2/integrations/userapps
        OAuth Scopes: integrations, integrations:readonly
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, appHost
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations-userapps
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/userapps',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_integrations_webhook_events(
        self,
        *,
        token_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebhookInvocationResponse:
        """Invoke Webhook

        POST /api/v2/integrations/webhooks/{tokenId}/events
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-webhooks--tokenId--events
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/webhooks/{tokenId}/events',
            path_params={'tokenId': token_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_integration(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Integration:
        """Get integration.

        GET /api/v2/integrations/{integrationId}
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_integration(
        self,
        *,
        integration_id: str,
        body: _schemas.Integration | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Integration:
        """Update an integration.

        PATCH /api/v2/integrations/{integrationId}
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:edit
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-integrations--integrationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/integrations/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_integration(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Integration:
        """Delete integration.

        DELETE /api/v2/integrations/{integrationId}
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-integrations--integrationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/integrations/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_integration_config_current(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntegrationConfiguration:
        """Get integration configuration.

        GET /api/v2/integrations/{integrationId}/config/current
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-integrations--integrationId--config-current
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/integrations/{integrationId}/config/current',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_integration_config_current(
        self,
        *,
        integration_id: str,
        body: _schemas.IntegrationConfiguration | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntegrationConfiguration:
        """Update integration configuration.

        PUT /api/v2/integrations/{integrationId}/config/current
        OAuth Scopes: integrations
        Permissions (ANY): integrations:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-integrations--integrationId--config-current
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/integrations/{integrationId}/config/current',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['IntegrationsApi', 'AsyncIntegrationsApi']
