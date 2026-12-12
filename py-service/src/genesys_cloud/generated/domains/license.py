"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: License (license) — 9 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class LicenseApi:
    """Synchronous License API (9 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_license_definitions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.LicenseDefinition]:
        """Get all PureCloud license definitions available for the organization.

        GET /api/v2/license/definitions
        OAuth Scopes: license, license:readonly
        Permissions (ANY): authorization:grant:add, authorization:license:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-definitions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/license/definitions',
            headers=headers,
            timeout=timeout,
        )

    def get_license_definition(
        self,
        *,
        license_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LicenseDefinition:
        """Get PureCloud license definition.

        GET /api/v2/license/definitions/{licenseId}
        OAuth Scopes: license, license:readonly
        Permissions (ANY): authorization:grant:add, authorization:license:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-definitions--licenseId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/license/definitions/{licenseId}',
            path_params={'licenseId': license_id},
            headers=headers,
            timeout=timeout,
        )

    def post_license_infer(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[str]:
        """Get a list of licenses inferred based on a list of roleIds

        POST /api/v2/license/infer
        OAuth Scopes: license, license:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-license-infer
        """
        return self._http.request(
            method='POST',
            path='/api/v2/license/infer',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_license_organization(
        self,
        *,
        body: _schemas.LicenseBatchAssignmentRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.LicenseUpdateStatus]:
        """Update the organization's license assignments in a batch.

        POST /api/v2/license/organization
        OAuth Scopes: license
        Permissions (ANY): authorization:grant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-license-organization
        """
        return self._http.request(
            method='POST',
            path='/api/v2/license/organization',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_license_toggle(
        self,
        *,
        feature_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LicenseOrgToggle:
        """Deprecated - no alternative required. This operation will always return 'true' for requested toggles

        GET /api/v2/license/toggles/{featureName}
        OAuth Scopes: license, license:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-toggles--featureName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/license/toggles/{featureName}',
            path_params={'featureName': feature_name},
            headers=headers,
            timeout=timeout,
        )

    def post_license_toggle(
        self,
        *,
        feature_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LicenseOrgToggle:
        """Deprecated. No alternative required - this endpoint has no effect

        POST /api/v2/license/toggles/{featureName}
        OAuth Scopes: license
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-license-toggles--featureName-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/license/toggles/{featureName}',
            path_params={'featureName': feature_name},
            headers=headers,
            timeout=timeout,
        )

    def get_license_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserLicensesEntityListing:
        """Get a page of users and their licenses

        GET /api/v2/license/users
        OAuth Scopes: license, license:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-users
        """
        return self._http.request(
            method='GET',
            path='/api/v2/license/users',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_license_users(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Fetch user licenses in a batch.

        POST /api/v2/license/users
        OAuth Scopes: license, license:readonly
        Permissions (ANY): authorization:grant:add, authorization:license:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-license-users
        """
        return self._http.request(
            method='POST',
            path='/api/v2/license/users',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_license_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LicenseUser:
        """Get licenses for specified user.

        GET /api/v2/license/users/{userId}
        OAuth Scopes: license, license:readonly
        Permissions (ANY): authorization:grant:add, authorization:license:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-users--userId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/license/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncLicenseApi:
    """Asynchronous License API (9 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_license_definitions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.LicenseDefinition]:
        """Get all PureCloud license definitions available for the organization.

        GET /api/v2/license/definitions
        OAuth Scopes: license, license:readonly
        Permissions (ANY): authorization:grant:add, authorization:license:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-definitions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/license/definitions',
            headers=headers,
            timeout=timeout,
        )

    async def get_license_definition(
        self,
        *,
        license_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LicenseDefinition:
        """Get PureCloud license definition.

        GET /api/v2/license/definitions/{licenseId}
        OAuth Scopes: license, license:readonly
        Permissions (ANY): authorization:grant:add, authorization:license:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-definitions--licenseId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/license/definitions/{licenseId}',
            path_params={'licenseId': license_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_license_infer(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[str]:
        """Get a list of licenses inferred based on a list of roleIds

        POST /api/v2/license/infer
        OAuth Scopes: license, license:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-license-infer
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/license/infer',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_license_organization(
        self,
        *,
        body: _schemas.LicenseBatchAssignmentRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.LicenseUpdateStatus]:
        """Update the organization's license assignments in a batch.

        POST /api/v2/license/organization
        OAuth Scopes: license
        Permissions (ANY): authorization:grant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-license-organization
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/license/organization',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_license_toggle(
        self,
        *,
        feature_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LicenseOrgToggle:
        """Deprecated - no alternative required. This operation will always return 'true' for requested toggles

        GET /api/v2/license/toggles/{featureName}
        OAuth Scopes: license, license:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-toggles--featureName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/license/toggles/{featureName}',
            path_params={'featureName': feature_name},
            headers=headers,
            timeout=timeout,
        )

    async def post_license_toggle(
        self,
        *,
        feature_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LicenseOrgToggle:
        """Deprecated. No alternative required - this endpoint has no effect

        POST /api/v2/license/toggles/{featureName}
        OAuth Scopes: license
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-license-toggles--featureName-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/license/toggles/{featureName}',
            path_params={'featureName': feature_name},
            headers=headers,
            timeout=timeout,
        )

    async def get_license_users(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserLicensesEntityListing:
        """Get a page of users and their licenses

        GET /api/v2/license/users
        OAuth Scopes: license, license:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-users
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/license/users',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_license_users(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Fetch user licenses in a batch.

        POST /api/v2/license/users
        OAuth Scopes: license, license:readonly
        Permissions (ANY): authorization:grant:add, authorization:license:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-license-users
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/license/users',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_license_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LicenseUser:
        """Get licenses for specified user.

        GET /api/v2/license/users/{userId}
        OAuth Scopes: license, license:readonly
        Permissions (ANY): authorization:grant:add, authorization:license:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-license-users--userId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/license/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['LicenseApi', 'AsyncLicenseApi']
