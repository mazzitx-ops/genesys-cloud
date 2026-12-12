"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Scripts (scripts) — 15 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class ScriptsApi:
    """Synchronous Scripts API (15 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_scripts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScriptEntityListing:
        """Get the list of scripts

        GET /api/v2/scripts
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:view
        Query params: pageSize, pageNumber, expand, name, feature, flowId, sortBy, sortOrder, scriptDataVersion, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_scripts_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScriptEntityListing:
        """Get the metadata for a list of scripts

        GET /api/v2/scripts/divisionviews
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:search
        Query params: pageSize, pageNumber, expand, name, feature, flowId, sortBy, sortOrder, scriptDataVersion, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts/divisionviews',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_scripts_published(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScriptEntityListing:
        """Get the published scripts.

        GET /api/v2/scripts/published
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:view
        Query params: pageSize, pageNumber, expand, name, feature, flowId, scriptDataVersion, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts/published',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_scripts_published(
        self,
        *,
        body: _schemas.PublishScriptRequestData | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Script:
        """Publish a script.

        POST /api/v2/scripts/published
        OAuth Scopes: scripts
        Permissions (ANY): scripter:publishedScript:add
        Query params: scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-scripts-published
        """
        return self._http.request(
            method='POST',
            path='/api/v2/scripts/published',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_scripts_published_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScriptEntityListing:
        """Get the published scripts metadata.

        GET /api/v2/scripts/published/divisionviews
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:search
        Query params: pageSize, pageNumber, expand, name, feature, flowId, scriptDataVersion, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts/published/divisionviews',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_scripts_published_divisionview_variables(
        self,
        *,
        script_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, _t.Any]:
        """Get the published variables

        GET /api/v2/scripts/published/divisionviews/{scriptId}/variables
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:search
        Query params: input, output, type, scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published-divisionviews--scriptId--variables
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts/published/divisionviews/{scriptId}/variables',
            path_params={'scriptId': script_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_scripts_published_script_id(
        self,
        *,
        script_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Script:
        """Get the published script.

        GET /api/v2/scripts/published/{scriptId}
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:view
        Query params: scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published--scriptId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts/published/{scriptId}',
            path_params={'scriptId': script_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_scripts_published_script_id_pages(
        self,
        *,
        script_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.Page]:
        """Get the list of published pages

        GET /api/v2/scripts/published/{scriptId}/pages
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:view
        Query params: scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published--scriptId--pages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts/published/{scriptId}/pages',
            path_params={'scriptId': script_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_scripts_published_script_id_page(
        self,
        *,
        script_id: str,
        page_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Page:
        """Get the published page.

        GET /api/v2/scripts/published/{scriptId}/pages/{pageId}
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:view
        Query params: scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published--scriptId--pages--pageId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts/published/{scriptId}/pages/{pageId}',
            path_params={'scriptId': script_id, 'pageId': page_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_scripts_published_script_id_variables(
        self,
        *,
        script_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, _t.Any]:
        """Get the published variables

        GET /api/v2/scripts/published/{scriptId}/variables
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:view
        Query params: input, output, type, scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published--scriptId--variables
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts/published/{scriptId}/variables',
            path_params={'scriptId': script_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_scripts_upload_status(
        self,
        *,
        upload_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportScriptStatusResponse:
        """Get the upload status of an imported script

        GET /api/v2/scripts/uploads/{uploadId}/status
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:view
        Query params: longPoll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-uploads--uploadId--status
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts/uploads/{uploadId}/status',
            path_params={'uploadId': upload_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_script(
        self,
        *,
        script_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Script:
        """Get a script

        GET /api/v2/scripts/{scriptId}
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts--scriptId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts/{scriptId}',
            path_params={'scriptId': script_id},
            headers=headers,
            timeout=timeout,
        )

    def post_script_export(
        self,
        *,
        script_id: str,
        body: _schemas.ExportScriptRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExportScriptResponse:
        """Export a script via download service.

        POST /api/v2/scripts/{scriptId}/export
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-scripts--scriptId--export
        """
        return self._http.request(
            method='POST',
            path='/api/v2/scripts/{scriptId}/export',
            path_params={'scriptId': script_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_script_pages(
        self,
        *,
        script_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.Page]:
        """Get the list of pages

        GET /api/v2/scripts/{scriptId}/pages
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:view
        Query params: scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts--scriptId--pages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts/{scriptId}/pages',
            path_params={'scriptId': script_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_script_page(
        self,
        *,
        script_id: str,
        page_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Page:
        """Get a page

        GET /api/v2/scripts/{scriptId}/pages/{pageId}
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:view
        Query params: scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts--scriptId--pages--pageId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scripts/{scriptId}/pages/{pageId}',
            path_params={'scriptId': script_id, 'pageId': page_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncScriptsApi:
    """Asynchronous Scripts API (15 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_scripts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScriptEntityListing:
        """Get the list of scripts

        GET /api/v2/scripts
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:view
        Query params: pageSize, pageNumber, expand, name, feature, flowId, sortBy, sortOrder, scriptDataVersion, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_scripts_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScriptEntityListing:
        """Get the metadata for a list of scripts

        GET /api/v2/scripts/divisionviews
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:search
        Query params: pageSize, pageNumber, expand, name, feature, flowId, sortBy, sortOrder, scriptDataVersion, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts/divisionviews',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_scripts_published(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScriptEntityListing:
        """Get the published scripts.

        GET /api/v2/scripts/published
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:view
        Query params: pageSize, pageNumber, expand, name, feature, flowId, scriptDataVersion, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts/published',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_scripts_published(
        self,
        *,
        body: _schemas.PublishScriptRequestData | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Script:
        """Publish a script.

        POST /api/v2/scripts/published
        OAuth Scopes: scripts
        Permissions (ANY): scripter:publishedScript:add
        Query params: scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-scripts-published
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/scripts/published',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_scripts_published_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScriptEntityListing:
        """Get the published scripts metadata.

        GET /api/v2/scripts/published/divisionviews
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:search
        Query params: pageSize, pageNumber, expand, name, feature, flowId, scriptDataVersion, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts/published/divisionviews',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_scripts_published_divisionview_variables(
        self,
        *,
        script_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, _t.Any]:
        """Get the published variables

        GET /api/v2/scripts/published/divisionviews/{scriptId}/variables
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:search
        Query params: input, output, type, scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published-divisionviews--scriptId--variables
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts/published/divisionviews/{scriptId}/variables',
            path_params={'scriptId': script_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_scripts_published_script_id(
        self,
        *,
        script_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Script:
        """Get the published script.

        GET /api/v2/scripts/published/{scriptId}
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:view
        Query params: scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published--scriptId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts/published/{scriptId}',
            path_params={'scriptId': script_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_scripts_published_script_id_pages(
        self,
        *,
        script_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.Page]:
        """Get the list of published pages

        GET /api/v2/scripts/published/{scriptId}/pages
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:view
        Query params: scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published--scriptId--pages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts/published/{scriptId}/pages',
            path_params={'scriptId': script_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_scripts_published_script_id_page(
        self,
        *,
        script_id: str,
        page_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Page:
        """Get the published page.

        GET /api/v2/scripts/published/{scriptId}/pages/{pageId}
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:view
        Query params: scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published--scriptId--pages--pageId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts/published/{scriptId}/pages/{pageId}',
            path_params={'scriptId': script_id, 'pageId': page_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_scripts_published_script_id_variables(
        self,
        *,
        script_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, _t.Any]:
        """Get the published variables

        GET /api/v2/scripts/published/{scriptId}/variables
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:publishedScript:view
        Query params: input, output, type, scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-published--scriptId--variables
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts/published/{scriptId}/variables',
            path_params={'scriptId': script_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_scripts_upload_status(
        self,
        *,
        upload_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportScriptStatusResponse:
        """Get the upload status of an imported script

        GET /api/v2/scripts/uploads/{uploadId}/status
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:view
        Query params: longPoll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts-uploads--uploadId--status
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts/uploads/{uploadId}/status',
            path_params={'uploadId': upload_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_script(
        self,
        *,
        script_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Script:
        """Get a script

        GET /api/v2/scripts/{scriptId}
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts--scriptId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts/{scriptId}',
            path_params={'scriptId': script_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_script_export(
        self,
        *,
        script_id: str,
        body: _schemas.ExportScriptRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExportScriptResponse:
        """Export a script via download service.

        POST /api/v2/scripts/{scriptId}/export
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-scripts--scriptId--export
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/scripts/{scriptId}/export',
            path_params={'scriptId': script_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_script_pages(
        self,
        *,
        script_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.Page]:
        """Get the list of pages

        GET /api/v2/scripts/{scriptId}/pages
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:view
        Query params: scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts--scriptId--pages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts/{scriptId}/pages',
            path_params={'scriptId': script_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_script_page(
        self,
        *,
        script_id: str,
        page_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Page:
        """Get a page

        GET /api/v2/scripts/{scriptId}/pages/{pageId}
        OAuth Scopes: scripts, scripts:readonly
        Permissions (ANY): scripter:script:view
        Query params: scriptDataVersion
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scripts--scriptId--pages--pageId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scripts/{scriptId}/pages/{pageId}',
            path_params={'scriptId': script_id, 'pageId': page_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['ScriptsApi', 'AsyncScriptsApi']
