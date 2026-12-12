"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Web Deployments (web-deployments) — 21 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class WebDeploymentsApi:
    """Synchronous Web Deployments API (21 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_webdeployments_configurations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersionEntityListing:
        """View configuration drafts

        GET /api/v2/webdeployments/configurations
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:configuration:view
        Query params: pageSize, before, after, showOnlyPublished
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-configurations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/webdeployments/configurations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_webdeployments_configurations(
        self,
        *,
        body: _schemas.WebDeploymentConfigurationVersion | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersion:
        """Create a configuration draft

        POST /api/v2/webdeployments/configurations
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:configuration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-configurations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/webdeployments/configurations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_webdeployments_configuration(
        self,
        *,
        configuration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete all versions of a configuration

        DELETE /api/v2/webdeployments/configurations/{configurationId}
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:configuration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webdeployments-configurations--configurationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/webdeployments/configurations/{configurationId}',
            path_params={'configurationId': configuration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_webdeployments_configuration_versions(
        self,
        *,
        configuration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersionEntityListing:
        """Get the versions of a configuration

        GET /api/v2/webdeployments/configurations/{configurationId}/versions
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:configuration:view
        Query params: pageSize, before, after
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-configurations--configurationId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/webdeployments/configurations/{configurationId}/versions',
            path_params={'configurationId': configuration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_webdeployments_configuration_versions_draft(
        self,
        *,
        configuration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersion:
        """Get the configuration draft

        GET /api/v2/webdeployments/configurations/{configurationId}/versions/draft
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:configuration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-configurations--configurationId--versions-draft
        """
        return self._http.request(
            method='GET',
            path='/api/v2/webdeployments/configurations/{configurationId}/versions/draft',
            path_params={'configurationId': configuration_id},
            headers=headers,
            timeout=timeout,
        )

    def put_webdeployments_configuration_versions_draft(
        self,
        *,
        configuration_id: str,
        body: _schemas.WebDeploymentConfigurationVersion | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersion:
        """Update the configuration draft

        PUT /api/v2/webdeployments/configurations/{configurationId}/versions/draft
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:configuration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-webdeployments-configurations--configurationId--versions-draft
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/webdeployments/configurations/{configurationId}/versions/draft',
            path_params={'configurationId': configuration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_webdeployments_configuration_versions_draft_publish(
        self,
        *,
        configuration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersion:
        """Publish the configuration draft and create a new version

        POST /api/v2/webdeployments/configurations/{configurationId}/versions/draft/publish
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:configuration:add, webDeployments:configuration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-configurations--configurationId--versions-draft-publish
        """
        return self._http.request(
            method='POST',
            path='/api/v2/webdeployments/configurations/{configurationId}/versions/draft/publish',
            path_params={'configurationId': configuration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_webdeployments_configuration_version(
        self,
        *,
        configuration_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersion:
        """Get a configuration version

        GET /api/v2/webdeployments/configurations/{configurationId}/versions/{versionId}
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:configuration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-configurations--configurationId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/webdeployments/configurations/{configurationId}/versions/{versionId}',
            path_params={'configurationId': configuration_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def get_webdeployments_deployments(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExpandableWebDeploymentEntityListing:
        """Get deployments

        GET /api/v2/webdeployments/deployments
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:deployment:view
        Query params: pageSize, before, after, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments
        """
        return self._http.request(
            method='GET',
            path='/api/v2/webdeployments/deployments',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_webdeployments_deployments(
        self,
        *,
        body: _schemas.WebDeployment | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeployment:
        """Create a deployment

        POST /api/v2/webdeployments/deployments
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:deployment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-deployments
        """
        return self._http.request(
            method='POST',
            path='/api/v2/webdeployments/deployments',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_webdeployments_deployment(
        self,
        *,
        deployment_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeployment:
        """Get a deployment

        GET /api/v2/webdeployments/deployments/{deploymentId}
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:deployment:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments--deploymentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/webdeployments/deployments/{deploymentId}',
            path_params={'deploymentId': deployment_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_webdeployments_deployment(
        self,
        *,
        deployment_id: str,
        body: _schemas.WebDeployment | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeployment:
        """Update a deployment

        PUT /api/v2/webdeployments/deployments/{deploymentId}
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:deployment:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-webdeployments-deployments--deploymentId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/webdeployments/deployments/{deploymentId}',
            path_params={'deploymentId': deployment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_webdeployments_deployment(
        self,
        *,
        deployment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a deployment

        DELETE /api/v2/webdeployments/deployments/{deploymentId}
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:deployment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webdeployments-deployments--deploymentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/webdeployments/deployments/{deploymentId}',
            path_params={'deploymentId': deployment_id},
            headers=headers,
            timeout=timeout,
        )

    def get_webdeployments_deployment_cobrowse_session_id(
        self,
        *,
        deployment_id: str,
        session_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CobrowseWebMessagingSession:
        """Retrieves a cobrowse session

        GET /api/v2/webdeployments/deployments/{deploymentId}/cobrowse/{sessionId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments--deploymentId--cobrowse--sessionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/webdeployments/deployments/{deploymentId}/cobrowse/{sessionId}',
            path_params={'deploymentId': deployment_id, 'sessionId': session_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_webdeployments_deployment_cobrowse_session_id(
        self,
        *,
        deployment_id: str,
        session_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Deletes a cobrowse session

        DELETE /api/v2/webdeployments/deployments/{deploymentId}/cobrowse/{sessionId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webdeployments-deployments--deploymentId--cobrowse--sessionId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/webdeployments/deployments/{deploymentId}/cobrowse/{sessionId}',
            path_params={'deploymentId': deployment_id, 'sessionId': session_id},
            headers=headers,
            timeout=timeout,
        )

    def get_webdeployments_deployment_configurations(
        self,
        *,
        deployment_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentActiveConfigurationOnDeployment:
        """Get active configuration for a given deployment

        GET /api/v2/webdeployments/deployments/{deploymentId}/configurations
        OAuth Scopes: webdeployments, webdeployments:readonly
        Query params: type, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments--deploymentId--configurations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/webdeployments/deployments/{deploymentId}/configurations',
            path_params={'deploymentId': deployment_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_webdeployments_deployment_identityresolution(
        self,
        *,
        deployment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DeploymentIdentityResolutionConfig:
        """Get a deployment identity resolution setting.

        GET /api/v2/webdeployments/deployments/{deploymentId}/identityresolution
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:deployment:view, webDeployments:identityResolution:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments--deploymentId--identityresolution
        """
        return self._http.request(
            method='GET',
            path='/api/v2/webdeployments/deployments/{deploymentId}/identityresolution',
            path_params={'deploymentId': deployment_id},
            headers=headers,
            timeout=timeout,
        )

    def put_webdeployments_deployment_identityresolution(
        self,
        *,
        deployment_id: str,
        body: _schemas.DeploymentIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DeploymentIdentityResolutionConfig:
        """Update identity resolution settings for a deployment.

        PUT /api/v2/webdeployments/deployments/{deploymentId}/identityresolution
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:deployment:edit, webDeployments:identityResolution:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-webdeployments-deployments--deploymentId--identityresolution
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/webdeployments/deployments/{deploymentId}/identityresolution',
            path_params={'deploymentId': deployment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_webdeployments_token_oauthcodegrantjwtexchange(
        self,
        *,
        body: _schemas.WebDeploymentsOAuthExchangeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentsAuthorizationResponse:
        """Exchange an oAuth code (obtained using the Authorization Code Flow or Implicit flow) for a JWT that can be used by webdeployments.

        POST /api/v2/webdeployments/token/oauthcodegrantjwtexchange
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-token-oauthcodegrantjwtexchange
        """
        return self._http.request(
            method='POST',
            path='/api/v2/webdeployments/token/oauthcodegrantjwtexchange',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_webdeployments_token_refresh(
        self,
        *,
        body: _schemas.WebDeploymentsRefreshJWTRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SignedData:
        """Refresh a JWT.

        POST /api/v2/webdeployments/token/refresh
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-token-refresh
        """
        return self._http.request(
            method='POST',
            path='/api/v2/webdeployments/token/refresh',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_webdeployments_token_revoke(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Invalidate JWT

        DELETE /api/v2/webdeployments/token/revoke
        Header params: X-Journey-Session-Id, X-Journey-Session-Type
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webdeployments-token-revoke
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/webdeployments/token/revoke',
            headers=headers,
            timeout=timeout,
        )

class AsyncWebDeploymentsApi:
    """Asynchronous Web Deployments API (21 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_webdeployments_configurations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersionEntityListing:
        """View configuration drafts

        GET /api/v2/webdeployments/configurations
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:configuration:view
        Query params: pageSize, before, after, showOnlyPublished
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-configurations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/webdeployments/configurations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_webdeployments_configurations(
        self,
        *,
        body: _schemas.WebDeploymentConfigurationVersion | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersion:
        """Create a configuration draft

        POST /api/v2/webdeployments/configurations
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:configuration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-configurations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/webdeployments/configurations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_webdeployments_configuration(
        self,
        *,
        configuration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete all versions of a configuration

        DELETE /api/v2/webdeployments/configurations/{configurationId}
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:configuration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webdeployments-configurations--configurationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/webdeployments/configurations/{configurationId}',
            path_params={'configurationId': configuration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_webdeployments_configuration_versions(
        self,
        *,
        configuration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersionEntityListing:
        """Get the versions of a configuration

        GET /api/v2/webdeployments/configurations/{configurationId}/versions
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:configuration:view
        Query params: pageSize, before, after
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-configurations--configurationId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/webdeployments/configurations/{configurationId}/versions',
            path_params={'configurationId': configuration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_webdeployments_configuration_versions_draft(
        self,
        *,
        configuration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersion:
        """Get the configuration draft

        GET /api/v2/webdeployments/configurations/{configurationId}/versions/draft
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:configuration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-configurations--configurationId--versions-draft
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/webdeployments/configurations/{configurationId}/versions/draft',
            path_params={'configurationId': configuration_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_webdeployments_configuration_versions_draft(
        self,
        *,
        configuration_id: str,
        body: _schemas.WebDeploymentConfigurationVersion | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersion:
        """Update the configuration draft

        PUT /api/v2/webdeployments/configurations/{configurationId}/versions/draft
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:configuration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-webdeployments-configurations--configurationId--versions-draft
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/webdeployments/configurations/{configurationId}/versions/draft',
            path_params={'configurationId': configuration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_webdeployments_configuration_versions_draft_publish(
        self,
        *,
        configuration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersion:
        """Publish the configuration draft and create a new version

        POST /api/v2/webdeployments/configurations/{configurationId}/versions/draft/publish
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:configuration:add, webDeployments:configuration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-configurations--configurationId--versions-draft-publish
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/webdeployments/configurations/{configurationId}/versions/draft/publish',
            path_params={'configurationId': configuration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_webdeployments_configuration_version(
        self,
        *,
        configuration_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentConfigurationVersion:
        """Get a configuration version

        GET /api/v2/webdeployments/configurations/{configurationId}/versions/{versionId}
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:configuration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-configurations--configurationId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/webdeployments/configurations/{configurationId}/versions/{versionId}',
            path_params={'configurationId': configuration_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_webdeployments_deployments(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExpandableWebDeploymentEntityListing:
        """Get deployments

        GET /api/v2/webdeployments/deployments
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:deployment:view
        Query params: pageSize, before, after, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/webdeployments/deployments',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_webdeployments_deployments(
        self,
        *,
        body: _schemas.WebDeployment | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeployment:
        """Create a deployment

        POST /api/v2/webdeployments/deployments
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:deployment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-deployments
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/webdeployments/deployments',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_webdeployments_deployment(
        self,
        *,
        deployment_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeployment:
        """Get a deployment

        GET /api/v2/webdeployments/deployments/{deploymentId}
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:deployment:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments--deploymentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/webdeployments/deployments/{deploymentId}',
            path_params={'deploymentId': deployment_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_webdeployments_deployment(
        self,
        *,
        deployment_id: str,
        body: _schemas.WebDeployment | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeployment:
        """Update a deployment

        PUT /api/v2/webdeployments/deployments/{deploymentId}
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:deployment:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-webdeployments-deployments--deploymentId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/webdeployments/deployments/{deploymentId}',
            path_params={'deploymentId': deployment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_webdeployments_deployment(
        self,
        *,
        deployment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a deployment

        DELETE /api/v2/webdeployments/deployments/{deploymentId}
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:deployment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webdeployments-deployments--deploymentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/webdeployments/deployments/{deploymentId}',
            path_params={'deploymentId': deployment_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_webdeployments_deployment_cobrowse_session_id(
        self,
        *,
        deployment_id: str,
        session_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CobrowseWebMessagingSession:
        """Retrieves a cobrowse session

        GET /api/v2/webdeployments/deployments/{deploymentId}/cobrowse/{sessionId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments--deploymentId--cobrowse--sessionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/webdeployments/deployments/{deploymentId}/cobrowse/{sessionId}',
            path_params={'deploymentId': deployment_id, 'sessionId': session_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_webdeployments_deployment_cobrowse_session_id(
        self,
        *,
        deployment_id: str,
        session_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Deletes a cobrowse session

        DELETE /api/v2/webdeployments/deployments/{deploymentId}/cobrowse/{sessionId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webdeployments-deployments--deploymentId--cobrowse--sessionId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/webdeployments/deployments/{deploymentId}/cobrowse/{sessionId}',
            path_params={'deploymentId': deployment_id, 'sessionId': session_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_webdeployments_deployment_configurations(
        self,
        *,
        deployment_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentActiveConfigurationOnDeployment:
        """Get active configuration for a given deployment

        GET /api/v2/webdeployments/deployments/{deploymentId}/configurations
        OAuth Scopes: webdeployments, webdeployments:readonly
        Query params: type, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments--deploymentId--configurations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/webdeployments/deployments/{deploymentId}/configurations',
            path_params={'deploymentId': deployment_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_webdeployments_deployment_identityresolution(
        self,
        *,
        deployment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DeploymentIdentityResolutionConfig:
        """Get a deployment identity resolution setting.

        GET /api/v2/webdeployments/deployments/{deploymentId}/identityresolution
        OAuth Scopes: webdeployments, webdeployments:readonly
        Permissions (ALL): webDeployments:deployment:view, webDeployments:identityResolution:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-webdeployments-deployments--deploymentId--identityresolution
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/webdeployments/deployments/{deploymentId}/identityresolution',
            path_params={'deploymentId': deployment_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_webdeployments_deployment_identityresolution(
        self,
        *,
        deployment_id: str,
        body: _schemas.DeploymentIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DeploymentIdentityResolutionConfig:
        """Update identity resolution settings for a deployment.

        PUT /api/v2/webdeployments/deployments/{deploymentId}/identityresolution
        OAuth Scopes: webdeployments
        Permissions (ALL): webDeployments:deployment:edit, webDeployments:identityResolution:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-webdeployments-deployments--deploymentId--identityresolution
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/webdeployments/deployments/{deploymentId}/identityresolution',
            path_params={'deploymentId': deployment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_webdeployments_token_oauthcodegrantjwtexchange(
        self,
        *,
        body: _schemas.WebDeploymentsOAuthExchangeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebDeploymentsAuthorizationResponse:
        """Exchange an oAuth code (obtained using the Authorization Code Flow or Implicit flow) for a JWT that can be used by webdeployments.

        POST /api/v2/webdeployments/token/oauthcodegrantjwtexchange
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-token-oauthcodegrantjwtexchange
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/webdeployments/token/oauthcodegrantjwtexchange',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_webdeployments_token_refresh(
        self,
        *,
        body: _schemas.WebDeploymentsRefreshJWTRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SignedData:
        """Refresh a JWT.

        POST /api/v2/webdeployments/token/refresh
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-webdeployments-token-refresh
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/webdeployments/token/refresh',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_webdeployments_token_revoke(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Invalidate JWT

        DELETE /api/v2/webdeployments/token/revoke
        Header params: X-Journey-Session-Id, X-Journey-Session-Type
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-webdeployments-token-revoke
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/webdeployments/token/revoke',
            headers=headers,
            timeout=timeout,
        )

__all__ = ['WebDeploymentsApi', 'AsyncWebDeploymentsApi']
