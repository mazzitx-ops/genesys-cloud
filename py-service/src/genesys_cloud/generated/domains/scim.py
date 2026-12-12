"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: SCIM (scim) — 30 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class ScimApi:
    """Synchronous SCIM API (30 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_scim_groups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimGroupListResponse:
        """Get a list of groups

        GET /api/v2/scim/groups
        OAuth Scopes: scim, scim:readonly
        Permissions (ANY): directory:group:edit
        Query params: startIndex, count, attributes, excludedAttributes, filter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-groups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/groups',
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_group(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2Group:
        """Get a group

        GET /api/v2/scim/groups/{groupId}
        OAuth Scopes: scim, scim:readonly
        Permissions (ANY): directory:group:edit
        Query params: attributes, excludedAttributes
        Header params: If-None-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-groups--groupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/groups/{groupId}',
            path_params={'groupId': group_id},
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def put_scim_group(
        self,
        *,
        group_id: str,
        body: _schemas.ScimV2Group | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2Group:
        """Replace a group

        PUT /api/v2/scim/groups/{groupId}
        OAuth Scopes: scim
        Permissions (ANY): directory:group:edit
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-scim-groups--groupId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/scim/groups/{groupId}',
            path_params={'groupId': group_id},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def patch_scim_group(
        self,
        *,
        group_id: str,
        body: _schemas.ScimV2PatchRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2Group:
        """Modify a group

        PATCH /api/v2/scim/groups/{groupId}
        OAuth Scopes: scim
        Permissions (ANY): directory:group:edit
        Query params: attributes, excludedAttributes
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-scim-groups--groupId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/scim/groups/{groupId}',
            path_params={'groupId': group_id},
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_resourcetypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimConfigResourceTypesListResponse:
        """Get a list of resource types

        GET /api/v2/scim/resourcetypes
        OAuth Scopes: scim, scim:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-resourcetypes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/resourcetypes',
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_resourcetype(
        self,
        *,
        resource_type: _t.Literal['User', 'Group', 'ServiceProviderConfig', 'ResourceType', 'Schema'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimConfigResourceType:
        """Get a resource type

        GET /api/v2/scim/resourcetypes/{resourceType}
        OAuth Scopes: scim, scim:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-resourcetypes--resourceType-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/resourcetypes/{resourceType}',
            path_params={'resourceType': resource_type},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_schemas(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2SchemaListResponse:
        """Get a list of SCIM schemas

        GET /api/v2/scim/schemas
        OAuth Scopes: scim, scim:readonly
        Query params: filter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-schemas
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/schemas',
            query=query,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_schema(
        self,
        *,
        schema_id: _t.Literal['urn:ietf:params:scim:schemas:core:2.0:User', 'urn:ietf:params:scim:schemas:core:2.0:Group', 'urn:ietf:params:scim:schemas:core:2.0:ServiceProviderConfig', 'urn:ietf:params:scim:schemas:core:2.0:ResourceType', 'urn:ietf:params:scim:schemas:core:2.0:Schema', 'urn:ietf:params:scim:schemas:extension:enterprise:2.0:User', 'urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2SchemaDefinition:
        """Get a SCIM schema

        GET /api/v2/scim/schemas/{schemaId}
        OAuth Scopes: scim, scim:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-schemas--schemaId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_serviceproviderconfig(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimServiceProviderConfig:
        """Get a service provider's configuration

        GET /api/v2/scim/serviceproviderconfig
        OAuth Scopes: scim, scim:readonly
        Header params: If-None-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-serviceproviderconfig
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/serviceproviderconfig',
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimUserListResponse:
        """Get a list of users

        GET /api/v2/scim/users
        OAuth Scopes: scim, scim:readonly
        Query params: startIndex, count, attributes, excludedAttributes, filter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/users',
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def post_scim_users(
        self,
        *,
        body: _schemas.ScimV2CreateUser | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Create a user

        POST /api/v2/scim/users
        OAuth Scopes: scim
        Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:add, routing:language:assign, routing:skill:assign, telephony:extension:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-scim-users
        """
        return self._http.request(
            method='POST',
            path='/api/v2/scim/users',
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_user(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Get a user

        GET /api/v2/scim/users/{userId}
        OAuth Scopes: scim, scim:readonly
        Query params: attributes, excludedAttributes
        Header params: If-None-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-users--userId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/users/{userId}',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def put_scim_user(
        self,
        *,
        user_id: str,
        body: _schemas.ScimV2User | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Replace a user

        PUT /api/v2/scim/users/{userId}
        OAuth Scopes: scim
        Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:edit, directory:user:setPassword, routing:language:assign, routing:skill:assign, telephony:extension:assign
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-scim-users--userId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/scim/users/{userId}',
            path_params={'userId': user_id},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def patch_scim_user(
        self,
        *,
        user_id: str,
        body: _schemas.ScimV2PatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Modify a user

        PATCH /api/v2/scim/users/{userId}
        OAuth Scopes: scim
        Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:edit, directory:user:setPassword, routing:language:assign, routing:skill:assign, telephony:extension:assign
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-scim-users--userId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/scim/users/{userId}',
            path_params={'userId': user_id},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def delete_scim_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a user

        DELETE /api/v2/scim/users/{userId}
        OAuth Scopes: scim
        Permissions (ANY): directory:user:delete
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-scim-users--userId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/scim/users/{userId}',
            path_params={'userId': user_id},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_v2_groups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimGroupListResponse:
        """Get a list of groups

        GET /api/v2/scim/v2/groups
        OAuth Scopes: scim, scim:readonly
        Permissions (ANY): directory:group:edit
        Query params: startIndex, count, attributes, excludedAttributes, filter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-groups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/v2/groups',
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_v2_group(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2Group:
        """Get a group

        GET /api/v2/scim/v2/groups/{groupId}
        OAuth Scopes: scim, scim:readonly
        Permissions (ANY): directory:group:edit
        Query params: attributes, excludedAttributes
        Header params: If-None-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-groups--groupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/v2/groups/{groupId}',
            path_params={'groupId': group_id},
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def put_scim_v2_group(
        self,
        *,
        group_id: str,
        body: _schemas.ScimV2Group | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2Group:
        """Replace a group

        PUT /api/v2/scim/v2/groups/{groupId}
        OAuth Scopes: scim
        Permissions (ANY): directory:group:edit
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-scim-v2-groups--groupId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/scim/v2/groups/{groupId}',
            path_params={'groupId': group_id},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def patch_scim_v2_group(
        self,
        *,
        group_id: str,
        body: _schemas.ScimV2PatchRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2Group:
        """Modify a group

        PATCH /api/v2/scim/v2/groups/{groupId}
        OAuth Scopes: scim
        Permissions (ANY): directory:group:edit
        Query params: attributes, excludedAttributes
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-scim-v2-groups--groupId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/scim/v2/groups/{groupId}',
            path_params={'groupId': group_id},
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_v2_resourcetypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimConfigResourceTypesListResponse:
        """Get a list of resource types

        GET /api/v2/scim/v2/resourcetypes
        OAuth Scopes: scim, scim:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-resourcetypes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/v2/resourcetypes',
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_v2_resourcetype(
        self,
        *,
        resource_type: _t.Literal['User', 'Group', 'ServiceProviderConfig', 'ResourceType', 'Schema'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimConfigResourceType:
        """Get a resource type

        GET /api/v2/scim/v2/resourcetypes/{resourceType}
        OAuth Scopes: scim, scim:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-resourcetypes--resourceType-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/v2/resourcetypes/{resourceType}',
            path_params={'resourceType': resource_type},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_v2_schemas(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2SchemaListResponse:
        """Get a list of SCIM schemas

        GET /api/v2/scim/v2/schemas
        OAuth Scopes: scim, scim:readonly
        Query params: filter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-schemas
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/v2/schemas',
            query=query,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_v2_schema(
        self,
        *,
        schema_id: _t.Literal['urn:ietf:params:scim:schemas:core:2.0:User', 'urn:ietf:params:scim:schemas:core:2.0:Group', 'urn:ietf:params:scim:schemas:core:2.0:ServiceProviderConfig', 'urn:ietf:params:scim:schemas:core:2.0:ResourceType', 'urn:ietf:params:scim:schemas:core:2.0:Schema', 'urn:ietf:params:scim:schemas:extension:enterprise:2.0:User', 'urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2SchemaDefinition:
        """Get a SCIM schema

        GET /api/v2/scim/v2/schemas/{schemaId}
        OAuth Scopes: scim, scim:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-schemas--schemaId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/v2/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_v2_serviceproviderconfig(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimServiceProviderConfig:
        """Get a service provider's configuration

        GET /api/v2/scim/v2/serviceproviderconfig
        OAuth Scopes: scim, scim:readonly
        Header params: If-None-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-serviceproviderconfig
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/v2/serviceproviderconfig',
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_v2_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimUserListResponse:
        """Get a list of users

        GET /api/v2/scim/v2/users
        OAuth Scopes: scim, scim:readonly
        Query params: startIndex, count, attributes, excludedAttributes, filter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/v2/users',
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def post_scim_v2_users(
        self,
        *,
        body: _schemas.ScimV2CreateUser | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Create a user

        POST /api/v2/scim/v2/users
        OAuth Scopes: scim
        Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:add, routing:language:assign, routing:skill:assign, telephony:extension:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-scim-v2-users
        """
        return self._http.request(
            method='POST',
            path='/api/v2/scim/v2/users',
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def get_scim_v2_user(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Get a user

        GET /api/v2/scim/v2/users/{userId}
        OAuth Scopes: scim, scim:readonly
        Query params: attributes, excludedAttributes
        Header params: If-None-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-users--userId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/scim/v2/users/{userId}',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def put_scim_v2_user(
        self,
        *,
        user_id: str,
        body: _schemas.ScimV2User | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Replace a user

        PUT /api/v2/scim/v2/users/{userId}
        OAuth Scopes: scim
        Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:edit, directory:user:setPassword, routing:language:assign, routing:skill:assign, telephony:extension:assign
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-scim-v2-users--userId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/scim/v2/users/{userId}',
            path_params={'userId': user_id},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def patch_scim_v2_user(
        self,
        *,
        user_id: str,
        body: _schemas.ScimV2PatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Modify a user

        PATCH /api/v2/scim/v2/users/{userId}
        OAuth Scopes: scim
        Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:edit, directory:user:setPassword, routing:language:assign, routing:skill:assign, telephony:extension:assign
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-scim-v2-users--userId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/scim/v2/users/{userId}',
            path_params={'userId': user_id},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    def delete_scim_v2_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a user

        DELETE /api/v2/scim/v2/users/{userId}
        OAuth Scopes: scim
        Permissions (ANY): directory:user:delete
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-scim-v2-users--userId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/scim/v2/users/{userId}',
            path_params={'userId': user_id},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

class AsyncScimApi:
    """Asynchronous SCIM API (30 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_scim_groups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimGroupListResponse:
        """Get a list of groups

        GET /api/v2/scim/groups
        OAuth Scopes: scim, scim:readonly
        Permissions (ANY): directory:group:edit
        Query params: startIndex, count, attributes, excludedAttributes, filter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-groups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/groups',
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_group(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2Group:
        """Get a group

        GET /api/v2/scim/groups/{groupId}
        OAuth Scopes: scim, scim:readonly
        Permissions (ANY): directory:group:edit
        Query params: attributes, excludedAttributes
        Header params: If-None-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-groups--groupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/groups/{groupId}',
            path_params={'groupId': group_id},
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def put_scim_group(
        self,
        *,
        group_id: str,
        body: _schemas.ScimV2Group | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2Group:
        """Replace a group

        PUT /api/v2/scim/groups/{groupId}
        OAuth Scopes: scim
        Permissions (ANY): directory:group:edit
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-scim-groups--groupId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/scim/groups/{groupId}',
            path_params={'groupId': group_id},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def patch_scim_group(
        self,
        *,
        group_id: str,
        body: _schemas.ScimV2PatchRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2Group:
        """Modify a group

        PATCH /api/v2/scim/groups/{groupId}
        OAuth Scopes: scim
        Permissions (ANY): directory:group:edit
        Query params: attributes, excludedAttributes
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-scim-groups--groupId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/scim/groups/{groupId}',
            path_params={'groupId': group_id},
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_resourcetypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimConfigResourceTypesListResponse:
        """Get a list of resource types

        GET /api/v2/scim/resourcetypes
        OAuth Scopes: scim, scim:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-resourcetypes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/resourcetypes',
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_resourcetype(
        self,
        *,
        resource_type: _t.Literal['User', 'Group', 'ServiceProviderConfig', 'ResourceType', 'Schema'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimConfigResourceType:
        """Get a resource type

        GET /api/v2/scim/resourcetypes/{resourceType}
        OAuth Scopes: scim, scim:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-resourcetypes--resourceType-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/resourcetypes/{resourceType}',
            path_params={'resourceType': resource_type},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_schemas(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2SchemaListResponse:
        """Get a list of SCIM schemas

        GET /api/v2/scim/schemas
        OAuth Scopes: scim, scim:readonly
        Query params: filter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-schemas
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/schemas',
            query=query,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_schema(
        self,
        *,
        schema_id: _t.Literal['urn:ietf:params:scim:schemas:core:2.0:User', 'urn:ietf:params:scim:schemas:core:2.0:Group', 'urn:ietf:params:scim:schemas:core:2.0:ServiceProviderConfig', 'urn:ietf:params:scim:schemas:core:2.0:ResourceType', 'urn:ietf:params:scim:schemas:core:2.0:Schema', 'urn:ietf:params:scim:schemas:extension:enterprise:2.0:User', 'urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2SchemaDefinition:
        """Get a SCIM schema

        GET /api/v2/scim/schemas/{schemaId}
        OAuth Scopes: scim, scim:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-schemas--schemaId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_serviceproviderconfig(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimServiceProviderConfig:
        """Get a service provider's configuration

        GET /api/v2/scim/serviceproviderconfig
        OAuth Scopes: scim, scim:readonly
        Header params: If-None-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-serviceproviderconfig
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/serviceproviderconfig',
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimUserListResponse:
        """Get a list of users

        GET /api/v2/scim/users
        OAuth Scopes: scim, scim:readonly
        Query params: startIndex, count, attributes, excludedAttributes, filter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/users',
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def post_scim_users(
        self,
        *,
        body: _schemas.ScimV2CreateUser | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Create a user

        POST /api/v2/scim/users
        OAuth Scopes: scim
        Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:add, routing:language:assign, routing:skill:assign, telephony:extension:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-scim-users
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/scim/users',
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_user(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Get a user

        GET /api/v2/scim/users/{userId}
        OAuth Scopes: scim, scim:readonly
        Query params: attributes, excludedAttributes
        Header params: If-None-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-users--userId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/users/{userId}',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def put_scim_user(
        self,
        *,
        user_id: str,
        body: _schemas.ScimV2User | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Replace a user

        PUT /api/v2/scim/users/{userId}
        OAuth Scopes: scim
        Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:edit, directory:user:setPassword, routing:language:assign, routing:skill:assign, telephony:extension:assign
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-scim-users--userId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/scim/users/{userId}',
            path_params={'userId': user_id},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def patch_scim_user(
        self,
        *,
        user_id: str,
        body: _schemas.ScimV2PatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Modify a user

        PATCH /api/v2/scim/users/{userId}
        OAuth Scopes: scim
        Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:edit, directory:user:setPassword, routing:language:assign, routing:skill:assign, telephony:extension:assign
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-scim-users--userId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/scim/users/{userId}',
            path_params={'userId': user_id},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def delete_scim_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a user

        DELETE /api/v2/scim/users/{userId}
        OAuth Scopes: scim
        Permissions (ANY): directory:user:delete
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-scim-users--userId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/scim/users/{userId}',
            path_params={'userId': user_id},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_v2_groups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimGroupListResponse:
        """Get a list of groups

        GET /api/v2/scim/v2/groups
        OAuth Scopes: scim, scim:readonly
        Permissions (ANY): directory:group:edit
        Query params: startIndex, count, attributes, excludedAttributes, filter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-groups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/v2/groups',
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_v2_group(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2Group:
        """Get a group

        GET /api/v2/scim/v2/groups/{groupId}
        OAuth Scopes: scim, scim:readonly
        Permissions (ANY): directory:group:edit
        Query params: attributes, excludedAttributes
        Header params: If-None-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-groups--groupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/v2/groups/{groupId}',
            path_params={'groupId': group_id},
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def put_scim_v2_group(
        self,
        *,
        group_id: str,
        body: _schemas.ScimV2Group | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2Group:
        """Replace a group

        PUT /api/v2/scim/v2/groups/{groupId}
        OAuth Scopes: scim
        Permissions (ANY): directory:group:edit
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-scim-v2-groups--groupId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/scim/v2/groups/{groupId}',
            path_params={'groupId': group_id},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def patch_scim_v2_group(
        self,
        *,
        group_id: str,
        body: _schemas.ScimV2PatchRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2Group:
        """Modify a group

        PATCH /api/v2/scim/v2/groups/{groupId}
        OAuth Scopes: scim
        Permissions (ANY): directory:group:edit
        Query params: attributes, excludedAttributes
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-scim-v2-groups--groupId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/scim/v2/groups/{groupId}',
            path_params={'groupId': group_id},
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_v2_resourcetypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimConfigResourceTypesListResponse:
        """Get a list of resource types

        GET /api/v2/scim/v2/resourcetypes
        OAuth Scopes: scim, scim:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-resourcetypes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/v2/resourcetypes',
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_v2_resourcetype(
        self,
        *,
        resource_type: _t.Literal['User', 'Group', 'ServiceProviderConfig', 'ResourceType', 'Schema'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimConfigResourceType:
        """Get a resource type

        GET /api/v2/scim/v2/resourcetypes/{resourceType}
        OAuth Scopes: scim, scim:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-resourcetypes--resourceType-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/v2/resourcetypes/{resourceType}',
            path_params={'resourceType': resource_type},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_v2_schemas(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2SchemaListResponse:
        """Get a list of SCIM schemas

        GET /api/v2/scim/v2/schemas
        OAuth Scopes: scim, scim:readonly
        Query params: filter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-schemas
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/v2/schemas',
            query=query,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_v2_schema(
        self,
        *,
        schema_id: _t.Literal['urn:ietf:params:scim:schemas:core:2.0:User', 'urn:ietf:params:scim:schemas:core:2.0:Group', 'urn:ietf:params:scim:schemas:core:2.0:ServiceProviderConfig', 'urn:ietf:params:scim:schemas:core:2.0:ResourceType', 'urn:ietf:params:scim:schemas:core:2.0:Schema', 'urn:ietf:params:scim:schemas:extension:enterprise:2.0:User', 'urn:ietf:params:scim:schemas:extension:genesys:purecloud:2.0:User'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2SchemaDefinition:
        """Get a SCIM schema

        GET /api/v2/scim/v2/schemas/{schemaId}
        OAuth Scopes: scim, scim:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-schemas--schemaId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/v2/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_v2_serviceproviderconfig(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimServiceProviderConfig:
        """Get a service provider's configuration

        GET /api/v2/scim/v2/serviceproviderconfig
        OAuth Scopes: scim, scim:readonly
        Header params: If-None-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-serviceproviderconfig
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/v2/serviceproviderconfig',
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_v2_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimUserListResponse:
        """Get a list of users

        GET /api/v2/scim/v2/users
        OAuth Scopes: scim, scim:readonly
        Query params: startIndex, count, attributes, excludedAttributes, filter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/v2/users',
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def post_scim_v2_users(
        self,
        *,
        body: _schemas.ScimV2CreateUser | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Create a user

        POST /api/v2/scim/v2/users
        OAuth Scopes: scim
        Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:add, routing:language:assign, routing:skill:assign, telephony:extension:assign
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-scim-v2-users
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/scim/v2/users',
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def get_scim_v2_user(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Get a user

        GET /api/v2/scim/v2/users/{userId}
        OAuth Scopes: scim, scim:readonly
        Query params: attributes, excludedAttributes
        Header params: If-None-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-scim-v2-users--userId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/scim/v2/users/{userId}',
            path_params={'userId': user_id},
            query=query,
            query_collection_formats={'attributes': 'multi', 'excludedAttributes': 'multi'},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def put_scim_v2_user(
        self,
        *,
        user_id: str,
        body: _schemas.ScimV2User | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Replace a user

        PUT /api/v2/scim/v2/users/{userId}
        OAuth Scopes: scim
        Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:edit, directory:user:setPassword, routing:language:assign, routing:skill:assign, telephony:extension:assign
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-scim-v2-users--userId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/scim/v2/users/{userId}',
            path_params={'userId': user_id},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def patch_scim_v2_user(
        self,
        *,
        user_id: str,
        body: _schemas.ScimV2PatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScimV2User:
        """Modify a user

        PATCH /api/v2/scim/v2/users/{userId}
        OAuth Scopes: scim
        Permissions (ANY): authorization:grant:add, authorization:grant:delete, directory:user:edit, directory:user:setPassword, routing:language:assign, routing:skill:assign, telephony:extension:assign
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-scim-v2-users--userId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/scim/v2/users/{userId}',
            path_params={'userId': user_id},
            body=body,
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

    async def delete_scim_v2_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a user

        DELETE /api/v2/scim/v2/users/{userId}
        OAuth Scopes: scim
        Permissions (ANY): directory:user:delete
        Header params: If-Match
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-scim-v2-users--userId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/scim/v2/users/{userId}',
            path_params={'userId': user_id},
            content_type='application/scim+json',
            accept='application/scim+json',
            headers=headers,
            timeout=timeout,
        )

__all__ = ['ScimApi', 'AsyncScimApi']
