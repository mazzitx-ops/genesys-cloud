"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Organization (organization) — 19 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class OrganizationApi:
    """Synchronous Organization API (19 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_fieldconfig(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FieldConfig:
        """Fetch field config for an entity type

        GET /api/v2/fieldconfig
        OAuth Scopes: users, users:readonly
        Query params: type
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fieldconfig
        """
        return self._http.request(
            method='GET',
            path='/api/v2/fieldconfig',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_organizations_authentication_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrgAuthSettings:
        """Gets the organization's settings

        GET /api/v2/organizations/authentication/settings
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-authentication-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/organizations/authentication/settings',
            headers=headers,
            timeout=timeout,
        )

    def patch_organizations_authentication_settings(
        self,
        *,
        body: _schemas.OrgAuthSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrgAuthSettings:
        """Update the organization's settings

        PATCH /api/v2/organizations/authentication/settings
        OAuth Scopes: organization
        Permissions (ANY): directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-organizations-authentication-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/organizations/authentication/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_organizations_embeddedintegration(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmbeddedIntegration:
        """Get the list of domains that will be allowed to embed PureCloud applications

        GET /api/v2/organizations/embeddedintegration
        OAuth Scopes: organization, organization:readonly
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-embeddedintegration
        """
        return self._http.request(
            method='GET',
            path='/api/v2/organizations/embeddedintegration',
            headers=headers,
            timeout=timeout,
        )

    def put_organizations_embeddedintegration(
        self,
        *,
        body: _schemas.EmbeddedIntegration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmbeddedIntegration:
        """Update the list of domains that will be allowed to embed PureCloud applications

        PUT /api/v2/organizations/embeddedintegration
        OAuth Scopes: organization
        Permissions (ANY): directory:organization:admin
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-organizations-embeddedintegration
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/organizations/embeddedintegration',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_organizations_feature(
        self,
        *,
        feature_name: _t.Literal['realtimeCIC', 'purecloud', 'hipaa', 'ucEnabled', 'pci', 'purecloudVoice', 'xmppFederation', 'chat', 'informalPhotos', 'directory', 'contactCenter', 'unifiedCommunications', 'custserv'],
        body: _schemas.FeatureState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationFeatures:
        """Update organization

        PATCH /api/v2/organizations/features/{featureName}
        OAuth Scopes: organization
        Permissions (ANY): directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-organizations-features--featureName-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/organizations/features/{featureName}',
            path_params={'featureName': feature_name},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_organizations_ipaddressauthentication(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IpAddressAuthentication:
        """Get organization IP address whitelist settings

        GET /api/v2/organizations/ipaddressauthentication
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): directory:organization:admin
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-ipaddressauthentication
        """
        return self._http.request(
            method='GET',
            path='/api/v2/organizations/ipaddressauthentication',
            headers=headers,
            timeout=timeout,
        )

    def put_organizations_ipaddressauthentication(
        self,
        *,
        body: _schemas.IpAddressAuthentication | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IpAddressAuthentication:
        """Update organization IP address whitelist settings

        PUT /api/v2/organizations/ipaddressauthentication
        OAuth Scopes: organization
        Permissions (ANY): directory:organization:admin
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-organizations-ipaddressauthentication
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/organizations/ipaddressauthentication',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_organizations_limits_changerequests(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LimitChangeRequestsEntityListing:
        """Get the available limit change requests

        GET /api/v2/organizations/limits/changerequests
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): limits:organization:view
        Query params: after, before, status, pageSize, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-changerequests
        """
        return self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/changerequests',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_organizations_limits_changerequest(
        self,
        *,
        request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LimitChangeRequestDetails:
        """Get a limit change request

        GET /api/v2/organizations/limits/changerequests/{requestId}
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): limits:organization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-changerequests--requestId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/changerequests/{requestId}',
            path_params={'requestId': request_id},
            headers=headers,
            timeout=timeout,
        )

    def get_organizations_limits_docs(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LimitDocumentation:
        """Get limit documentation

        GET /api/v2/organizations/limits/docs
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-docs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/docs',
            headers=headers,
            timeout=timeout,
        )

    def get_organizations_limits_docs_freetrial(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FreeTrialLimitDocs:
        """Get free trial limit documentation

        GET /api/v2/organizations/limits/docs/freetrial
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-docs-freetrial
        """
        return self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/docs/freetrial',
            headers=headers,
            timeout=timeout,
        )

    def get_organizations_limits_namespaces(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PagedNamespaceListing:
        """Get the available limit namespaces

        GET /api/v2/organizations/limits/namespaces
        OAuth Scopes: organization, organization:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-namespaces
        """
        return self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/namespaces',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_organizations_limits_namespace(
        self,
        *,
        namespace_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LimitsEntityListing:
        """Get the effective limits in a namespace for an organization

        GET /api/v2/organizations/limits/namespaces/{namespaceName}
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-namespaces--namespaceName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/namespaces/{namespaceName}',
            path_params={'namespaceName': namespace_name},
            headers=headers,
            timeout=timeout,
        )

    def get_organizations_limits_namespace_defaults(
        self,
        *,
        namespace_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LimitsEntityListing:
        """Get the default limits in a namespace for an organization

        GET /api/v2/organizations/limits/namespaces/{namespaceName}/defaults
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-namespaces--namespaceName--defaults
        """
        return self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/namespaces/{namespaceName}/defaults',
            path_params={'namespaceName': namespace_name},
            headers=headers,
            timeout=timeout,
        )

    def get_organizations_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Organization:
        """Get organization.

        GET /api/v2/organizations/me
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/organizations/me',
            headers=headers,
            timeout=timeout,
        )

    def put_organizations_me(
        self,
        *,
        body: _schemas.Organization | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Organization:
        """Update organization.

        PUT /api/v2/organizations/me
        OAuth Scopes: organization
        Permissions (ANY): directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-organizations-me
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/organizations/me',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_organizations_whitelist(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrgWhitelistSettings:
        """This route is deprecated, please use /api/v2/organizations/authentication/settings instead

        GET /api/v2/organizations/whitelist
        OAuth Scopes: organization, organization:readonly
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-whitelist
        """
        return self._http.request(
            method='GET',
            path='/api/v2/organizations/whitelist',
            headers=headers,
            timeout=timeout,
        )

    def put_organizations_whitelist(
        self,
        *,
        body: _schemas.OrgWhitelistSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrgWhitelistSettings:
        """This route is deprecated, please use /api/v2/organizations/authentication/settings instead

        PUT /api/v2/organizations/whitelist
        OAuth Scopes: organization
        Permissions (ANY): directory:organization:admin
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-organizations-whitelist
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/organizations/whitelist',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncOrganizationApi:
    """Asynchronous Organization API (19 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_fieldconfig(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FieldConfig:
        """Fetch field config for an entity type

        GET /api/v2/fieldconfig
        OAuth Scopes: users, users:readonly
        Query params: type
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fieldconfig
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/fieldconfig',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_organizations_authentication_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrgAuthSettings:
        """Gets the organization's settings

        GET /api/v2/organizations/authentication/settings
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-authentication-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/organizations/authentication/settings',
            headers=headers,
            timeout=timeout,
        )

    async def patch_organizations_authentication_settings(
        self,
        *,
        body: _schemas.OrgAuthSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrgAuthSettings:
        """Update the organization's settings

        PATCH /api/v2/organizations/authentication/settings
        OAuth Scopes: organization
        Permissions (ANY): directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-organizations-authentication-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/organizations/authentication/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_organizations_embeddedintegration(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmbeddedIntegration:
        """Get the list of domains that will be allowed to embed PureCloud applications

        GET /api/v2/organizations/embeddedintegration
        OAuth Scopes: organization, organization:readonly
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-embeddedintegration
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/organizations/embeddedintegration',
            headers=headers,
            timeout=timeout,
        )

    async def put_organizations_embeddedintegration(
        self,
        *,
        body: _schemas.EmbeddedIntegration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmbeddedIntegration:
        """Update the list of domains that will be allowed to embed PureCloud applications

        PUT /api/v2/organizations/embeddedintegration
        OAuth Scopes: organization
        Permissions (ANY): directory:organization:admin
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-organizations-embeddedintegration
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/organizations/embeddedintegration',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_organizations_feature(
        self,
        *,
        feature_name: _t.Literal['realtimeCIC', 'purecloud', 'hipaa', 'ucEnabled', 'pci', 'purecloudVoice', 'xmppFederation', 'chat', 'informalPhotos', 'directory', 'contactCenter', 'unifiedCommunications', 'custserv'],
        body: _schemas.FeatureState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationFeatures:
        """Update organization

        PATCH /api/v2/organizations/features/{featureName}
        OAuth Scopes: organization
        Permissions (ANY): directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-organizations-features--featureName-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/organizations/features/{featureName}',
            path_params={'featureName': feature_name},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_organizations_ipaddressauthentication(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IpAddressAuthentication:
        """Get organization IP address whitelist settings

        GET /api/v2/organizations/ipaddressauthentication
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): directory:organization:admin
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-ipaddressauthentication
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/organizations/ipaddressauthentication',
            headers=headers,
            timeout=timeout,
        )

    async def put_organizations_ipaddressauthentication(
        self,
        *,
        body: _schemas.IpAddressAuthentication | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IpAddressAuthentication:
        """Update organization IP address whitelist settings

        PUT /api/v2/organizations/ipaddressauthentication
        OAuth Scopes: organization
        Permissions (ANY): directory:organization:admin
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-organizations-ipaddressauthentication
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/organizations/ipaddressauthentication',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_organizations_limits_changerequests(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LimitChangeRequestsEntityListing:
        """Get the available limit change requests

        GET /api/v2/organizations/limits/changerequests
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): limits:organization:view
        Query params: after, before, status, pageSize, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-changerequests
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/changerequests',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_organizations_limits_changerequest(
        self,
        *,
        request_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LimitChangeRequestDetails:
        """Get a limit change request

        GET /api/v2/organizations/limits/changerequests/{requestId}
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): limits:organization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-changerequests--requestId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/changerequests/{requestId}',
            path_params={'requestId': request_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_organizations_limits_docs(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LimitDocumentation:
        """Get limit documentation

        GET /api/v2/organizations/limits/docs
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-docs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/docs',
            headers=headers,
            timeout=timeout,
        )

    async def get_organizations_limits_docs_freetrial(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FreeTrialLimitDocs:
        """Get free trial limit documentation

        GET /api/v2/organizations/limits/docs/freetrial
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-docs-freetrial
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/docs/freetrial',
            headers=headers,
            timeout=timeout,
        )

    async def get_organizations_limits_namespaces(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PagedNamespaceListing:
        """Get the available limit namespaces

        GET /api/v2/organizations/limits/namespaces
        OAuth Scopes: organization, organization:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-namespaces
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/namespaces',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_organizations_limits_namespace(
        self,
        *,
        namespace_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LimitsEntityListing:
        """Get the effective limits in a namespace for an organization

        GET /api/v2/organizations/limits/namespaces/{namespaceName}
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-namespaces--namespaceName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/namespaces/{namespaceName}',
            path_params={'namespaceName': namespace_name},
            headers=headers,
            timeout=timeout,
        )

    async def get_organizations_limits_namespace_defaults(
        self,
        *,
        namespace_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LimitsEntityListing:
        """Get the default limits in a namespace for an organization

        GET /api/v2/organizations/limits/namespaces/{namespaceName}/defaults
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-limits-namespaces--namespaceName--defaults
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/organizations/limits/namespaces/{namespaceName}/defaults',
            path_params={'namespaceName': namespace_name},
            headers=headers,
            timeout=timeout,
        )

    async def get_organizations_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Organization:
        """Get organization.

        GET /api/v2/organizations/me
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/organizations/me',
            headers=headers,
            timeout=timeout,
        )

    async def put_organizations_me(
        self,
        *,
        body: _schemas.Organization | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Organization:
        """Update organization.

        PUT /api/v2/organizations/me
        OAuth Scopes: organization
        Permissions (ANY): directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-organizations-me
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/organizations/me',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_organizations_whitelist(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrgWhitelistSettings:
        """This route is deprecated, please use /api/v2/organizations/authentication/settings instead

        GET /api/v2/organizations/whitelist
        OAuth Scopes: organization, organization:readonly
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-organizations-whitelist
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/organizations/whitelist',
            headers=headers,
            timeout=timeout,
        )

    async def put_organizations_whitelist(
        self,
        *,
        body: _schemas.OrgWhitelistSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrgWhitelistSettings:
        """This route is deprecated, please use /api/v2/organizations/authentication/settings instead

        PUT /api/v2/organizations/whitelist
        OAuth Scopes: organization
        Permissions (ANY): directory:organization:admin
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-organizations-whitelist
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/organizations/whitelist',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['OrganizationApi', 'AsyncOrganizationApi']
