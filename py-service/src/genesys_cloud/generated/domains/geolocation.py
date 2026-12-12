"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Geolocation (geolocation) — 4 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class GeolocationApi:
    """Synchronous Geolocation API (4 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_geolocations_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GeolocationSettings:
        """Get a organization's GeolocationSettings

        GET /api/v2/geolocations/settings
        OAuth Scopes: geolocation, geolocation:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-geolocations-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/geolocations/settings',
            headers=headers,
            timeout=timeout,
        )

    def patch_geolocations_settings(
        self,
        *,
        body: _schemas.GeolocationSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GeolocationSettings:
        """Patch a organization's GeolocationSettings

        PATCH /api/v2/geolocations/settings
        OAuth Scopes: geolocation
        Permissions (ANY): geolocation:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-geolocations-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/geolocations/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_user_geolocation(
        self,
        *,
        user_id: str,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Geolocation:
        """Get a user's Geolocation

        GET /api/v2/users/{userId}/geolocations/{clientId}
        OAuth Scopes: geolocation, geolocation:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--geolocations--clientId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/geolocations/{clientId}',
            path_params={'userId': user_id, 'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_user_geolocation(
        self,
        *,
        user_id: str,
        client_id: str,
        body: _schemas.Geolocation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Geolocation:
        """Patch a user's Geolocation

        PATCH /api/v2/users/{userId}/geolocations/{clientId}
        OAuth Scopes: geolocation
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--geolocations--clientId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/geolocations/{clientId}',
            path_params={'userId': user_id, 'clientId': client_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncGeolocationApi:
    """Asynchronous Geolocation API (4 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_geolocations_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GeolocationSettings:
        """Get a organization's GeolocationSettings

        GET /api/v2/geolocations/settings
        OAuth Scopes: geolocation, geolocation:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-geolocations-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/geolocations/settings',
            headers=headers,
            timeout=timeout,
        )

    async def patch_geolocations_settings(
        self,
        *,
        body: _schemas.GeolocationSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GeolocationSettings:
        """Patch a organization's GeolocationSettings

        PATCH /api/v2/geolocations/settings
        OAuth Scopes: geolocation
        Permissions (ANY): geolocation:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-geolocations-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/geolocations/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_user_geolocation(
        self,
        *,
        user_id: str,
        client_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Geolocation:
        """Get a user's Geolocation

        GET /api/v2/users/{userId}/geolocations/{clientId}
        OAuth Scopes: geolocation, geolocation:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--userId--geolocations--clientId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{userId}/geolocations/{clientId}',
            path_params={'userId': user_id, 'clientId': client_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_user_geolocation(
        self,
        *,
        user_id: str,
        client_id: str,
        body: _schemas.Geolocation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Geolocation:
        """Patch a user's Geolocation

        PATCH /api/v2/users/{userId}/geolocations/{clientId}
        OAuth Scopes: geolocation
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users--userId--geolocations--clientId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/{userId}/geolocations/{clientId}',
            path_params={'userId': user_id, 'clientId': client_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['GeolocationApi', 'AsyncGeolocationApi']
