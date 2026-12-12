"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Authorization (authorization) — 63 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class AuthorizationApi:
    """Synchronous Authorization API (63 operations)."""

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

    def get_authorization_division_grants(
        self,
        *,
        division_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivisionGrantEntityListing:
        """Gets all grants for a given division.

        GET /api/v2/authorization/divisions/{divisionId}/grants
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions--divisionId--grants
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions/{divisionId}/grants',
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

    def get_authorization_divisionspermitted_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.AuthzDivision]:
        """Returns which divisions the current user has the given permission in.

        GET /api/v2/authorization/divisionspermitted/me
        OAuth Scopes: authorization, authorization:readonly
        Query params: name, permission
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisionspermitted/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_divisionspermitted_paged_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DivsPermittedEntityListing:
        """Returns which divisions the current user has the given permission in.

        GET /api/v2/authorization/divisionspermitted/paged/me
        OAuth Scopes: authorization, authorization:readonly
        Query params: permission, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-paged-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisionspermitted/paged/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_divisionspermitted_paged_subject_id(
        self,
        *,
        subject_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DivsPermittedEntityListing:
        """Returns which divisions the specified user has the given permission in.

        GET /api/v2/authorization/divisionspermitted/paged/{subjectId}
        OAuth Scopes: authorization, authorization:readonly
        Query params: permission, pageNumber, pageSize
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-paged--subjectId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/divisionspermitted/paged/{subjectId}',
            path_params={'subjectId': subject_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_permissions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PermissionCollectionEntityListing:
        """Get all permissions.

        GET /api/v2/authorization/permissions
        OAuth Scopes: authorization, authorization:readonly
        Query params: pageSize, pageNumber, queryType, query
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-permissions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/permissions',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_policies(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicyEntityListing:
        """Get a page of access policies for an organization

        GET /api/v2/authorization/policies
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/policies',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_policies_subject_subject_id(
        self,
        *,
        subject_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicyEntityListing:
        """Get a page of access policies for a given subject

        GET /api/v2/authorization/policies/subject/{subjectId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies-subject--subjectId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/policies/subject/{subjectId}',
            path_params={'subjectId': subject_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_policies_targets(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TargetAttributes:
        """Get a map of policy targets to valid attributes for those targets

        GET /api/v2/authorization/policies/targets
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies-targets
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/policies/targets',
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_policies_target(
        self,
        *,
        target_name: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicyEntityListing:
        """Get a page of access policies for a given policy target

        GET /api/v2/authorization/policies/targets/{targetName}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies-targets--targetName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/policies/targets/{targetName}',
            path_params={'targetName': target_name},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_policies_target(
        self,
        *,
        target_name: str,
        body: _schemas.AuthorizationPolicy | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicy:
        """Add an access control policy for a specified resource target and subject

        POST /api/v2/authorization/policies/targets/{targetName}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:policy:add
        Query params: skipLockoutCheck
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-policies-targets--targetName-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/policies/targets/{targetName}',
            path_params={'targetName': target_name},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_authorization_policies_target(
        self,
        *,
        target_name: str,
        body: _schemas.AuthorizationPolicy | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicy:
        """Add an access control policy for a specified resource target and subject, overwriting any existing policy

        PUT /api/v2/authorization/policies/targets/{targetName}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:policy:add, authorization:policy:edit
        Query params: skipLockoutCheck
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-policies-targets--targetName-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/authorization/policies/targets/{targetName}',
            path_params={'targetName': target_name},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_policies_target_subject_subject_id(
        self,
        *,
        target_name: str,
        subject_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicy:
        """Get an access control policy for a specified resource target and subject

        GET /api/v2/authorization/policies/targets/{targetName}/subject/{subjectId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies-targets--targetName--subject--subjectId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/policies/targets/{targetName}/subject/{subjectId}',
            path_params={'targetName': target_name, 'subjectId': subject_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_authorization_policies_target_subject_subject_id(
        self,
        *,
        target_name: str,
        subject_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an access control policy

        DELETE /api/v2/authorization/policies/targets/{targetName}/subject/{subjectId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:policy:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-policies-targets--targetName--subject--subjectId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/authorization/policies/targets/{targetName}/subject/{subjectId}',
            path_params={'targetName': target_name, 'subjectId': subject_id},
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_policies_target_validate(
        self,
        *,
        target_name: str,
        body: _schemas.AuthorizationPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ValidationErrorListing:
        """Validate the conditions and attributes of an access control policy for a specified resource target

        POST /api/v2/authorization/policies/targets/{targetName}/validate
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-policies-targets--targetName--validate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/policies/targets/{targetName}/validate',
            path_params={'targetName': target_name},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_policy(
        self,
        *,
        policy_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicy:
        """Get an access control policy with the specified policy ID

        GET /api/v2/authorization/policies/{policyId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies--policyId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/policies/{policyId}',
            path_params={'policyId': policy_id},
            headers=headers,
            timeout=timeout,
        )

    def put_authorization_policy(
        self,
        *,
        policy_id: str,
        body: _schemas.AuthorizationPolicy | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicy:
        """Update an access control policy with a given ID

        PUT /api/v2/authorization/policies/{policyId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:policy:add
        Query params: skipLockoutCheck
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-policies--policyId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/authorization/policies/{policyId}',
            path_params={'policyId': policy_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_policy_attributes(
        self,
        *,
        policy_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PolicyAttributeSet:
        """Get the list of attributes used to evaluate an access control policy with the specified policy ID

        GET /api/v2/authorization/policies/{policyId}/attributes
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies--policyId--attributes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/policies/{policyId}/attributes',
            path_params={'policyId': policy_id},
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_policy_simulate(
        self,
        *,
        policy_id: str,
        body: _schemas.PolicyTestPayload | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PolicyTestResult:
        """Simulate a request and evaluate the specified policy ID against the provided values

        POST /api/v2/authorization/policies/{policyId}/simulate
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-policies--policyId--simulate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/policies/{policyId}/simulate',
            path_params={'policyId': policy_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_products(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationProductEntityListing:
        """Get the list of enabled products

        GET /api/v2/authorization/products
        OAuth Scopes: authorization, authorization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-products
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/products',
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_roles(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationRoleEntityListing:
        """Retrieve a list of all roles defined for the organization

        GET /api/v2/authorization/roles
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:role:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, name, permission, defaultRoleId, userCount, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/roles',
            query=query,
            query_collection_formats={'expand': 'multi', 'permission': 'multi', 'defaultRoleId': 'multi', 'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_roles(
        self,
        *,
        body: _schemas.DomainOrganizationRoleCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainOrganizationRole:
        """Create an organization role.

        POST /api/v2/authorization/roles
        OAuth Scopes: authorization
        Permissions (ANY): authorization:role:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-roles
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/roles',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_roles_default(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationRoleEntityListing:
        """Restores all default roles

        POST /api/v2/authorization/roles/default
        OAuth Scopes: authorization
        Permissions (ANY): authorization:role:edit
        Query params: force
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-roles-default
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/roles/default',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_authorization_roles_default(
        self,
        *,
        body: list[_schemas.DomainOrganizationRole] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationRoleEntityListing:
        """Restore specified default roles

        PUT /api/v2/authorization/roles/default
        OAuth Scopes: authorization
        Permissions (ANY): authorization:role:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles-default
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/authorization/roles/default',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_roles_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoleSettings:
        """Get authorization role settings

        GET /api/v2/authorization/roles/settings
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:settings:view, directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/roles/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_authorization_roles_settings(
        self,
        *,
        body: _schemas.RoleSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoleSettings:
        """Change authorization role settings

        PUT /api/v2/authorization/roles/settings
        OAuth Scopes: authorization
        Permissions (ANY): authorization:settings:edit, directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/authorization/roles/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_role_comparedefault_right_role_id(
        self,
        *,
        left_role_id: str,
        right_role_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainOrgRoleDifference:
        """Get an org role to default role comparison

        GET /api/v2/authorization/roles/{leftRoleId}/comparedefault/{rightRoleId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:role:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles--leftRoleId--comparedefault--rightRoleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/roles/{leftRoleId}/comparedefault/{rightRoleId}',
            path_params={'leftRoleId': left_role_id, 'rightRoleId': right_role_id},
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_role_comparedefault_right_role_id(
        self,
        *,
        left_role_id: str,
        right_role_id: str,
        body: _schemas.DomainOrganizationRole | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainOrgRoleDifference:
        """Get an unsaved org role to default role comparison

        POST /api/v2/authorization/roles/{leftRoleId}/comparedefault/{rightRoleId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:role:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-roles--leftRoleId--comparedefault--rightRoleId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/roles/{leftRoleId}/comparedefault/{rightRoleId}',
            path_params={'leftRoleId': left_role_id, 'rightRoleId': right_role_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_role(
        self,
        *,
        role_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainOrganizationRole:
        """Get a single organization role.

        GET /api/v2/authorization/roles/{roleId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:role:view
        Query params: userCount, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles--roleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/roles/{roleId}',
            path_params={'roleId': role_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_role(
        self,
        *,
        role_id: str,
        body: _schemas.SubjectDivisions | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk-grant subjects and divisions with an organization role.

        POST /api/v2/authorization/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-roles--roleId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/roles/{roleId}',
            path_params={'roleId': role_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_authorization_role(
        self,
        *,
        role_id: str,
        body: _schemas.DomainOrganizationRoleUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainOrganizationRole:
        """Update an organization role.

        PUT /api/v2/authorization/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:role:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles--roleId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/authorization/roles/{roleId}',
            path_params={'roleId': role_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_authorization_role(
        self,
        *,
        role_id: str,
        body: _schemas.DomainOrganizationRole | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainOrganizationRole:
        """Patch Organization Role for needsUpdate Field

        PATCH /api/v2/authorization/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:role:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-authorization-roles--roleId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/authorization/roles/{roleId}',
            path_params={'roleId': role_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_authorization_role(
        self,
        *,
        role_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete an organization role.

        DELETE /api/v2/authorization/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:role:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-roles--roleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/authorization/roles/{roleId}',
            path_params={'roleId': role_id},
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_role_subjectgrants(
        self,
        *,
        role_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SubjectDivisionGrantsEntityListing:
        """Get the subjects' granted divisions in the specified role.

        GET /api/v2/authorization/roles/{roleId}/subjectgrants
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:role:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles--roleId--subjectgrants
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/roles/{roleId}/subjectgrants',
            path_params={'roleId': role_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_role_users(
        self,
        *,
        role_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserReferenceEntityListing:
        """Get a list of the users in a specified role.

        GET /api/v2/authorization/roles/{roleId}/users
        OAuth Scopes: authorization, authorization:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles--roleId--users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/roles/{roleId}/users',
            path_params={'roleId': role_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_authorization_role_users_add(
        self,
        *,
        role_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[str]:
        """Sets the users for the role

        PUT /api/v2/authorization/roles/{roleId}/users/add
        OAuth Scopes: authorization
        Permissions (ANY): authorization:grant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles--roleId--users-add
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/authorization/roles/{roleId}/users/add',
            path_params={'roleId': role_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_authorization_role_users_remove(
        self,
        *,
        role_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[str]:
        """Removes the users from the role

        PUT /api/v2/authorization/roles/{roleId}/users/remove
        OAuth Scopes: authorization
        Permissions (ANY): authorization:grant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles--roleId--users-remove
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/authorization/roles/{roleId}/users/remove',
            path_params={'roleId': role_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationSettings:
        """Get authorization settings

        GET /api/v2/authorization/settings
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:settings:view, directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/settings',
            headers=headers,
            timeout=timeout,
        )

    def patch_authorization_settings(
        self,
        *,
        body: _schemas.AuthorizationSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationSettings:
        """Change authorization settings

        PATCH /api/v2/authorization/settings
        OAuth Scopes: authorization
        Permissions (ANY): authorization:settings:edit, directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-authorization-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/authorization/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_subjects_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzSubject:
        """Returns a listing of roles and permissions for the currently authenticated user.

        GET /api/v2/authorization/subjects/me
        OAuth Scopes: authorization, authorization:readonly
        Query params: includeDuplicates, includeFullRoles
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/subjects/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_subjects_rolecounts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Get the count of roles granted to a list of subjects

        GET /api/v2/authorization/subjects/rolecounts
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects-rolecounts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/subjects/rolecounts',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_authorization_subject(
        self,
        *,
        subject_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzSubject:
        """Returns a listing of roles and permissions for a user.

        GET /api/v2/authorization/subjects/{subjectId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Query params: includeDuplicates, includeFullRoles
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects--subjectId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/authorization/subjects/{subjectId}',
            path_params={'subjectId': subject_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_subject_bulkadd(
        self,
        *,
        subject_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk-grant roles and divisions to a subject.

        POST /api/v2/authorization/subjects/{subjectId}/bulkadd
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkadd
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/bulkadd',
            path_params={'subjectId': subject_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_subject_bulkremove(
        self,
        *,
        subject_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk-remove grants from a subject.

        POST /api/v2/authorization/subjects/{subjectId}/bulkremove
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkremove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/bulkremove',
            path_params={'subjectId': subject_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_subject_bulkreplace(
        self,
        *,
        subject_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace subject's roles and divisions with the exact list supplied in the request.

        POST /api/v2/authorization/subjects/{subjectId}/bulkreplace
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add, authorization:grant:delete
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkreplace
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/bulkreplace',
            path_params={'subjectId': subject_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_subject_divisions_query(
        self,
        *,
        subject_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainUserDivisionsResultListing:
        """Gets all divisions for a particular user in an org.

        POST /api/v2/authorization/subjects/{subjectId}/divisions/query
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--divisions-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/divisions/query',
            path_params={'subjectId': subject_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_authorization_subject_division_role(
        self,
        *,
        subject_id: str,
        division_id: str,
        role_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Make a grant of a role in a division

        POST /api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--divisions--divisionId--roles--roleId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}',
            path_params={'subjectId': subject_id, 'divisionId': division_id, 'roleId': role_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def delete_authorization_subject_division_role(
        self,
        *,
        subject_id: str,
        division_id: str,
        role_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete a grant of a role in a division

        DELETE /api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-subjects--subjectId--divisions--divisionId--roles--roleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}',
            path_params={'subjectId': subject_id, 'divisionId': division_id, 'roleId': role_id},
            headers=headers,
            timeout=timeout,
        )

    def get_user_roles(
        self,
        *,
        subject_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Returns a listing of roles and permissions for a user.

        GET /api/v2/users/{subjectId}/roles
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--subjectId--roles
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/{subjectId}/roles',
            path_params={'subjectId': subject_id},
            headers=headers,
            timeout=timeout,
        )

    def put_user_roles(
        self,
        *,
        subject_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Sets the user's roles

        PUT /api/v2/users/{subjectId}/roles
        OAuth Scopes: authorization
        Permissions (ANY): authorization:grant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--subjectId--roles
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/{subjectId}/roles',
            path_params={'subjectId': subject_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncAuthorizationApi:
    """Asynchronous Authorization API (63 operations)."""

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

    async def get_authorization_division_grants(
        self,
        *,
        division_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzDivisionGrantEntityListing:
        """Gets all grants for a given division.

        GET /api/v2/authorization/divisions/{divisionId}/grants
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisions--divisionId--grants
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisions/{divisionId}/grants',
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

    async def get_authorization_divisionspermitted_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.AuthzDivision]:
        """Returns which divisions the current user has the given permission in.

        GET /api/v2/authorization/divisionspermitted/me
        OAuth Scopes: authorization, authorization:readonly
        Query params: name, permission
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisionspermitted/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_divisionspermitted_paged_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DivsPermittedEntityListing:
        """Returns which divisions the current user has the given permission in.

        GET /api/v2/authorization/divisionspermitted/paged/me
        OAuth Scopes: authorization, authorization:readonly
        Query params: permission, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-paged-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisionspermitted/paged/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_divisionspermitted_paged_subject_id(
        self,
        *,
        subject_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DivsPermittedEntityListing:
        """Returns which divisions the specified user has the given permission in.

        GET /api/v2/authorization/divisionspermitted/paged/{subjectId}
        OAuth Scopes: authorization, authorization:readonly
        Query params: permission, pageNumber, pageSize
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-divisionspermitted-paged--subjectId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/divisionspermitted/paged/{subjectId}',
            path_params={'subjectId': subject_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_permissions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PermissionCollectionEntityListing:
        """Get all permissions.

        GET /api/v2/authorization/permissions
        OAuth Scopes: authorization, authorization:readonly
        Query params: pageSize, pageNumber, queryType, query
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-permissions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/permissions',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_policies(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicyEntityListing:
        """Get a page of access policies for an organization

        GET /api/v2/authorization/policies
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/policies',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_policies_subject_subject_id(
        self,
        *,
        subject_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicyEntityListing:
        """Get a page of access policies for a given subject

        GET /api/v2/authorization/policies/subject/{subjectId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies-subject--subjectId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/policies/subject/{subjectId}',
            path_params={'subjectId': subject_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_policies_targets(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TargetAttributes:
        """Get a map of policy targets to valid attributes for those targets

        GET /api/v2/authorization/policies/targets
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies-targets
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/policies/targets',
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_policies_target(
        self,
        *,
        target_name: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicyEntityListing:
        """Get a page of access policies for a given policy target

        GET /api/v2/authorization/policies/targets/{targetName}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Query params: after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies-targets--targetName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/policies/targets/{targetName}',
            path_params={'targetName': target_name},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_policies_target(
        self,
        *,
        target_name: str,
        body: _schemas.AuthorizationPolicy | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicy:
        """Add an access control policy for a specified resource target and subject

        POST /api/v2/authorization/policies/targets/{targetName}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:policy:add
        Query params: skipLockoutCheck
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-policies-targets--targetName-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/policies/targets/{targetName}',
            path_params={'targetName': target_name},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_authorization_policies_target(
        self,
        *,
        target_name: str,
        body: _schemas.AuthorizationPolicy | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicy:
        """Add an access control policy for a specified resource target and subject, overwriting any existing policy

        PUT /api/v2/authorization/policies/targets/{targetName}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:policy:add, authorization:policy:edit
        Query params: skipLockoutCheck
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-policies-targets--targetName-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/authorization/policies/targets/{targetName}',
            path_params={'targetName': target_name},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_policies_target_subject_subject_id(
        self,
        *,
        target_name: str,
        subject_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicy:
        """Get an access control policy for a specified resource target and subject

        GET /api/v2/authorization/policies/targets/{targetName}/subject/{subjectId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies-targets--targetName--subject--subjectId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/policies/targets/{targetName}/subject/{subjectId}',
            path_params={'targetName': target_name, 'subjectId': subject_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_authorization_policies_target_subject_subject_id(
        self,
        *,
        target_name: str,
        subject_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an access control policy

        DELETE /api/v2/authorization/policies/targets/{targetName}/subject/{subjectId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:policy:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-policies-targets--targetName--subject--subjectId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/authorization/policies/targets/{targetName}/subject/{subjectId}',
            path_params={'targetName': target_name, 'subjectId': subject_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_policies_target_validate(
        self,
        *,
        target_name: str,
        body: _schemas.AuthorizationPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ValidationErrorListing:
        """Validate the conditions and attributes of an access control policy for a specified resource target

        POST /api/v2/authorization/policies/targets/{targetName}/validate
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-policies-targets--targetName--validate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/policies/targets/{targetName}/validate',
            path_params={'targetName': target_name},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_policy(
        self,
        *,
        policy_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicy:
        """Get an access control policy with the specified policy ID

        GET /api/v2/authorization/policies/{policyId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies--policyId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/policies/{policyId}',
            path_params={'policyId': policy_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_authorization_policy(
        self,
        *,
        policy_id: str,
        body: _schemas.AuthorizationPolicy | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationPolicy:
        """Update an access control policy with a given ID

        PUT /api/v2/authorization/policies/{policyId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:policy:add
        Query params: skipLockoutCheck
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-policies--policyId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/authorization/policies/{policyId}',
            path_params={'policyId': policy_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_policy_attributes(
        self,
        *,
        policy_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PolicyAttributeSet:
        """Get the list of attributes used to evaluate an access control policy with the specified policy ID

        GET /api/v2/authorization/policies/{policyId}/attributes
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-policies--policyId--attributes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/policies/{policyId}/attributes',
            path_params={'policyId': policy_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_policy_simulate(
        self,
        *,
        policy_id: str,
        body: _schemas.PolicyTestPayload | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PolicyTestResult:
        """Simulate a request and evaluate the specified policy ID against the provided values

        POST /api/v2/authorization/policies/{policyId}/simulate
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:policy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-policies--policyId--simulate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/policies/{policyId}/simulate',
            path_params={'policyId': policy_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_products(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationProductEntityListing:
        """Get the list of enabled products

        GET /api/v2/authorization/products
        OAuth Scopes: authorization, authorization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-products
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/products',
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_roles(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationRoleEntityListing:
        """Retrieve a list of all roles defined for the organization

        GET /api/v2/authorization/roles
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:role:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, name, permission, defaultRoleId, userCount, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/roles',
            query=query,
            query_collection_formats={'expand': 'multi', 'permission': 'multi', 'defaultRoleId': 'multi', 'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_roles(
        self,
        *,
        body: _schemas.DomainOrganizationRoleCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainOrganizationRole:
        """Create an organization role.

        POST /api/v2/authorization/roles
        OAuth Scopes: authorization
        Permissions (ANY): authorization:role:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-roles
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/roles',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_roles_default(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationRoleEntityListing:
        """Restores all default roles

        POST /api/v2/authorization/roles/default
        OAuth Scopes: authorization
        Permissions (ANY): authorization:role:edit
        Query params: force
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-roles-default
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/roles/default',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_authorization_roles_default(
        self,
        *,
        body: list[_schemas.DomainOrganizationRole] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationRoleEntityListing:
        """Restore specified default roles

        PUT /api/v2/authorization/roles/default
        OAuth Scopes: authorization
        Permissions (ANY): authorization:role:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles-default
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/authorization/roles/default',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_roles_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoleSettings:
        """Get authorization role settings

        GET /api/v2/authorization/roles/settings
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:settings:view, directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/roles/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_authorization_roles_settings(
        self,
        *,
        body: _schemas.RoleSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoleSettings:
        """Change authorization role settings

        PUT /api/v2/authorization/roles/settings
        OAuth Scopes: authorization
        Permissions (ANY): authorization:settings:edit, directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/authorization/roles/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_role_comparedefault_right_role_id(
        self,
        *,
        left_role_id: str,
        right_role_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainOrgRoleDifference:
        """Get an org role to default role comparison

        GET /api/v2/authorization/roles/{leftRoleId}/comparedefault/{rightRoleId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:role:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles--leftRoleId--comparedefault--rightRoleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/roles/{leftRoleId}/comparedefault/{rightRoleId}',
            path_params={'leftRoleId': left_role_id, 'rightRoleId': right_role_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_role_comparedefault_right_role_id(
        self,
        *,
        left_role_id: str,
        right_role_id: str,
        body: _schemas.DomainOrganizationRole | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainOrgRoleDifference:
        """Get an unsaved org role to default role comparison

        POST /api/v2/authorization/roles/{leftRoleId}/comparedefault/{rightRoleId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:role:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-roles--leftRoleId--comparedefault--rightRoleId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/roles/{leftRoleId}/comparedefault/{rightRoleId}',
            path_params={'leftRoleId': left_role_id, 'rightRoleId': right_role_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_role(
        self,
        *,
        role_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainOrganizationRole:
        """Get a single organization role.

        GET /api/v2/authorization/roles/{roleId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:role:view
        Query params: userCount, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles--roleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/roles/{roleId}',
            path_params={'roleId': role_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_role(
        self,
        *,
        role_id: str,
        body: _schemas.SubjectDivisions | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk-grant subjects and divisions with an organization role.

        POST /api/v2/authorization/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-roles--roleId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/roles/{roleId}',
            path_params={'roleId': role_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_authorization_role(
        self,
        *,
        role_id: str,
        body: _schemas.DomainOrganizationRoleUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainOrganizationRole:
        """Update an organization role.

        PUT /api/v2/authorization/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:role:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles--roleId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/authorization/roles/{roleId}',
            path_params={'roleId': role_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_authorization_role(
        self,
        *,
        role_id: str,
        body: _schemas.DomainOrganizationRole | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainOrganizationRole:
        """Patch Organization Role for needsUpdate Field

        PATCH /api/v2/authorization/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:role:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-authorization-roles--roleId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/authorization/roles/{roleId}',
            path_params={'roleId': role_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_authorization_role(
        self,
        *,
        role_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete an organization role.

        DELETE /api/v2/authorization/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ANY): authorization:role:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-roles--roleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/authorization/roles/{roleId}',
            path_params={'roleId': role_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_role_subjectgrants(
        self,
        *,
        role_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SubjectDivisionGrantsEntityListing:
        """Get the subjects' granted divisions in the specified role.

        GET /api/v2/authorization/roles/{roleId}/subjectgrants
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:role:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles--roleId--subjectgrants
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/roles/{roleId}/subjectgrants',
            path_params={'roleId': role_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_role_users(
        self,
        *,
        role_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserReferenceEntityListing:
        """Get a list of the users in a specified role.

        GET /api/v2/authorization/roles/{roleId}/users
        OAuth Scopes: authorization, authorization:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-roles--roleId--users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/roles/{roleId}/users',
            path_params={'roleId': role_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_authorization_role_users_add(
        self,
        *,
        role_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[str]:
        """Sets the users for the role

        PUT /api/v2/authorization/roles/{roleId}/users/add
        OAuth Scopes: authorization
        Permissions (ANY): authorization:grant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles--roleId--users-add
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/authorization/roles/{roleId}/users/add',
            path_params={'roleId': role_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_authorization_role_users_remove(
        self,
        *,
        role_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[str]:
        """Removes the users from the role

        PUT /api/v2/authorization/roles/{roleId}/users/remove
        OAuth Scopes: authorization
        Permissions (ANY): authorization:grant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-authorization-roles--roleId--users-remove
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/authorization/roles/{roleId}/users/remove',
            path_params={'roleId': role_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationSettings:
        """Get authorization settings

        GET /api/v2/authorization/settings
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:settings:view, directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/settings',
            headers=headers,
            timeout=timeout,
        )

    async def patch_authorization_settings(
        self,
        *,
        body: _schemas.AuthorizationSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthorizationSettings:
        """Change authorization settings

        PATCH /api/v2/authorization/settings
        OAuth Scopes: authorization
        Permissions (ANY): authorization:settings:edit, directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-authorization-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/authorization/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_subjects_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzSubject:
        """Returns a listing of roles and permissions for the currently authenticated user.

        GET /api/v2/authorization/subjects/me
        OAuth Scopes: authorization, authorization:readonly
        Query params: includeDuplicates, includeFullRoles
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/subjects/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_subjects_rolecounts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Get the count of roles granted to a list of subjects

        GET /api/v2/authorization/subjects/rolecounts
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects-rolecounts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/subjects/rolecounts',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_authorization_subject(
        self,
        *,
        subject_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuthzSubject:
        """Returns a listing of roles and permissions for a user.

        GET /api/v2/authorization/subjects/{subjectId}
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Query params: includeDuplicates, includeFullRoles
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-authorization-subjects--subjectId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/authorization/subjects/{subjectId}',
            path_params={'subjectId': subject_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_subject_bulkadd(
        self,
        *,
        subject_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk-grant roles and divisions to a subject.

        POST /api/v2/authorization/subjects/{subjectId}/bulkadd
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkadd
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/bulkadd',
            path_params={'subjectId': subject_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_subject_bulkremove(
        self,
        *,
        subject_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Bulk-remove grants from a subject.

        POST /api/v2/authorization/subjects/{subjectId}/bulkremove
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkremove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/bulkremove',
            path_params={'subjectId': subject_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_subject_bulkreplace(
        self,
        *,
        subject_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace subject's roles and divisions with the exact list supplied in the request.

        POST /api/v2/authorization/subjects/{subjectId}/bulkreplace
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add, authorization:grant:delete
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--bulkreplace
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/bulkreplace',
            path_params={'subjectId': subject_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_subject_divisions_query(
        self,
        *,
        subject_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainUserDivisionsResultListing:
        """Gets all divisions for a particular user in an org.

        POST /api/v2/authorization/subjects/{subjectId}/divisions/query
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--divisions-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/divisions/query',
            path_params={'subjectId': subject_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_authorization_subject_division_role(
        self,
        *,
        subject_id: str,
        division_id: str,
        role_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Make a grant of a role in a division

        POST /api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:add
        Query params: subjectType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-authorization-subjects--subjectId--divisions--divisionId--roles--roleId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}',
            path_params={'subjectId': subject_id, 'divisionId': division_id, 'roleId': role_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def delete_authorization_subject_division_role(
        self,
        *,
        subject_id: str,
        division_id: str,
        role_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete a grant of a role in a division

        DELETE /api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}
        OAuth Scopes: authorization
        Permissions (ALL): authorization:grant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-authorization-subjects--subjectId--divisions--divisionId--roles--roleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/authorization/subjects/{subjectId}/divisions/{divisionId}/roles/{roleId}',
            path_params={'subjectId': subject_id, 'divisionId': division_id, 'roleId': role_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_user_roles(
        self,
        *,
        subject_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Returns a listing of roles and permissions for a user.

        GET /api/v2/users/{subjectId}/roles
        OAuth Scopes: authorization, authorization:readonly
        Permissions (ANY): authorization:grant:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users--subjectId--roles
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/{subjectId}/roles',
            path_params={'subjectId': subject_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_user_roles(
        self,
        *,
        subject_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Sets the user's roles

        PUT /api/v2/users/{subjectId}/roles
        OAuth Scopes: authorization
        Permissions (ANY): authorization:grant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users--subjectId--roles
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/{subjectId}/roles',
            path_params={'subjectId': subject_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['AuthorizationApi', 'AsyncAuthorizationApi']
