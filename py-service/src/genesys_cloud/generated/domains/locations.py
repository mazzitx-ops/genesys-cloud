"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Locations (locations) — 8 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class LocationsApi:
    """Synchronous Locations API (8 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_locations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationEntityListing:
        """Get a list of all locations.

        GET /api/v2/locations
        OAuth Scopes: locations, locations:readonly
        Query params: pageSize, pageNumber, id, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/locations',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_locations(
        self,
        *,
        body: _schemas.LocationCreateDefinition | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationDefinition:
        """Create a location

        POST /api/v2/locations
        OAuth Scopes: locations
        Permissions (ALL): directory:location:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-locations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/locations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_locations_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationsSearchResponse:
        """Search locations using the q64 value returned from a previous search

        GET /api/v2/locations/search
        OAuth Scopes: locations, locations:readonly, search:readonly
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/locations/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_locations_search(
        self,
        *,
        body: _schemas.LocationSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationsSearchResponse:
        """Search locations

        POST /api/v2/locations/search
        OAuth Scopes: locations, locations:readonly, search:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-locations-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/locations/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_location(
        self,
        *,
        location_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationDefinition:
        """Get Location by ID.

        GET /api/v2/locations/{locationId}
        OAuth Scopes: locations, locations:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations--locationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/locations/{locationId}',
            path_params={'locationId': location_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_location(
        self,
        *,
        location_id: str,
        body: _schemas.LocationUpdateDefinition | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationDefinition:
        """Update a location

        PATCH /api/v2/locations/{locationId}
        OAuth Scopes: locations
        Permissions (ALL): directory:location:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-locations--locationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/locations/{locationId}',
            path_params={'locationId': location_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_location(
        self,
        *,
        location_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a location

        DELETE /api/v2/locations/{locationId}
        OAuth Scopes: locations
        Permissions (ALL): directory:location:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-locations--locationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/locations/{locationId}',
            path_params={'locationId': location_id},
            headers=headers,
            timeout=timeout,
        )

    def get_location_sublocations(
        self,
        *,
        location_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationEntityListing:
        """Get sublocations for location ID.

        GET /api/v2/locations/{locationId}/sublocations
        OAuth Scopes: locations, locations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations--locationId--sublocations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/locations/{locationId}/sublocations',
            path_params={'locationId': location_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncLocationsApi:
    """Asynchronous Locations API (8 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_locations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationEntityListing:
        """Get a list of all locations.

        GET /api/v2/locations
        OAuth Scopes: locations, locations:readonly
        Query params: pageSize, pageNumber, id, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/locations',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_locations(
        self,
        *,
        body: _schemas.LocationCreateDefinition | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationDefinition:
        """Create a location

        POST /api/v2/locations
        OAuth Scopes: locations
        Permissions (ALL): directory:location:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-locations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/locations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_locations_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationsSearchResponse:
        """Search locations using the q64 value returned from a previous search

        GET /api/v2/locations/search
        OAuth Scopes: locations, locations:readonly, search:readonly
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/locations/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_locations_search(
        self,
        *,
        body: _schemas.LocationSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationsSearchResponse:
        """Search locations

        POST /api/v2/locations/search
        OAuth Scopes: locations, locations:readonly, search:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-locations-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/locations/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_location(
        self,
        *,
        location_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationDefinition:
        """Get Location by ID.

        GET /api/v2/locations/{locationId}
        OAuth Scopes: locations, locations:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations--locationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/locations/{locationId}',
            path_params={'locationId': location_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_location(
        self,
        *,
        location_id: str,
        body: _schemas.LocationUpdateDefinition | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationDefinition:
        """Update a location

        PATCH /api/v2/locations/{locationId}
        OAuth Scopes: locations
        Permissions (ALL): directory:location:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-locations--locationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/locations/{locationId}',
            path_params={'locationId': location_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_location(
        self,
        *,
        location_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a location

        DELETE /api/v2/locations/{locationId}
        OAuth Scopes: locations
        Permissions (ALL): directory:location:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-locations--locationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/locations/{locationId}',
            path_params={'locationId': location_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_location_sublocations(
        self,
        *,
        location_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LocationEntityListing:
        """Get sublocations for location ID.

        GET /api/v2/locations/{locationId}/sublocations
        OAuth Scopes: locations, locations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-locations--locationId--sublocations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/locations/{locationId}/sublocations',
            path_params={'locationId': location_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['LocationsApi', 'AsyncLocationsApi']
