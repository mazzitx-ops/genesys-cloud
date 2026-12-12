"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Stations (stations) — 3 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class StationsApi:
    """Synchronous Stations API (3 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_stations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StationEntityListing:
        """Get the list of available stations.

        GET /api/v2/stations
        OAuth Scopes: stations, stations:readonly
        Query params: pageSize, pageNumber, sortBy, name, userSelectable, webRtcUserId, id, lineAppearanceId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-stations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/stations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_station(
        self,
        *,
        station_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Station:
        """Get station.

        GET /api/v2/stations/{stationId}
        OAuth Scopes: stations, stations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-stations--stationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/stations/{stationId}',
            path_params={'stationId': station_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_station_associateduser(
        self,
        *,
        station_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Unassigns the user assigned to this station

        DELETE /api/v2/stations/{stationId}/associateduser
        OAuth Scopes: stations
        Permissions (ANY): telephony:station:disassociate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-stations--stationId--associateduser
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/stations/{stationId}/associateduser',
            path_params={'stationId': station_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncStationsApi:
    """Asynchronous Stations API (3 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_stations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StationEntityListing:
        """Get the list of available stations.

        GET /api/v2/stations
        OAuth Scopes: stations, stations:readonly
        Query params: pageSize, pageNumber, sortBy, name, userSelectable, webRtcUserId, id, lineAppearanceId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-stations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/stations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_station(
        self,
        *,
        station_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Station:
        """Get station.

        GET /api/v2/stations/{stationId}
        OAuth Scopes: stations, stations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-stations--stationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/stations/{stationId}',
            path_params={'stationId': station_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_station_associateduser(
        self,
        *,
        station_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Unassigns the user assigned to this station

        DELETE /api/v2/stations/{stationId}/associateduser
        OAuth Scopes: stations
        Permissions (ANY): telephony:station:disassociate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-stations--stationId--associateduser
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/stations/{stationId}/associateduser',
            path_params={'stationId': station_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['StationsApi', 'AsyncStationsApi']
