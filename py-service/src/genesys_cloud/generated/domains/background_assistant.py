"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Background Assistant (background-assistant) — 1 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class BackgroundAssistantApi:
    """Synchronous Background Assistant API (1 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_screenrecording_token(
        self,
        *,
        body: _schemas.BackgroundAssistantUserAuthenticatedInfo | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SignedData:
        """Sign identifying information for screen recording

        POST /api/v2/screenrecording/token
        OAuth Scopes: authorization, authorization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-screenrecording-token
        """
        return self._http.request(
            method='POST',
            path='/api/v2/screenrecording/token',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncBackgroundAssistantApi:
    """Asynchronous Background Assistant API (1 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_screenrecording_token(
        self,
        *,
        body: _schemas.BackgroundAssistantUserAuthenticatedInfo | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SignedData:
        """Sign identifying information for screen recording

        POST /api/v2/screenrecording/token
        OAuth Scopes: authorization, authorization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-screenrecording-token
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/screenrecording/token',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['BackgroundAssistantApi', 'AsyncBackgroundAssistantApi']
