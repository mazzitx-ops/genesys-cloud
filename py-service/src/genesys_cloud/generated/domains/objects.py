"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Objects (objects) — 14 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class ObjectsApi:
    """Synchronous Objects API (14 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_authorization_customattributes_itemtype(
        self,
        *,
        item_type: _t.Literal['conversation', 'transcript', 'evaluation', 'workitem'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDefaultSearchResponse:
        """Get the default search criteria for an itemType.

        GET /api/v2/authorization/customattributes/itemtypes/{itemType}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:defaultSearchCriteria:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-customattributes-itemtypes--itemType-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/customattributes/itemtypes/{itemType}',
            path_params={'itemType': item_type},
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_customattributes_itemtype(
        self,
        *,
        item_type: _t.Literal['conversation', 'transcript', 'evaluation', 'workitem'],
        body: _schemas.AuthzDefaultSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDefaultSearchResponse:
        """Add a new default search criteria for an itemType.

        POST /api/v2/authorization/customattributes/itemtypes/{itemType}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:defaultSearchCriteria:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-customattributes-itemtypes--itemType-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/customattributes/itemtypes/{itemType}',
            path_params={'itemType': item_type},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_authorization_customattributes_itemtype(
        self,
        *,
        item_type: _t.Literal['conversation', 'transcript', 'evaluation', 'workitem'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the default search criteria for an itemType.

        DELETE /api/v2/authorization/customattributes/itemtypes/{itemType}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:defaultSearchCriteria:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-customattributes-itemtypes--itemType-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/authorization/customattributes/itemtypes/{itemType}',
            path_params={'itemType': item_type},
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_divisions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivisionEntityListing:
        """Retrieve a list of all divisions defined for the organization

        GET /api/v2/authorization/divisions
        OAuth Scopes: authorization, authorization:readonly
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, objectCount, id, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions',
            query=query,
            query_collection_formats={'expand': 'multi', 'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_divisions(
        self,
        *,
        body: _schemas.AuthzDivision | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivision:
        """Create a division.

        POST /api/v2/authorization/divisions
        OAuth Scopes: authorization
        Permissions (ALL): authorization:division:add, authorization:grant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-divisions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/divisions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_divisions_deleted(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivisionEntityListing:
        """Get a list of soft deleted divisions for the org

        GET /api/v2/authorization/divisions/deleted
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:divisionDeleted:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions-deleted
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions/deleted',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_divisions_home(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivision:
        """Retrieve the home division for the organization.

        GET /api/v2/authorization/divisions/home
        OAuth Scopes: authorization, authorization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions-home
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions/home',
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_divisions_limit(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> int:
        """Returns the maximum allowed number of divisions.

        GET /api/v2/authorization/divisions/limit
        OAuth Scopes: authorization, authorization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions-limit
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions/limit',
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_divisions_query(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivisionCursorListing:
        """Retrieve a list of all divisions defined for the organization with cursor

        GET /api/v2/authorization/divisions/query
        OAuth Scopes: authorization, authorization:readonly
        Query params: before, after, pageSize, id, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions-query
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions/query',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_division(
        self,
        *,
        division_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivision:
        """Returns an authorization division.

        GET /api/v2/authorization/divisions/{divisionId}
        OAuth Scopes: authorization, authorization:readonly
        Query params: objectCount
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions--divisionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions/{divisionId}',
            path_params={'divisionId': division_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_authorization_division(
        self,
        *,
        division_id: str,
        body: _schemas.AuthzDivision | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivision:
        """Update a division.

        PUT /api/v2/authorization/divisions/{divisionId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:division:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-divisions--divisionId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/authorization/divisions/{divisionId}',
            path_params={'divisionId': division_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_authorization_division(
        self,
        *,
        division_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a division.

        DELETE /api/v2/authorization/divisions/{divisionId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:division:delete
        Query params: force
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-divisions--divisionId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/authorization/divisions/{divisionId}',
            path_params={'divisionId': division_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_division_object(
        self,
        *,
        division_id: str,
        object_type: _t.Literal['QUEUE', 'CAMPAIGN', 'CONTACTLIST', 'DNCLIST', 'EMAILCAMPAIGN', 'MESSAGINGCAMPAIGN', 'MANAGEMENTUNIT', 'BUSINESSUNIT', 'FLOW', 'FLOWMILESTONE', 'FLOWOUTCOME', 'USER', 'CALLROUTE', 'EMERGENCYGROUPS', 'ROUTINGSCHEDULES', 'ROUTINGSCHEDULEGROUPS', 'DATATABLES', 'TEAM', 'WORKBIN', 'WORKTYPE', 'EXTENSIONPOOL', 'SKILLGROUP', 'SCRIPT', 'LIBRARY'],
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Assign a list of objects to a division

        POST /api/v2/authorization/divisions/{divisionId}/objects/{objectType}
        OAuth Scopes: authorization
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-divisions--divisionId--objects--objectType-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/divisions/{divisionId}/objects/{objectType}',
            path_params={'divisionId': division_id, 'objectType': object_type},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_division_restore(
        self,
        *,
        division_id: str,
        body: _schemas.AuthzDivision | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivision:
        """Recreate a previously deleted division.

        POST /api/v2/authorization/divisions/{divisionId}/restore
        OAuth Scopes: authorization
        Permissions (ANY): authorization:division:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-divisions--divisionId--restore
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/divisions/{divisionId}/restore',
            path_params={'divisionId': division_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncObjectsApi:
    """Asynchronous Objects API (14 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_authorization_customattributes_itemtype(
        self,
        *,
        item_type: _t.Literal['conversation', 'transcript', 'evaluation', 'workitem'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDefaultSearchResponse:
        """Get the default search criteria for an itemType.

        GET /api/v2/authorization/customattributes/itemtypes/{itemType}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:defaultSearchCriteria:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-customattributes-itemtypes--itemType-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/customattributes/itemtypes/{itemType}',
            path_params={'itemType': item_type},
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_customattributes_itemtype(
        self,
        *,
        item_type: _t.Literal['conversation', 'transcript', 'evaluation', 'workitem'],
        body: _schemas.AuthzDefaultSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDefaultSearchResponse:
        """Add a new default search criteria for an itemType.

        POST /api/v2/authorization/customattributes/itemtypes/{itemType}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:defaultSearchCriteria:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-customattributes-itemtypes--itemType-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/customattributes/itemtypes/{itemType}',
            path_params={'itemType': item_type},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_authorization_customattributes_itemtype(
        self,
        *,
        item_type: _t.Literal['conversation', 'transcript', 'evaluation', 'workitem'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the default search criteria for an itemType.

        DELETE /api/v2/authorization/customattributes/itemtypes/{itemType}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:defaultSearchCriteria:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-customattributes-itemtypes--itemType-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/authorization/customattributes/itemtypes/{itemType}',
            path_params={'itemType': item_type},
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_divisions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivisionEntityListing:
        """Retrieve a list of all divisions defined for the organization

        GET /api/v2/authorization/divisions
        OAuth Scopes: authorization, authorization:readonly
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, objectCount, id, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions',
            query=query,
            query_collection_formats={'expand': 'multi', 'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_divisions(
        self,
        *,
        body: _schemas.AuthzDivision | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivision:
        """Create a division.

        POST /api/v2/authorization/divisions
        OAuth Scopes: authorization
        Permissions (ALL): authorization:division:add, authorization:grant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-divisions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/divisions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_divisions_deleted(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivisionEntityListing:
        """Get a list of soft deleted divisions for the org

        GET /api/v2/authorization/divisions/deleted
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:divisionDeleted:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions-deleted
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions/deleted',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_divisions_home(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivision:
        """Retrieve the home division for the organization.

        GET /api/v2/authorization/divisions/home
        OAuth Scopes: authorization, authorization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions-home
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions/home',
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_divisions_limit(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> int:
        """Returns the maximum allowed number of divisions.

        GET /api/v2/authorization/divisions/limit
        OAuth Scopes: authorization, authorization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions-limit
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions/limit',
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_divisions_query(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivisionCursorListing:
        """Retrieve a list of all divisions defined for the organization with cursor

        GET /api/v2/authorization/divisions/query
        OAuth Scopes: authorization, authorization:readonly
        Query params: before, after, pageSize, id, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions-query
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions/query',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_division(
        self,
        *,
        division_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivision:
        """Returns an authorization division.

        GET /api/v2/authorization/divisions/{divisionId}
        OAuth Scopes: authorization, authorization:readonly
        Query params: objectCount
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions--divisionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions/{divisionId}',
            path_params={'divisionId': division_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_authorization_division(
        self,
        *,
        division_id: str,
        body: _schemas.AuthzDivision | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivision:
        """Update a division.

        PUT /api/v2/authorization/divisions/{divisionId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:division:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-divisions--divisionId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/authorization/divisions/{divisionId}',
            path_params={'divisionId': division_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_authorization_division(
        self,
        *,
        division_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a division.

        DELETE /api/v2/authorization/divisions/{divisionId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:division:delete
        Query params: force
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-divisions--divisionId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/authorization/divisions/{divisionId}',
            path_params={'divisionId': division_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_division_object(
        self,
        *,
        division_id: str,
        object_type: _t.Literal['QUEUE', 'CAMPAIGN', 'CONTACTLIST', 'DNCLIST', 'EMAILCAMPAIGN', 'MESSAGINGCAMPAIGN', 'MANAGEMENTUNIT', 'BUSINESSUNIT', 'FLOW', 'FLOWMILESTONE', 'FLOWOUTCOME', 'USER', 'CALLROUTE', 'EMERGENCYGROUPS', 'ROUTINGSCHEDULES', 'ROUTINGSCHEDULEGROUPS', 'DATATABLES', 'TEAM', 'WORKBIN', 'WORKTYPE', 'EXTENSIONPOOL', 'SKILLGROUP', 'SCRIPT', 'LIBRARY'],
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Assign a list of objects to a division

        POST /api/v2/authorization/divisions/{divisionId}/objects/{objectType}
        OAuth Scopes: authorization
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-divisions--divisionId--objects--objectType-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/divisions/{divisionId}/objects/{objectType}',
            path_params={'divisionId': division_id, 'objectType': object_type},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_division_restore(
        self,
        *,
        division_id: str,
        body: _schemas.AuthzDivision | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivision:
        """Recreate a previously deleted division.

        POST /api/v2/authorization/divisions/{divisionId}/restore
        OAuth Scopes: authorization
        Permissions (ANY): authorization:division:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-divisions--divisionId--restore
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/divisions/{divisionId}/restore',
            path_params={'divisionId': division_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['ObjectsApi', 'AsyncObjectsApi']
