"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Log Capture (log-capture) — 7 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class LogCaptureApi:
    """Synchronous Log Capture API (7 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_diagnostics_logcapture_browser_entries_download_jobs(
        self,
        *,
        body: _schemas.LogCaptureQueryRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogCaptureDownloadExecutionResponse:
        """Creates an async download execution

        POST /api/v2/diagnostics/logcapture/browser/entries/download/jobs
        OAuth Scopes: logcapture, logcapture:readonly
        Permissions (ANY): troubleshooting:logCapture:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-diagnostics-logcapture-browser-entries-download-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/diagnostics/logcapture/browser/entries/download/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_diagnostics_logcapture_browser_entries_download_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogCaptureDownloadExecutionResponse:
        """Gets status of async download execution

        GET /api/v2/diagnostics/logcapture/browser/entries/download/jobs/{jobId}
        OAuth Scopes: logcapture, logcapture:readonly
        Permissions (ALL): troubleshooting:logCapture:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-diagnostics-logcapture-browser-entries-download-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/diagnostics/logcapture/browser/entries/download/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_diagnostics_logcapture_browser_entries_query(
        self,
        *,
        body: _schemas.LogCaptureQueryRequest | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogCaptureQueryResponse:
        """Query collected log entries. It returns a limited amount of records, to get all records use download endpoint.

        POST /api/v2/diagnostics/logcapture/browser/entries/query
        OAuth Scopes: logcapture, logcapture:readonly
        Permissions (ANY): troubleshooting:logCapture:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-diagnostics-logcapture-browser-entries-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/diagnostics/logcapture/browser/entries/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_diagnostics_logcapture_browser_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogCaptureUserConfigurationListing:
        """Get all log capture enabled users for an org

        GET /api/v2/diagnostics/logcapture/browser/users
        OAuth Scopes: logcapture, logcapture:readonly
        Permissions (ANY): troubleshooting:logCapture:view
        Query params: includeExpired
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-diagnostics-logcapture-browser-users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/diagnostics/logcapture/browser/users',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_diagnostics_logcapture_browser_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogCaptureUserConfigurationResponse:
        """Get log capture configuration for the user

        GET /api/v2/diagnostics/logcapture/browser/users/{userId}
        OAuth Scopes: logcapture, logcapture:readonly
        Permissions (ANY): troubleshooting:logCapture:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-diagnostics-logcapture-browser-users--userId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/diagnostics/logcapture/browser/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def post_diagnostics_logcapture_browser_user(
        self,
        *,
        user_id: str,
        body: _schemas.LogCaptureUserConfiguration | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogCaptureUserConfiguration:
        """Enable log capture for a user or update expiration

        POST /api/v2/diagnostics/logcapture/browser/users/{userId}
        OAuth Scopes: logcapture
        Permissions (ANY): troubleshooting:logCapture:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-diagnostics-logcapture-browser-users--userId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/diagnostics/logcapture/browser/users/{userId}',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_diagnostics_logcapture_browser_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Disable browser log capture for the user

        DELETE /api/v2/diagnostics/logcapture/browser/users/{userId}
        OAuth Scopes: logcapture
        Permissions (ANY): troubleshooting:logCapture:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-diagnostics-logcapture-browser-users--userId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/diagnostics/logcapture/browser/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncLogCaptureApi:
    """Asynchronous Log Capture API (7 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_diagnostics_logcapture_browser_entries_download_jobs(
        self,
        *,
        body: _schemas.LogCaptureQueryRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogCaptureDownloadExecutionResponse:
        """Creates an async download execution

        POST /api/v2/diagnostics/logcapture/browser/entries/download/jobs
        OAuth Scopes: logcapture, logcapture:readonly
        Permissions (ANY): troubleshooting:logCapture:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-diagnostics-logcapture-browser-entries-download-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/diagnostics/logcapture/browser/entries/download/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_diagnostics_logcapture_browser_entries_download_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogCaptureDownloadExecutionResponse:
        """Gets status of async download execution

        GET /api/v2/diagnostics/logcapture/browser/entries/download/jobs/{jobId}
        OAuth Scopes: logcapture, logcapture:readonly
        Permissions (ALL): troubleshooting:logCapture:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-diagnostics-logcapture-browser-entries-download-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/diagnostics/logcapture/browser/entries/download/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_diagnostics_logcapture_browser_entries_query(
        self,
        *,
        body: _schemas.LogCaptureQueryRequest | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogCaptureQueryResponse:
        """Query collected log entries. It returns a limited amount of records, to get all records use download endpoint.

        POST /api/v2/diagnostics/logcapture/browser/entries/query
        OAuth Scopes: logcapture, logcapture:readonly
        Permissions (ANY): troubleshooting:logCapture:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-diagnostics-logcapture-browser-entries-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/diagnostics/logcapture/browser/entries/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_diagnostics_logcapture_browser_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogCaptureUserConfigurationListing:
        """Get all log capture enabled users for an org

        GET /api/v2/diagnostics/logcapture/browser/users
        OAuth Scopes: logcapture, logcapture:readonly
        Permissions (ANY): troubleshooting:logCapture:view
        Query params: includeExpired
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-diagnostics-logcapture-browser-users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/diagnostics/logcapture/browser/users',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_diagnostics_logcapture_browser_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogCaptureUserConfigurationResponse:
        """Get log capture configuration for the user

        GET /api/v2/diagnostics/logcapture/browser/users/{userId}
        OAuth Scopes: logcapture, logcapture:readonly
        Permissions (ANY): troubleshooting:logCapture:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-diagnostics-logcapture-browser-users--userId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/diagnostics/logcapture/browser/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_diagnostics_logcapture_browser_user(
        self,
        *,
        user_id: str,
        body: _schemas.LogCaptureUserConfiguration | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogCaptureUserConfiguration:
        """Enable log capture for a user or update expiration

        POST /api/v2/diagnostics/logcapture/browser/users/{userId}
        OAuth Scopes: logcapture
        Permissions (ANY): troubleshooting:logCapture:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-diagnostics-logcapture-browser-users--userId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/diagnostics/logcapture/browser/users/{userId}',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_diagnostics_logcapture_browser_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Disable browser log capture for the user

        DELETE /api/v2/diagnostics/logcapture/browser/users/{userId}
        OAuth Scopes: logcapture
        Permissions (ANY): troubleshooting:logCapture:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-diagnostics-logcapture-browser-users--userId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/diagnostics/logcapture/browser/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['LogCaptureApi', 'AsyncLogCaptureApi']
