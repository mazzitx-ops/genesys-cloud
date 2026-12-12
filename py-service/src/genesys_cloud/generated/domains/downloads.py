"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Downloads (downloads) — 1 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class DownloadsApi:
    """Synchronous Downloads API (1 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_download(
        self,
        *,
        download_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UrlResponse:
        """Issues a redirect to a signed secure download URL for specified download

        GET /api/v2/downloads/{downloadId}
        Query params: contentDisposition, issueRedirect, redirectToAuth
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-downloads--downloadId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/downloads/{downloadId}',
            path_params={'downloadId': download_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncDownloadsApi:
    """Asynchronous Downloads API (1 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_download(
        self,
        *,
        download_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UrlResponse:
        """Issues a redirect to a signed secure download URL for specified download

        GET /api/v2/downloads/{downloadId}
        Query params: contentDisposition, issueRedirect, redirectToAuth
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-downloads--downloadId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/downloads/{downloadId}',
            path_params={'downloadId': download_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['DownloadsApi', 'AsyncDownloadsApi']
