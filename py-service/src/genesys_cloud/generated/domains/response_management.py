"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Response Management (response-management) — 25 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class ResponseManagementApi:
    """Synchronous Response Management API (25 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_responsemanagement_libraries(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LibraryEntityListing:
        """Gets a list of existing response libraries.

        GET /api/v2/responsemanagement/libraries
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:view
        Query params: pageNumber, pageSize, messagingTemplateFilter, libraryPrefix
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-libraries
        """
        return self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/libraries',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_responsemanagement_libraries(
        self,
        *,
        body: _schemas.Library | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Library:
        """Create a response library.

        POST /api/v2/responsemanagement/libraries
        OAuth Scopes: response-management
        Permissions (ANY): responses:library:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-libraries
        """
        return self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/libraries',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_responsemanagement_libraries_bulk(
        self,
        *,
        body: _schemas.LibraryBatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LibraryEntityListing:
        """Get response libraries.

        POST /api/v2/responsemanagement/libraries/bulk
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-libraries-bulk
        """
        return self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/libraries/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_responsemanagement_libraries_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LibraryDivisionViewEntityListing:
        """Gets a list of existing response libraries.

        GET /api/v2/responsemanagement/libraries/divisionviews
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:search
        Query params: pageNumber, pageSize, messagingTemplateFilter, libraryPrefix
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-libraries-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/libraries/divisionviews',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_responsemanagement_libraries_divisionviews_query(
        self,
        *,
        body: _schemas.QueryCriteriaQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LibraryDivisionViewEntityListing:
        """Query libraries using criteria.

        POST /api/v2/responsemanagement/libraries/divisionviews/query
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:search
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-libraries-divisionviews-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/libraries/divisionviews/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_responsemanagement_libraries_divisionview(
        self,
        *,
        library_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LibraryDivisionView:
        """Get details about an existing response library.

        GET /api/v2/responsemanagement/libraries/divisionviews/{libraryId}
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-libraries-divisionviews--libraryId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/libraries/divisionviews/{libraryId}',
            path_params={'libraryId': library_id},
            headers=headers,
            timeout=timeout,
        )

    def post_responsemanagement_libraries_query(
        self,
        *,
        body: _schemas.QueryCriteriaQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LibraryEntityListing:
        """Query libraries using criteria. Users can set DivisionId parameter as '*' to fetch libraries that aren't associated with any divisions.

        POST /api/v2/responsemanagement/libraries/query
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-libraries-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/libraries/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_responsemanagement_library(
        self,
        *,
        library_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Library:
        """Get details about an existing response library.

        GET /api/v2/responsemanagement/libraries/{libraryId}
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-libraries--libraryId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/libraries/{libraryId}',
            path_params={'libraryId': library_id},
            headers=headers,
            timeout=timeout,
        )

    def put_responsemanagement_library(
        self,
        *,
        library_id: str,
        body: _schemas.Library | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Library:
        """Update an existing response library.

        PUT /api/v2/responsemanagement/libraries/{libraryId}
        OAuth Scopes: response-management
        Permissions (ALL): responses:library:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-responsemanagement-libraries--libraryId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/responsemanagement/libraries/{libraryId}',
            path_params={'libraryId': library_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_responsemanagement_library(
        self,
        *,
        library_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete an existing response library.

        DELETE /api/v2/responsemanagement/libraries/{libraryId}
        OAuth Scopes: response-management
        Permissions (ANY): responses:library:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-responsemanagement-libraries--libraryId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/responsemanagement/libraries/{libraryId}',
            path_params={'libraryId': library_id},
            headers=headers,
            timeout=timeout,
        )

    def post_responsemanagement_responseassets_bulk(
        self,
        *,
        body: _schemas.ResponseAssetBulkRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseAssetEntityListing:
        """Get response assets.

        POST /api/v2/responsemanagement/responseassets/bulk
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responseAssets:asset:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responseassets-bulk
        """
        return self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/responseassets/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_responsemanagement_responseassets_search(
        self,
        *,
        body: _schemas.ResponseAssetSearchRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseAssetSearchResults:
        """Search response assets

        POST /api/v2/responsemanagement/responseassets/search
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ALL): responseAssets:asset:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responseassets-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/responseassets/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_responsemanagement_responseassets_status_status_id(
        self,
        *,
        status_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseAssetStatus:
        """Get response asset upload status

        GET /api/v2/responsemanagement/responseassets/status/{statusId}
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responseAssets:asset:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responseassets-status--statusId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/responseassets/status/{statusId}',
            path_params={'statusId': status_id},
            headers=headers,
            timeout=timeout,
        )

    def post_responsemanagement_responseassets_uploads(
        self,
        *,
        body: _schemas.CreateResponseAssetRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateResponseAssetResponse:
        """Creates pre-signed url for uploading response asset

        POST /api/v2/responsemanagement/responseassets/uploads
        OAuth Scopes: response-management
        Permissions (ANY): responseAssets:asset:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responseassets-uploads
        """
        return self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/responseassets/uploads',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_responsemanagement_responseasset(
        self,
        *,
        response_asset_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseAsset:
        """Get response asset information

        GET /api/v2/responsemanagement/responseassets/{responseAssetId}
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responseAssets:asset:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responseassets--responseAssetId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/responseassets/{responseAssetId}',
            path_params={'responseAssetId': response_asset_id},
            headers=headers,
            timeout=timeout,
        )

    def put_responsemanagement_responseasset(
        self,
        *,
        response_asset_id: str,
        body: _schemas.ResponseAssetRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseAsset:
        """Update response asset

        PUT /api/v2/responsemanagement/responseassets/{responseAssetId}
        OAuth Scopes: response-management
        Permissions (ALL): responseAssets:asset:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-responsemanagement-responseassets--responseAssetId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/responsemanagement/responseassets/{responseAssetId}',
            path_params={'responseAssetId': response_asset_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_responsemanagement_responseasset(
        self,
        *,
        response_asset_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete response asset

        DELETE /api/v2/responsemanagement/responseassets/{responseAssetId}
        OAuth Scopes: response-management
        Permissions (ANY): responseAssets:asset:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-responsemanagement-responseassets--responseAssetId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/responsemanagement/responseassets/{responseAssetId}',
            path_params={'responseAssetId': response_asset_id},
            headers=headers,
            timeout=timeout,
        )

    def get_responsemanagement_responses(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseEntityListing:
        """Gets a list of existing responses.

        GET /api/v2/responsemanagement/responses
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:response:view
        Query params: libraryId, pageNumber, pageSize, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responses
        """
        return self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/responses',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_responsemanagement_responses(
        self,
        *,
        body: _schemas.Response | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Response:
        """Create a response.

        POST /api/v2/responsemanagement/responses
        OAuth Scopes: response-management
        Permissions (ANY): responses:response:add
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responses
        """
        return self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/responses',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_responsemanagement_responses_divisionviews_query(
        self,
        *,
        body: _schemas.ResponseQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseDivisionViewQueryResults:
        """Query responses

        POST /api/v2/responsemanagement/responses/divisionviews/query
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:response:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responses-divisionviews-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/responses/divisionviews/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_responsemanagement_responses_divisionview(
        self,
        *,
        response_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseDivisionView:
        """Get details about an existing response.

        GET /api/v2/responsemanagement/responses/divisionviews/{responseId}
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:response:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responses-divisionviews--responseId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/responses/divisionviews/{responseId}',
            path_params={'responseId': response_id},
            headers=headers,
            timeout=timeout,
        )

    def post_responsemanagement_responses_query(
        self,
        *,
        body: _schemas.ResponseQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseQueryResults:
        """Query responses

        POST /api/v2/responsemanagement/responses/query
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:response:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responses-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/responses/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_responsemanagement_response(
        self,
        *,
        response_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Response:
        """Get details about an existing response.

        GET /api/v2/responsemanagement/responses/{responseId}
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:response:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responses--responseId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/responses/{responseId}',
            path_params={'responseId': response_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_responsemanagement_response(
        self,
        *,
        response_id: str,
        body: _schemas.Response | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Response:
        """Update an existing response.

        PUT /api/v2/responsemanagement/responses/{responseId}
        OAuth Scopes: response-management
        Permissions (ANY): responses:response:edit
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-responsemanagement-responses--responseId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/responsemanagement/responses/{responseId}',
            path_params={'responseId': response_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_responsemanagement_response(
        self,
        *,
        response_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete an existing response.

        DELETE /api/v2/responsemanagement/responses/{responseId}
        OAuth Scopes: response-management
        Permissions (ANY): responses:response:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-responsemanagement-responses--responseId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/responsemanagement/responses/{responseId}',
            path_params={'responseId': response_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncResponseManagementApi:
    """Asynchronous Response Management API (25 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_responsemanagement_libraries(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LibraryEntityListing:
        """Gets a list of existing response libraries.

        GET /api/v2/responsemanagement/libraries
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:view
        Query params: pageNumber, pageSize, messagingTemplateFilter, libraryPrefix
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-libraries
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/libraries',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_responsemanagement_libraries(
        self,
        *,
        body: _schemas.Library | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Library:
        """Create a response library.

        POST /api/v2/responsemanagement/libraries
        OAuth Scopes: response-management
        Permissions (ANY): responses:library:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-libraries
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/libraries',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_responsemanagement_libraries_bulk(
        self,
        *,
        body: _schemas.LibraryBatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LibraryEntityListing:
        """Get response libraries.

        POST /api/v2/responsemanagement/libraries/bulk
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-libraries-bulk
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/libraries/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_responsemanagement_libraries_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LibraryDivisionViewEntityListing:
        """Gets a list of existing response libraries.

        GET /api/v2/responsemanagement/libraries/divisionviews
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:search
        Query params: pageNumber, pageSize, messagingTemplateFilter, libraryPrefix
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-libraries-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/libraries/divisionviews',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_responsemanagement_libraries_divisionviews_query(
        self,
        *,
        body: _schemas.QueryCriteriaQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LibraryDivisionViewEntityListing:
        """Query libraries using criteria.

        POST /api/v2/responsemanagement/libraries/divisionviews/query
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:search
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-libraries-divisionviews-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/libraries/divisionviews/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_responsemanagement_libraries_divisionview(
        self,
        *,
        library_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LibraryDivisionView:
        """Get details about an existing response library.

        GET /api/v2/responsemanagement/libraries/divisionviews/{libraryId}
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-libraries-divisionviews--libraryId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/libraries/divisionviews/{libraryId}',
            path_params={'libraryId': library_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_responsemanagement_libraries_query(
        self,
        *,
        body: _schemas.QueryCriteriaQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LibraryEntityListing:
        """Query libraries using criteria. Users can set DivisionId parameter as '*' to fetch libraries that aren't associated with any divisions.

        POST /api/v2/responsemanagement/libraries/query
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-libraries-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/libraries/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_responsemanagement_library(
        self,
        *,
        library_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Library:
        """Get details about an existing response library.

        GET /api/v2/responsemanagement/libraries/{libraryId}
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:library:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-libraries--libraryId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/libraries/{libraryId}',
            path_params={'libraryId': library_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_responsemanagement_library(
        self,
        *,
        library_id: str,
        body: _schemas.Library | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Library:
        """Update an existing response library.

        PUT /api/v2/responsemanagement/libraries/{libraryId}
        OAuth Scopes: response-management
        Permissions (ALL): responses:library:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-responsemanagement-libraries--libraryId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/responsemanagement/libraries/{libraryId}',
            path_params={'libraryId': library_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_responsemanagement_library(
        self,
        *,
        library_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete an existing response library.

        DELETE /api/v2/responsemanagement/libraries/{libraryId}
        OAuth Scopes: response-management
        Permissions (ANY): responses:library:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-responsemanagement-libraries--libraryId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/responsemanagement/libraries/{libraryId}',
            path_params={'libraryId': library_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_responsemanagement_responseassets_bulk(
        self,
        *,
        body: _schemas.ResponseAssetBulkRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseAssetEntityListing:
        """Get response assets.

        POST /api/v2/responsemanagement/responseassets/bulk
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responseAssets:asset:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responseassets-bulk
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/responseassets/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_responsemanagement_responseassets_search(
        self,
        *,
        body: _schemas.ResponseAssetSearchRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseAssetSearchResults:
        """Search response assets

        POST /api/v2/responsemanagement/responseassets/search
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ALL): responseAssets:asset:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responseassets-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/responseassets/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_responsemanagement_responseassets_status_status_id(
        self,
        *,
        status_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseAssetStatus:
        """Get response asset upload status

        GET /api/v2/responsemanagement/responseassets/status/{statusId}
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responseAssets:asset:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responseassets-status--statusId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/responseassets/status/{statusId}',
            path_params={'statusId': status_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_responsemanagement_responseassets_uploads(
        self,
        *,
        body: _schemas.CreateResponseAssetRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateResponseAssetResponse:
        """Creates pre-signed url for uploading response asset

        POST /api/v2/responsemanagement/responseassets/uploads
        OAuth Scopes: response-management
        Permissions (ANY): responseAssets:asset:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responseassets-uploads
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/responseassets/uploads',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_responsemanagement_responseasset(
        self,
        *,
        response_asset_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseAsset:
        """Get response asset information

        GET /api/v2/responsemanagement/responseassets/{responseAssetId}
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responseAssets:asset:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responseassets--responseAssetId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/responseassets/{responseAssetId}',
            path_params={'responseAssetId': response_asset_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_responsemanagement_responseasset(
        self,
        *,
        response_asset_id: str,
        body: _schemas.ResponseAssetRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseAsset:
        """Update response asset

        PUT /api/v2/responsemanagement/responseassets/{responseAssetId}
        OAuth Scopes: response-management
        Permissions (ALL): responseAssets:asset:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-responsemanagement-responseassets--responseAssetId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/responsemanagement/responseassets/{responseAssetId}',
            path_params={'responseAssetId': response_asset_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_responsemanagement_responseasset(
        self,
        *,
        response_asset_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete response asset

        DELETE /api/v2/responsemanagement/responseassets/{responseAssetId}
        OAuth Scopes: response-management
        Permissions (ANY): responseAssets:asset:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-responsemanagement-responseassets--responseAssetId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/responsemanagement/responseassets/{responseAssetId}',
            path_params={'responseAssetId': response_asset_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_responsemanagement_responses(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseEntityListing:
        """Gets a list of existing responses.

        GET /api/v2/responsemanagement/responses
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:response:view
        Query params: libraryId, pageNumber, pageSize, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responses
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/responses',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_responsemanagement_responses(
        self,
        *,
        body: _schemas.Response | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Response:
        """Create a response.

        POST /api/v2/responsemanagement/responses
        OAuth Scopes: response-management
        Permissions (ANY): responses:response:add
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responses
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/responses',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_responsemanagement_responses_divisionviews_query(
        self,
        *,
        body: _schemas.ResponseQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseDivisionViewQueryResults:
        """Query responses

        POST /api/v2/responsemanagement/responses/divisionviews/query
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:response:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responses-divisionviews-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/responses/divisionviews/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_responsemanagement_responses_divisionview(
        self,
        *,
        response_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseDivisionView:
        """Get details about an existing response.

        GET /api/v2/responsemanagement/responses/divisionviews/{responseId}
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:response:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responses-divisionviews--responseId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/responses/divisionviews/{responseId}',
            path_params={'responseId': response_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_responsemanagement_responses_query(
        self,
        *,
        body: _schemas.ResponseQueryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseQueryResults:
        """Query responses

        POST /api/v2/responsemanagement/responses/query
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:response:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-responsemanagement-responses-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/responsemanagement/responses/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_responsemanagement_response(
        self,
        *,
        response_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Response:
        """Get details about an existing response.

        GET /api/v2/responsemanagement/responses/{responseId}
        OAuth Scopes: response-management, response-management:readonly
        Permissions (ANY): responses:response:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-responsemanagement-responses--responseId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/responsemanagement/responses/{responseId}',
            path_params={'responseId': response_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_responsemanagement_response(
        self,
        *,
        response_id: str,
        body: _schemas.Response | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Response:
        """Update an existing response.

        PUT /api/v2/responsemanagement/responses/{responseId}
        OAuth Scopes: response-management
        Permissions (ANY): responses:response:edit
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-responsemanagement-responses--responseId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/responsemanagement/responses/{responseId}',
            path_params={'responseId': response_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_responsemanagement_response(
        self,
        *,
        response_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete an existing response.

        DELETE /api/v2/responsemanagement/responses/{responseId}
        OAuth Scopes: response-management
        Permissions (ANY): responses:response:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-responsemanagement-responses--responseId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/responsemanagement/responses/{responseId}',
            path_params={'responseId': response_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['ResponseManagementApi', 'AsyncResponseManagementApi']
