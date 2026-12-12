"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Carrier Services (carrier-services) — 2 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class CarrierServicesApi:
    """Synchronous Carrier Services API (2 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_carrierservices_integrations_emergencylocations_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyLocation:
        """Get location for the logged in user

        GET /api/v2/carrierservices/integrations/emergencylocations/me
        Query params: phoneNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-carrierservices-integrations-emergencylocations-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/carrierservices/integrations/emergencylocations/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_carrierservices_integrations_emergencylocations_me(
        self,
        *,
        body: _schemas.EmergencyLocation | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyLocation:
        """Set current location for the logged in user

        POST /api/v2/carrierservices/integrations/emergencylocations/me
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-carrierservices-integrations-emergencylocations-me
        """
        return self._http.request(
            method='POST',
            path='/api/v2/carrierservices/integrations/emergencylocations/me',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncCarrierServicesApi:
    """Asynchronous Carrier Services API (2 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_carrierservices_integrations_emergencylocations_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyLocation:
        """Get location for the logged in user

        GET /api/v2/carrierservices/integrations/emergencylocations/me
        Query params: phoneNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-carrierservices-integrations-emergencylocations-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/carrierservices/integrations/emergencylocations/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_carrierservices_integrations_emergencylocations_me(
        self,
        *,
        body: _schemas.EmergencyLocation | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyLocation:
        """Set current location for the logged in user

        POST /api/v2/carrierservices/integrations/emergencylocations/me
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-carrierservices-integrations-emergencylocations-me
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/carrierservices/integrations/emergencylocations/me',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['CarrierServicesApi', 'AsyncCarrierServicesApi']
