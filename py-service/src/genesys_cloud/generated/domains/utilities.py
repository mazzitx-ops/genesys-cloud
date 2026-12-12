"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Utilities (utilities) — 4 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class UtilitiesApi:
    """Synchronous Utilities API (4 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_certificate_details(
        self,
        *,
        body: _schemas.Certificate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ParsedCertificate:
        """Returns the information about an X509 PEM encoded certificate or certificate chain.

        POST /api/v2/certificate/details
        OAuth Scopes: user-basic-info
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-certificate-details
        """
        return self._http.request(
            method='POST',
            path='/api/v2/certificate/details',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_date(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServerDate:
        """Get the current system date/time

        GET /api/v2/date
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-date
        """
        return self._http.request(
            method='GET',
            path='/api/v2/date',
            headers=headers,
            timeout=timeout,
        )

    def get_ipranges(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IpAddressRangeListing:
        """Get public ip address ranges for Genesys Cloud

        GET /api/v2/ipranges
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-ipranges
        """
        return self._http.request(
            method='GET',
            path='/api/v2/ipranges',
            headers=headers,
            timeout=timeout,
        )

    def get_timezones(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeZoneEntityListing:
        """Get time zones list

        GET /api/v2/timezones
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-timezones
        """
        return self._http.request(
            method='GET',
            path='/api/v2/timezones',
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncUtilitiesApi:
    """Asynchronous Utilities API (4 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_certificate_details(
        self,
        *,
        body: _schemas.Certificate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ParsedCertificate:
        """Returns the information about an X509 PEM encoded certificate or certificate chain.

        POST /api/v2/certificate/details
        OAuth Scopes: user-basic-info
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-certificate-details
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/certificate/details',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_date(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServerDate:
        """Get the current system date/time

        GET /api/v2/date
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-date
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/date',
            headers=headers,
            timeout=timeout,
        )

    async def get_ipranges(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IpAddressRangeListing:
        """Get public ip address ranges for Genesys Cloud

        GET /api/v2/ipranges
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-ipranges
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/ipranges',
            headers=headers,
            timeout=timeout,
        )

    async def get_timezones(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeZoneEntityListing:
        """Get time zones list

        GET /api/v2/timezones
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-timezones
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/timezones',
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['UtilitiesApi', 'AsyncUtilitiesApi']
