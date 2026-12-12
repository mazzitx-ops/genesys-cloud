"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Organization Authorization (organization-authorization) — 46 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class OrganizationAuthorizationApi:
    """Synchronous Organization Authorization API (46 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_orgauthorization_pairings(
        self,
        *,
        body: _schemas.TrustRequestCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustRequest:
        """A pairing id is created by the trustee and given to the trustor to create a trust.

        POST /api/v2/orgauthorization/pairings
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustee:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-pairings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/pairings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_pairing(
        self,
        *,
        pairing_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustRequest:
        """Get Pairing Info

        GET /api/v2/orgauthorization/pairings/{pairingId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustee:view, authorization:orgTrustor:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-pairings--pairingId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/pairings/{pairingId}',
            path_params={'pairingId': pairing_id},
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustees(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustEntityListing:
        """The list of trustees for this organization (i.e. organizations granted access to this organization).

        GET /api/v2/orgauthorization/trustees
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustee:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_orgauthorization_trustees(
        self,
        *,
        body: _schemas.TrustCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trustee:
        """Create a new organization authorization trust. This is required to grant other organizations access to your organization.

        POST /api/v2/orgauthorization/trustees
        OAuth Scopes: organization-authorization
        Permissions (ALL): authorization:orgTrustee:add, authorization:orgTrusteeUser:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees
        """
        return self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustees',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_orgauthorization_trustees_audits(
        self,
        *,
        body: _schemas.TrusteeAuditQueryRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryResponse:
        """Get Org Trustee Audits

        POST /api/v2/orgauthorization/trustees/audits
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:audit:view
        Query params: pageSize, pageNumber, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees-audits
        """
        return self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustees/audits',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustees_care(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrusteeReferenceList:
        """Get Customer Care organization ids.

        GET /api/v2/orgauthorization/trustees/care
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustee:view, authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees-care
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/care',
            headers=headers,
            timeout=timeout,
        )

    def post_orgauthorization_trustees_care(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustEntityListing:
        """Create a new organization authorization trust with Customer Care. This is required to grant your regional Customer Care organization access to your organization.

        POST /api/v2/orgauthorization/trustees/care
        OAuth Scopes: organization-authorization
        Permissions (ALL): authorization:orgTrustee:add, authorization:orgTrusteeUser:add
        Query params: assignDefaultRole, autoExpire, assignFullAccess, allowTrustedUserAccess
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees-care
        """
        return self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustees/care',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustees_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trustee:
        """Get organization authorization trust with Customer Care, if one exists.

        GET /api/v2/orgauthorization/trustees/default
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustee:view, authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees-default
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/default',
            headers=headers,
            timeout=timeout,
        )

    def post_orgauthorization_trustees_default(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trustee:
        """Create a new organization authorization trust with Customer Care. This is required to grant your regional Customer Care organization access to your organization.

        POST /api/v2/orgauthorization/trustees/default
        OAuth Scopes: organization-authorization
        Permissions (ALL): authorization:orgTrustee:add, authorization:orgTrusteeUser:add
        Query params: assignDefaultRole, autoExpire
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees-default
        """
        return self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustees/default',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustee(
        self,
        *,
        trustee_org_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trustee:
        """Get Org Trust

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustee:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}',
            path_params={'trusteeOrgId': trustee_org_id},
            headers=headers,
            timeout=timeout,
        )

    def put_orgauthorization_trustee(
        self,
        *,
        trustee_org_id: str,
        body: _schemas.TrustUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trustee:
        """Update Org Trust

        PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrustee:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}',
            path_params={'trusteeOrgId': trustee_org_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_orgauthorization_trustee(
        self,
        *,
        trustee_org_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Org Trust

        DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrustee:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}',
            path_params={'trusteeOrgId': trustee_org_id},
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustee_clonedusers(
        self,
        *,
        trustee_org_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClonedUserEntityListing:
        """The list of cloned users from the trustee organization (i.e. users with a native user record).

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/clonedusers
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--clonedusers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/clonedusers',
            path_params={'trusteeOrgId': trustee_org_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_orgauthorization_trustee_cloneduser(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes cloned user

        DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/clonedusers/{trusteeUserId}
        OAuth Scopes: users
        Permissions (ANY): directory:user:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--clonedusers--trusteeUserId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/clonedusers/{trusteeUserId}',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustee_groups(
        self,
        *,
        trustee_org_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustGroupEntityListing:
        """The list of trustee groups for this organization (i.e. groups granted access to this organization).

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeGroup:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--groups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups',
            path_params={'trusteeOrgId': trustee_org_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_orgauthorization_trustee_groups(
        self,
        *,
        trustee_org_id: str,
        body: _schemas.TrustMemberCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustGroup:
        """Add a group to the trust.

        POST /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees--trusteeOrgId--groups
        """
        return self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups',
            path_params={'trusteeOrgId': trustee_org_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustee_group(
        self,
        *,
        trustee_org_id: str,
        trustee_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustGroup:
        """Get Trustee Group

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeGroupId': trustee_group_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_orgauthorization_trustee_group(
        self,
        *,
        trustee_org_id: str,
        trustee_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Trustee Group

        DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeGroupId': trustee_group_id},
            headers=headers,
            timeout=timeout,
        )

    def put_orgauthorization_trustee_group_roledivisions(
        self,
        *,
        trustee_org_id: str,
        trustee_group_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Update Trustee Group Roles

        PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roledivisions
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId--roledivisions
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roledivisions',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeGroupId': trustee_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustee_group_roles(
        self,
        *,
        trustee_org_id: str,
        trustee_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Get Trustee Group Roles

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId--roles
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeGroupId': trustee_group_id},
            headers=headers,
            timeout=timeout,
        )

    def put_orgauthorization_trustee_group_roles(
        self,
        *,
        trustee_org_id: str,
        trustee_group_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Update Trustee Group Roles

        PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId--roles
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeGroupId': trustee_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_orgauthorization_trustee_group_roles(
        self,
        *,
        trustee_org_id: str,
        trustee_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Trustee Group Roles

        DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId--roles
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeGroupId': trustee_group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustee_users(
        self,
        *,
        trustee_org_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustUserEntityListing:
        """The list of trustee users for this organization (i.e. users granted access to this organization).

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/users
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeUser:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users',
            path_params={'trusteeOrgId': trustee_org_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_orgauthorization_trustee_users(
        self,
        *,
        trustee_org_id: str,
        body: _schemas.TrustMemberCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustUser:
        """Add a user to the trust.

        POST /api/v2/orgauthorization/trustees/{trusteeOrgId}/users
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeUser:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees--trusteeOrgId--users
        """
        return self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users',
            path_params={'trusteeOrgId': trustee_org_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustee_user(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustUser:
        """Get Trustee User

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_orgauthorization_trustee_user(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Trustee User

        DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeUser:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_orgauthorization_trustee_user_roledivisions(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Update Trustee User Roles

        PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roledivisions
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeUser:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId--roledivisions
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roledivisions',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustee_user_roles(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Get Trustee User Roles

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId--roles
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_orgauthorization_trustee_user_roles(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Update Trustee User Roles

        PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeUser:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId--roles
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_orgauthorization_trustee_user_roles(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Trustee User Roles

        DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeUser:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId--roles
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    def post_orgauthorization_trustor_audits(
        self,
        *,
        body: _schemas.TrustorAuditQueryRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryResponse:
        """Get Org Trustor Audits

        POST /api/v2/orgauthorization/trustor/audits
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:audit:view
        Query params: pageSize, pageNumber, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustor-audits
        """
        return self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustor/audits',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustors(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustorEntityListing:
        """The list of organizations that have authorized/trusted your organization.

        GET /api/v2/orgauthorization/trustors
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustor:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustor(
        self,
        *,
        trustor_org_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trustor:
        """Get Org Trust

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustor:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}',
            path_params={'trustorOrgId': trustor_org_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_orgauthorization_trustor(
        self,
        *,
        trustor_org_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Org Trust

        DELETE /api/v2/orgauthorization/trustors/{trustorOrgId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrustor:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustors--trustorOrgId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}',
            path_params={'trustorOrgId': trustor_org_id},
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustor_clonedusers(
        self,
        *,
        trustor_org_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClonedUserEntityListing:
        """The list of cloned users in the trustor organization (i.e. users with a native user record).

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeClonedUser:view, authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--clonedusers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers',
            path_params={'trustorOrgId': trustor_org_id},
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustor_cloneduser(
        self,
        *,
        trustor_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClonedUser:
        """Get Cloned User

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeClonedUser:view, authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--clonedusers--trusteeUserId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}',
            path_params={'trustorOrgId': trustor_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_orgauthorization_trustor_cloneduser(
        self,
        *,
        trustor_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClonedUser:
        """Creates a clone of the trustee user in the trustor org.

        PUT /api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeClonedUser:add, authorization:orgTrusteeUser:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustors--trustorOrgId--clonedusers--trusteeUserId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}',
            path_params={'trustorOrgId': trustor_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_orgauthorization_trustor_cloneduser(
        self,
        *,
        trustor_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Cloned User

        DELETE /api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeClonedUser:delete, authorization:orgTrusteeUser:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustors--trustorOrgId--clonedusers--trusteeUserId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}',
            path_params={'trustorOrgId': trustor_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustor_groups(
        self,
        *,
        trustor_org_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustGroupEntityListing:
        """The list of groups in the trustor organization (i.e. groups granted access).

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}/groups
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeGroup:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--groups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/groups',
            path_params={'trustorOrgId': trustor_org_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustor_group(
        self,
        *,
        trustor_org_id: str,
        trustor_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustGroup:
        """Get Trustee Group

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--groups--trustorGroupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}',
            path_params={'trustorOrgId': trustor_org_id, 'trustorGroupId': trustor_group_id},
            headers=headers,
            timeout=timeout,
        )

    def put_orgauthorization_trustor_group(
        self,
        *,
        trustor_org_id: str,
        trustor_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustGroup:
        """Add a Trustee Group to the trust.

        PUT /api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}
        OAuth Scopes: organization-authorization
        Permissions (ALL): authorization:orgTrusteeGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustors--trustorOrgId--groups--trustorGroupId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}',
            path_params={'trustorOrgId': trustor_org_id, 'trustorGroupId': trustor_group_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_orgauthorization_trustor_group(
        self,
        *,
        trustor_org_id: str,
        trustor_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Trustee Group

        DELETE /api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustors--trustorOrgId--groups--trustorGroupId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}',
            path_params={'trustorOrgId': trustor_org_id, 'trustorGroupId': trustor_group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustor_users(
        self,
        *,
        trustor_org_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustUserEntityListing:
        """The list of users in the trustor organization (i.e. users granted access).

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}/users
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeUser:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/users',
            path_params={'trustorOrgId': trustor_org_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_orgauthorization_trustor_user(
        self,
        *,
        trustor_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustUser:
        """Get Trustee User

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--users--trusteeUserId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}',
            path_params={'trustorOrgId': trustor_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_orgauthorization_trustor_user(
        self,
        *,
        trustor_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustUser:
        """Add a Trustee user to the trust.

        PUT /api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}
        OAuth Scopes: organization-authorization
        Permissions (ALL): authorization:orgTrusteeUser:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustors--trustorOrgId--users--trusteeUserId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}',
            path_params={'trustorOrgId': trustor_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_orgauthorization_trustor_user(
        self,
        *,
        trustor_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Trustee User

        DELETE /api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeUser:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustors--trustorOrgId--users--trusteeUserId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}',
            path_params={'trustorOrgId': trustor_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncOrganizationAuthorizationApi:
    """Asynchronous Organization Authorization API (46 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_orgauthorization_pairings(
        self,
        *,
        body: _schemas.TrustRequestCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustRequest:
        """A pairing id is created by the trustee and given to the trustor to create a trust.

        POST /api/v2/orgauthorization/pairings
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustee:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-pairings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/pairings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_pairing(
        self,
        *,
        pairing_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustRequest:
        """Get Pairing Info

        GET /api/v2/orgauthorization/pairings/{pairingId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustee:view, authorization:orgTrustor:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-pairings--pairingId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/pairings/{pairingId}',
            path_params={'pairingId': pairing_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustees(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustEntityListing:
        """The list of trustees for this organization (i.e. organizations granted access to this organization).

        GET /api/v2/orgauthorization/trustees
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustee:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_orgauthorization_trustees(
        self,
        *,
        body: _schemas.TrustCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trustee:
        """Create a new organization authorization trust. This is required to grant other organizations access to your organization.

        POST /api/v2/orgauthorization/trustees
        OAuth Scopes: organization-authorization
        Permissions (ALL): authorization:orgTrustee:add, authorization:orgTrusteeUser:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustees',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_orgauthorization_trustees_audits(
        self,
        *,
        body: _schemas.TrusteeAuditQueryRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryResponse:
        """Get Org Trustee Audits

        POST /api/v2/orgauthorization/trustees/audits
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:audit:view
        Query params: pageSize, pageNumber, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees-audits
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustees/audits',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustees_care(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrusteeReferenceList:
        """Get Customer Care organization ids.

        GET /api/v2/orgauthorization/trustees/care
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustee:view, authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees-care
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/care',
            headers=headers,
            timeout=timeout,
        )

    async def post_orgauthorization_trustees_care(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustEntityListing:
        """Create a new organization authorization trust with Customer Care. This is required to grant your regional Customer Care organization access to your organization.

        POST /api/v2/orgauthorization/trustees/care
        OAuth Scopes: organization-authorization
        Permissions (ALL): authorization:orgTrustee:add, authorization:orgTrusteeUser:add
        Query params: assignDefaultRole, autoExpire, assignFullAccess, allowTrustedUserAccess
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees-care
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustees/care',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustees_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trustee:
        """Get organization authorization trust with Customer Care, if one exists.

        GET /api/v2/orgauthorization/trustees/default
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustee:view, authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees-default
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/default',
            headers=headers,
            timeout=timeout,
        )

    async def post_orgauthorization_trustees_default(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trustee:
        """Create a new organization authorization trust with Customer Care. This is required to grant your regional Customer Care organization access to your organization.

        POST /api/v2/orgauthorization/trustees/default
        OAuth Scopes: organization-authorization
        Permissions (ALL): authorization:orgTrustee:add, authorization:orgTrusteeUser:add
        Query params: assignDefaultRole, autoExpire
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees-default
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustees/default',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustee(
        self,
        *,
        trustee_org_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trustee:
        """Get Org Trust

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustee:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}',
            path_params={'trusteeOrgId': trustee_org_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_orgauthorization_trustee(
        self,
        *,
        trustee_org_id: str,
        body: _schemas.TrustUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trustee:
        """Update Org Trust

        PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrustee:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}',
            path_params={'trusteeOrgId': trustee_org_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_orgauthorization_trustee(
        self,
        *,
        trustee_org_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Org Trust

        DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrustee:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}',
            path_params={'trusteeOrgId': trustee_org_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustee_clonedusers(
        self,
        *,
        trustee_org_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClonedUserEntityListing:
        """The list of cloned users from the trustee organization (i.e. users with a native user record).

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/clonedusers
        OAuth Scopes: users, users:readonly
        Permissions (ANY): directory:user:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--clonedusers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/clonedusers',
            path_params={'trusteeOrgId': trustee_org_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_orgauthorization_trustee_cloneduser(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes cloned user

        DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/clonedusers/{trusteeUserId}
        OAuth Scopes: users
        Permissions (ANY): directory:user:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--clonedusers--trusteeUserId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/clonedusers/{trusteeUserId}',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustee_groups(
        self,
        *,
        trustee_org_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustGroupEntityListing:
        """The list of trustee groups for this organization (i.e. groups granted access to this organization).

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeGroup:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--groups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups',
            path_params={'trusteeOrgId': trustee_org_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_orgauthorization_trustee_groups(
        self,
        *,
        trustee_org_id: str,
        body: _schemas.TrustMemberCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustGroup:
        """Add a group to the trust.

        POST /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees--trusteeOrgId--groups
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups',
            path_params={'trusteeOrgId': trustee_org_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustee_group(
        self,
        *,
        trustee_org_id: str,
        trustee_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustGroup:
        """Get Trustee Group

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeGroupId': trustee_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_orgauthorization_trustee_group(
        self,
        *,
        trustee_org_id: str,
        trustee_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Trustee Group

        DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeGroupId': trustee_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_orgauthorization_trustee_group_roledivisions(
        self,
        *,
        trustee_org_id: str,
        trustee_group_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Update Trustee Group Roles

        PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roledivisions
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId--roledivisions
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roledivisions',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeGroupId': trustee_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustee_group_roles(
        self,
        *,
        trustee_org_id: str,
        trustee_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Get Trustee Group Roles

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId--roles
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeGroupId': trustee_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_orgauthorization_trustee_group_roles(
        self,
        *,
        trustee_org_id: str,
        trustee_group_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Update Trustee Group Roles

        PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId--roles
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeGroupId': trustee_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_orgauthorization_trustee_group_roles(
        self,
        *,
        trustee_org_id: str,
        trustee_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Trustee Group Roles

        DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--groups--trusteeGroupId--roles
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/groups/{trusteeGroupId}/roles',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeGroupId': trustee_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustee_users(
        self,
        *,
        trustee_org_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustUserEntityListing:
        """The list of trustee users for this organization (i.e. users granted access to this organization).

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/users
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeUser:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users',
            path_params={'trusteeOrgId': trustee_org_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_orgauthorization_trustee_users(
        self,
        *,
        trustee_org_id: str,
        body: _schemas.TrustMemberCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustUser:
        """Add a user to the trust.

        POST /api/v2/orgauthorization/trustees/{trusteeOrgId}/users
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeUser:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustees--trusteeOrgId--users
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users',
            path_params={'trusteeOrgId': trustee_org_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustee_user(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustUser:
        """Get Trustee User

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_orgauthorization_trustee_user(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Trustee User

        DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeUser:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_orgauthorization_trustee_user_roledivisions(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        body: _schemas.RoleDivisionGrants | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Update Trustee User Roles

        PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roledivisions
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeUser:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId--roledivisions
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roledivisions',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustee_user_roles(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Get Trustee User Roles

        GET /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId--roles
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_orgauthorization_trustee_user_roles(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserAuthorization:
        """Update Trustee User Roles

        PUT /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeUser:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId--roles
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_orgauthorization_trustee_user_roles(
        self,
        *,
        trustee_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Trustee User Roles

        DELETE /api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeUser:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustees--trusteeOrgId--users--trusteeUserId--roles
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustees/{trusteeOrgId}/users/{trusteeUserId}/roles',
            path_params={'trusteeOrgId': trustee_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_orgauthorization_trustor_audits(
        self,
        *,
        body: _schemas.TrustorAuditQueryRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AuditQueryResponse:
        """Get Org Trustor Audits

        POST /api/v2/orgauthorization/trustor/audits
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:audit:view
        Query params: pageSize, pageNumber, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-orgauthorization-trustor-audits
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/orgauthorization/trustor/audits',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustors(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustorEntityListing:
        """The list of organizations that have authorized/trusted your organization.

        GET /api/v2/orgauthorization/trustors
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustor:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustor(
        self,
        *,
        trustor_org_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trustor:
        """Get Org Trust

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrustor:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}',
            path_params={'trustorOrgId': trustor_org_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_orgauthorization_trustor(
        self,
        *,
        trustor_org_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Org Trust

        DELETE /api/v2/orgauthorization/trustors/{trustorOrgId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrustor:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustors--trustorOrgId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}',
            path_params={'trustorOrgId': trustor_org_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustor_clonedusers(
        self,
        *,
        trustor_org_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClonedUserEntityListing:
        """The list of cloned users in the trustor organization (i.e. users with a native user record).

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeClonedUser:view, authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--clonedusers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers',
            path_params={'trustorOrgId': trustor_org_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustor_cloneduser(
        self,
        *,
        trustor_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClonedUser:
        """Get Cloned User

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeClonedUser:view, authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--clonedusers--trusteeUserId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}',
            path_params={'trustorOrgId': trustor_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_orgauthorization_trustor_cloneduser(
        self,
        *,
        trustor_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClonedUser:
        """Creates a clone of the trustee user in the trustor org.

        PUT /api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeClonedUser:add, authorization:orgTrusteeUser:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustors--trustorOrgId--clonedusers--trusteeUserId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}',
            path_params={'trustorOrgId': trustor_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_orgauthorization_trustor_cloneduser(
        self,
        *,
        trustor_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Cloned User

        DELETE /api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeClonedUser:delete, authorization:orgTrusteeUser:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustors--trustorOrgId--clonedusers--trusteeUserId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/clonedusers/{trusteeUserId}',
            path_params={'trustorOrgId': trustor_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustor_groups(
        self,
        *,
        trustor_org_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustGroupEntityListing:
        """The list of groups in the trustor organization (i.e. groups granted access).

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}/groups
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeGroup:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--groups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/groups',
            path_params={'trustorOrgId': trustor_org_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustor_group(
        self,
        *,
        trustor_org_id: str,
        trustor_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustGroup:
        """Get Trustee Group

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--groups--trustorGroupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}',
            path_params={'trustorOrgId': trustor_org_id, 'trustorGroupId': trustor_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_orgauthorization_trustor_group(
        self,
        *,
        trustor_org_id: str,
        trustor_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustGroup:
        """Add a Trustee Group to the trust.

        PUT /api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}
        OAuth Scopes: organization-authorization
        Permissions (ALL): authorization:orgTrusteeGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustors--trustorOrgId--groups--trustorGroupId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}',
            path_params={'trustorOrgId': trustor_org_id, 'trustorGroupId': trustor_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_orgauthorization_trustor_group(
        self,
        *,
        trustor_org_id: str,
        trustor_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Trustee Group

        DELETE /api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustors--trustorOrgId--groups--trustorGroupId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/groups/{trustorGroupId}',
            path_params={'trustorOrgId': trustor_org_id, 'trustorGroupId': trustor_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustor_users(
        self,
        *,
        trustor_org_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustUserEntityListing:
        """The list of users in the trustor organization (i.e. users granted access).

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}/users
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeUser:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/users',
            path_params={'trustorOrgId': trustor_org_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_orgauthorization_trustor_user(
        self,
        *,
        trustor_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustUser:
        """Get Trustee User

        GET /api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}
        OAuth Scopes: organization-authorization, organization-authorization:readonly
        Permissions (ANY): authorization:orgTrusteeUser:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orgauthorization-trustors--trustorOrgId--users--trusteeUserId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}',
            path_params={'trustorOrgId': trustor_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_orgauthorization_trustor_user(
        self,
        *,
        trustor_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrustUser:
        """Add a Trustee user to the trust.

        PUT /api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}
        OAuth Scopes: organization-authorization
        Permissions (ALL): authorization:orgTrusteeUser:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orgauthorization-trustors--trustorOrgId--users--trusteeUserId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}',
            path_params={'trustorOrgId': trustor_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_orgauthorization_trustor_user(
        self,
        *,
        trustor_org_id: str,
        trustee_user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Trustee User

        DELETE /api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}
        OAuth Scopes: organization-authorization
        Permissions (ANY): authorization:orgTrusteeUser:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orgauthorization-trustors--trustorOrgId--users--trusteeUserId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/orgauthorization/trustors/{trustorOrgId}/users/{trusteeUserId}',
            path_params={'trustorOrgId': trustor_org_id, 'trusteeUserId': trustee_user_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['OrganizationAuthorizationApi', 'AsyncOrganizationAuthorizationApi']
