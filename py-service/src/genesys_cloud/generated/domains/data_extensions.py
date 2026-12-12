"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Data Extensions (data-extensions) — 3 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class DataExtensionsApi:
    """Synchronous Data Extensions API (3 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_dataextensions_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the core types from which all schemas are built.

        GET /api/v2/dataextensions/coretypes
        OAuth Scopes: data-extensions
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataextensions-coretypes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/dataextensions/coretypes',
            headers=headers,
            timeout=timeout,
        )

    def get_dataextensions_coretype(
        self,
        *,
        coretype_name: _t.Literal['text', 'longtext', 'url', 'identifier', 'enum', 'date', 'datetime', 'integer', 'number', 'checkbox', 'tag'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get a specific named core type.

        GET /api/v2/dataextensions/coretypes/{coretypeName}
        OAuth Scopes: data-extensions
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataextensions-coretypes--coretypeName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/dataextensions/coretypes/{coretypeName}',
            path_params={'coretypeName': coretype_name},
            headers=headers,
            timeout=timeout,
        )

    def get_dataextensions_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/dataextensions/limits
        OAuth Scopes: data-extensions
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataextensions-limits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/dataextensions/limits',
            headers=headers,
            timeout=timeout,
        )

class AsyncDataExtensionsApi:
    """Asynchronous Data Extensions API (3 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_dataextensions_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the core types from which all schemas are built.

        GET /api/v2/dataextensions/coretypes
        OAuth Scopes: data-extensions
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataextensions-coretypes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/dataextensions/coretypes',
            headers=headers,
            timeout=timeout,
        )

    async def get_dataextensions_coretype(
        self,
        *,
        coretype_name: _t.Literal['text', 'longtext', 'url', 'identifier', 'enum', 'date', 'datetime', 'integer', 'number', 'checkbox', 'tag'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get a specific named core type.

        GET /api/v2/dataextensions/coretypes/{coretypeName}
        OAuth Scopes: data-extensions
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataextensions-coretypes--coretypeName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/dataextensions/coretypes/{coretypeName}',
            path_params={'coretypeName': coretype_name},
            headers=headers,
            timeout=timeout,
        )

    async def get_dataextensions_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/dataextensions/limits
        OAuth Scopes: data-extensions
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataextensions-limits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/dataextensions/limits',
            headers=headers,
            timeout=timeout,
        )

__all__ = ['DataExtensionsApi', 'AsyncDataExtensionsApi']
