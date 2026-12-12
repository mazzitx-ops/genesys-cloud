"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: General Data Protection Regulation (general-data-protection-regulation) — 4 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class GeneralDataProtectionRegulationApi:
    """Synchronous General Data Protection Regulation API (4 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_gdpr_requests(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GDPRRequestEntityListing:
        """Get all GDPR requests

        GET /api/v2/gdpr/requests
        OAuth Scopes: gdpr, gdpr:readonly
        Permissions (ANY): gdpr:request:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gdpr-requests
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gdpr/requests',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_gdpr_requests(
        self,
        *,
        body: _schemas.GDPRRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GDPRRequest:
        """Submit a new GDPR request

        POST /api/v2/gdpr/requests
        OAuth Scopes: gdpr
        Permissions (ANY): gdpr:request:add
        Query params: deleteConfirmed
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gdpr-requests
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gdpr/requests',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_gdpr_request(
        self,
        *,
        request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GDPRRequest:
        """Get an existing GDPR request

        GET /api/v2/gdpr/requests/{requestId}
        OAuth Scopes: gdpr, gdpr:readonly
        Permissions (ANY): gdpr:request:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gdpr-requests--requestId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gdpr/requests/{requestId}',
            path_params={'requestId': request_id},
            headers=headers,
            timeout=timeout,
        )

    def get_gdpr_subjects(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GDPRSubjectEntityListing:
        """Get GDPR subjects

        GET /api/v2/gdpr/subjects
        OAuth Scopes: gdpr, gdpr:readonly
        Permissions (ANY): gdpr:subject:view
        Query params: searchType, searchValue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gdpr-subjects
        """
        return self._http.request(
            method='GET',
            path='/api/v2/gdpr/subjects',
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncGeneralDataProtectionRegulationApi:
    """Asynchronous General Data Protection Regulation API (4 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_gdpr_requests(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GDPRRequestEntityListing:
        """Get all GDPR requests

        GET /api/v2/gdpr/requests
        OAuth Scopes: gdpr, gdpr:readonly
        Permissions (ANY): gdpr:request:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gdpr-requests
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gdpr/requests',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_gdpr_requests(
        self,
        *,
        body: _schemas.GDPRRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GDPRRequest:
        """Submit a new GDPR request

        POST /api/v2/gdpr/requests
        OAuth Scopes: gdpr
        Permissions (ANY): gdpr:request:add
        Query params: deleteConfirmed
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gdpr-requests
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gdpr/requests',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_gdpr_request(
        self,
        *,
        request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GDPRRequest:
        """Get an existing GDPR request

        GET /api/v2/gdpr/requests/{requestId}
        OAuth Scopes: gdpr, gdpr:readonly
        Permissions (ANY): gdpr:request:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gdpr-requests--requestId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gdpr/requests/{requestId}',
            path_params={'requestId': request_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_gdpr_subjects(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GDPRSubjectEntityListing:
        """Get GDPR subjects

        GET /api/v2/gdpr/subjects
        OAuth Scopes: gdpr, gdpr:readonly
        Permissions (ANY): gdpr:subject:view
        Query params: searchType, searchValue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-gdpr-subjects
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/gdpr/subjects',
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['GeneralDataProtectionRegulationApi', 'AsyncGeneralDataProtectionRegulationApi']
