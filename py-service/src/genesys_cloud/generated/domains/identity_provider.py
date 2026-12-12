"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Identity Provider (identity-provider) — 38 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class IdentityProviderApi:
    """Synchronous Identity Provider API (38 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_identityproviders(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProviderEntityListing:
        """The list of identity providers

        GET /api/v2/identityproviders
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders',
            headers=headers,
            timeout=timeout,
        )

    def post_identityproviders(
        self,
        *,
        body: _schemas.CustomProvider | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomProvider:
        """Create Identity Provider

        POST /api/v2/identityproviders
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-identityproviders
        """
        return self._http.request(
            method='POST',
            path='/api/v2/identityproviders',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_identityproviders_adfs(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ADFS:
        """Get ADFS Identity Provider

        GET /api/v2/identityproviders/adfs
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-adfs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders/adfs',
            headers=headers,
            timeout=timeout,
        )

    def put_identityproviders_adfs(
        self,
        *,
        body: _schemas.ADFS | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create ADFS Identity Provider

        PUT /api/v2/identityproviders/adfs
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-adfs
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/adfs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_identityproviders_adfs(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete ADFS Identity Provider

        DELETE /api/v2/identityproviders/adfs
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-adfs
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/adfs',
            headers=headers,
            timeout=timeout,
        )

    def get_identityproviders_cic(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerInteractionCenter:
        """Get Customer Interaction Center (CIC) Identity Provider

        GET /api/v2/identityproviders/cic
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-cic
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders/cic',
            headers=headers,
            timeout=timeout,
        )

    def put_identityproviders_cic(
        self,
        *,
        body: _schemas.CustomerInteractionCenter | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create Customer Interaction Center (CIC) Identity Provider

        PUT /api/v2/identityproviders/cic
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-cic
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/cic',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_identityproviders_cic(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete Customer Interaction Center (CIC) Identity Provider

        DELETE /api/v2/identityproviders/cic
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-cic
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/cic',
            headers=headers,
            timeout=timeout,
        )

    def get_identityproviders_generic(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GenericSAML:
        """Get Generic SAML Identity Provider

        GET /api/v2/identityproviders/generic
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-generic
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders/generic',
            headers=headers,
            timeout=timeout,
        )

    def put_identityproviders_generic(
        self,
        *,
        body: _schemas.GenericSAML | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create Generic SAML Identity Provider

        PUT /api/v2/identityproviders/generic
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-generic
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/generic',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_identityproviders_generic(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete Generic SAML Identity Provider

        DELETE /api/v2/identityproviders/generic
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-generic
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/generic',
            headers=headers,
            timeout=timeout,
        )

    def get_identityproviders_gsuite(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GSuite:
        """Get G Suite Identity Provider

        GET /api/v2/identityproviders/gsuite
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-gsuite
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders/gsuite',
            headers=headers,
            timeout=timeout,
        )

    def put_identityproviders_gsuite(
        self,
        *,
        body: _schemas.GSuite | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create G Suite Identity Provider

        PUT /api/v2/identityproviders/gsuite
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-gsuite
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/gsuite',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_identityproviders_gsuite(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete G Suite Identity Provider

        DELETE /api/v2/identityproviders/gsuite
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-gsuite
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/gsuite',
            headers=headers,
            timeout=timeout,
        )

    def get_identityproviders_identitynow(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityNow:
        """Get IdentityNow Provider

        GET /api/v2/identityproviders/identitynow
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-identitynow
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders/identitynow',
            headers=headers,
            timeout=timeout,
        )

    def put_identityproviders_identitynow(
        self,
        *,
        body: _schemas.IdentityNow | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityNow:
        """Update/Create IdentityNow Provider

        PUT /api/v2/identityproviders/identitynow
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-identitynow
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/identitynow',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_identityproviders_identitynow(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete IdentityNow Provider

        DELETE /api/v2/identityproviders/identitynow
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-identitynow
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/identitynow',
            headers=headers,
            timeout=timeout,
        )

    def get_identityproviders_okta(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Okta:
        """Get Okta Identity Provider

        GET /api/v2/identityproviders/okta
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-okta
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders/okta',
            headers=headers,
            timeout=timeout,
        )

    def put_identityproviders_okta(
        self,
        *,
        body: _schemas.Okta | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create Okta Identity Provider

        PUT /api/v2/identityproviders/okta
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-okta
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/okta',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_identityproviders_okta(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete Okta Identity Provider

        DELETE /api/v2/identityproviders/okta
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-okta
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/okta',
            headers=headers,
            timeout=timeout,
        )

    def get_identityproviders_onelogin(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OneLogin:
        """Get OneLogin Identity Provider

        GET /api/v2/identityproviders/onelogin
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-onelogin
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders/onelogin',
            headers=headers,
            timeout=timeout,
        )

    def put_identityproviders_onelogin(
        self,
        *,
        body: _schemas.OneLogin | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create OneLogin Identity Provider

        PUT /api/v2/identityproviders/onelogin
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-onelogin
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/onelogin',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_identityproviders_onelogin(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete OneLogin Identity Provider

        DELETE /api/v2/identityproviders/onelogin
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-onelogin
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/onelogin',
            headers=headers,
            timeout=timeout,
        )

    def get_identityproviders_ping(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PingIdentity:
        """Get Ping Identity Provider

        GET /api/v2/identityproviders/ping
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-ping
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders/ping',
            headers=headers,
            timeout=timeout,
        )

    def put_identityproviders_ping(
        self,
        *,
        body: _schemas.PingIdentity | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create Ping Identity Provider

        PUT /api/v2/identityproviders/ping
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-ping
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/ping',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_identityproviders_ping(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete Ping Identity Provider

        DELETE /api/v2/identityproviders/ping
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-ping
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/ping',
            headers=headers,
            timeout=timeout,
        )

    def get_identityproviders_purecloud(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PureCloud:
        """Get PureCloud Identity Provider

        GET /api/v2/identityproviders/purecloud
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-purecloud
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders/purecloud',
            headers=headers,
            timeout=timeout,
        )

    def put_identityproviders_purecloud(
        self,
        *,
        body: _schemas.PureCloud | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create PureCloud Identity Provider

        PUT /api/v2/identityproviders/purecloud
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-purecloud
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/purecloud',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_identityproviders_purecloud(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete PureCloud Identity Provider

        DELETE /api/v2/identityproviders/purecloud
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-purecloud
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/purecloud',
            headers=headers,
            timeout=timeout,
        )

    def get_identityproviders_pureengage(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PureEngage:
        """Get PureEngage Identity Provider

        GET /api/v2/identityproviders/pureengage
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-pureengage
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders/pureengage',
            headers=headers,
            timeout=timeout,
        )

    def put_identityproviders_pureengage(
        self,
        *,
        body: _schemas.PureEngage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create PureEngage Identity Provider

        PUT /api/v2/identityproviders/pureengage
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-pureengage
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/pureengage',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_identityproviders_pureengage(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete PureEngage Identity Provider

        DELETE /api/v2/identityproviders/pureengage
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-pureengage
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/pureengage',
            headers=headers,
            timeout=timeout,
        )

    def get_identityproviders_salesforce(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Salesforce:
        """Get Salesforce Identity Provider

        GET /api/v2/identityproviders/salesforce
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-salesforce
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders/salesforce',
            headers=headers,
            timeout=timeout,
        )

    def put_identityproviders_salesforce(
        self,
        *,
        body: _schemas.Salesforce | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create Salesforce Identity Provider

        PUT /api/v2/identityproviders/salesforce
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-salesforce
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/salesforce',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_identityproviders_salesforce(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete Salesforce Identity Provider

        DELETE /api/v2/identityproviders/salesforce
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-salesforce
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/salesforce',
            headers=headers,
            timeout=timeout,
        )

    def get_identityprovider(
        self,
        *,
        provider_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomProvider:
        """Get Identity Provider

        GET /api/v2/identityproviders/{providerId}
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders--providerId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/identityproviders/{providerId}',
            path_params={'providerId': provider_id},
            headers=headers,
            timeout=timeout,
        )

    def put_identityprovider(
        self,
        *,
        provider_id: str,
        body: _schemas.CustomProvider | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomProvider:
        """Update Identity Provider

        PUT /api/v2/identityproviders/{providerId}
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders--providerId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/{providerId}',
            path_params={'providerId': provider_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_identityprovider(
        self,
        *,
        provider_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Identity Provider

        DELETE /api/v2/identityproviders/{providerId}
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders--providerId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/{providerId}',
            path_params={'providerId': provider_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncIdentityProviderApi:
    """Asynchronous Identity Provider API (38 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_identityproviders(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProviderEntityListing:
        """The list of identity providers

        GET /api/v2/identityproviders
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders',
            headers=headers,
            timeout=timeout,
        )

    async def post_identityproviders(
        self,
        *,
        body: _schemas.CustomProvider | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomProvider:
        """Create Identity Provider

        POST /api/v2/identityproviders
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-identityproviders
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/identityproviders',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_identityproviders_adfs(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ADFS:
        """Get ADFS Identity Provider

        GET /api/v2/identityproviders/adfs
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-adfs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders/adfs',
            headers=headers,
            timeout=timeout,
        )

    async def put_identityproviders_adfs(
        self,
        *,
        body: _schemas.ADFS | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create ADFS Identity Provider

        PUT /api/v2/identityproviders/adfs
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-adfs
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/adfs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_identityproviders_adfs(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete ADFS Identity Provider

        DELETE /api/v2/identityproviders/adfs
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-adfs
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/adfs',
            headers=headers,
            timeout=timeout,
        )

    async def get_identityproviders_cic(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerInteractionCenter:
        """Get Customer Interaction Center (CIC) Identity Provider

        GET /api/v2/identityproviders/cic
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-cic
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders/cic',
            headers=headers,
            timeout=timeout,
        )

    async def put_identityproviders_cic(
        self,
        *,
        body: _schemas.CustomerInteractionCenter | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create Customer Interaction Center (CIC) Identity Provider

        PUT /api/v2/identityproviders/cic
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-cic
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/cic',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_identityproviders_cic(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete Customer Interaction Center (CIC) Identity Provider

        DELETE /api/v2/identityproviders/cic
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-cic
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/cic',
            headers=headers,
            timeout=timeout,
        )

    async def get_identityproviders_generic(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GenericSAML:
        """Get Generic SAML Identity Provider

        GET /api/v2/identityproviders/generic
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-generic
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders/generic',
            headers=headers,
            timeout=timeout,
        )

    async def put_identityproviders_generic(
        self,
        *,
        body: _schemas.GenericSAML | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create Generic SAML Identity Provider

        PUT /api/v2/identityproviders/generic
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-generic
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/generic',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_identityproviders_generic(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete Generic SAML Identity Provider

        DELETE /api/v2/identityproviders/generic
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-generic
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/generic',
            headers=headers,
            timeout=timeout,
        )

    async def get_identityproviders_gsuite(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GSuite:
        """Get G Suite Identity Provider

        GET /api/v2/identityproviders/gsuite
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-gsuite
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders/gsuite',
            headers=headers,
            timeout=timeout,
        )

    async def put_identityproviders_gsuite(
        self,
        *,
        body: _schemas.GSuite | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create G Suite Identity Provider

        PUT /api/v2/identityproviders/gsuite
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-gsuite
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/gsuite',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_identityproviders_gsuite(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete G Suite Identity Provider

        DELETE /api/v2/identityproviders/gsuite
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-gsuite
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/gsuite',
            headers=headers,
            timeout=timeout,
        )

    async def get_identityproviders_identitynow(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityNow:
        """Get IdentityNow Provider

        GET /api/v2/identityproviders/identitynow
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-identitynow
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders/identitynow',
            headers=headers,
            timeout=timeout,
        )

    async def put_identityproviders_identitynow(
        self,
        *,
        body: _schemas.IdentityNow | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityNow:
        """Update/Create IdentityNow Provider

        PUT /api/v2/identityproviders/identitynow
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-identitynow
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/identitynow',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_identityproviders_identitynow(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete IdentityNow Provider

        DELETE /api/v2/identityproviders/identitynow
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-identitynow
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/identitynow',
            headers=headers,
            timeout=timeout,
        )

    async def get_identityproviders_okta(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Okta:
        """Get Okta Identity Provider

        GET /api/v2/identityproviders/okta
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-okta
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders/okta',
            headers=headers,
            timeout=timeout,
        )

    async def put_identityproviders_okta(
        self,
        *,
        body: _schemas.Okta | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create Okta Identity Provider

        PUT /api/v2/identityproviders/okta
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-okta
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/okta',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_identityproviders_okta(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete Okta Identity Provider

        DELETE /api/v2/identityproviders/okta
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-okta
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/okta',
            headers=headers,
            timeout=timeout,
        )

    async def get_identityproviders_onelogin(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OneLogin:
        """Get OneLogin Identity Provider

        GET /api/v2/identityproviders/onelogin
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-onelogin
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders/onelogin',
            headers=headers,
            timeout=timeout,
        )

    async def put_identityproviders_onelogin(
        self,
        *,
        body: _schemas.OneLogin | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create OneLogin Identity Provider

        PUT /api/v2/identityproviders/onelogin
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-onelogin
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/onelogin',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_identityproviders_onelogin(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete OneLogin Identity Provider

        DELETE /api/v2/identityproviders/onelogin
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-onelogin
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/onelogin',
            headers=headers,
            timeout=timeout,
        )

    async def get_identityproviders_ping(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PingIdentity:
        """Get Ping Identity Provider

        GET /api/v2/identityproviders/ping
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-ping
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders/ping',
            headers=headers,
            timeout=timeout,
        )

    async def put_identityproviders_ping(
        self,
        *,
        body: _schemas.PingIdentity | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create Ping Identity Provider

        PUT /api/v2/identityproviders/ping
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-ping
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/ping',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_identityproviders_ping(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete Ping Identity Provider

        DELETE /api/v2/identityproviders/ping
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-ping
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/ping',
            headers=headers,
            timeout=timeout,
        )

    async def get_identityproviders_purecloud(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PureCloud:
        """Get PureCloud Identity Provider

        GET /api/v2/identityproviders/purecloud
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-purecloud
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders/purecloud',
            headers=headers,
            timeout=timeout,
        )

    async def put_identityproviders_purecloud(
        self,
        *,
        body: _schemas.PureCloud | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create PureCloud Identity Provider

        PUT /api/v2/identityproviders/purecloud
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-purecloud
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/purecloud',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_identityproviders_purecloud(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete PureCloud Identity Provider

        DELETE /api/v2/identityproviders/purecloud
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-purecloud
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/purecloud',
            headers=headers,
            timeout=timeout,
        )

    async def get_identityproviders_pureengage(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PureEngage:
        """Get PureEngage Identity Provider

        GET /api/v2/identityproviders/pureengage
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-pureengage
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders/pureengage',
            headers=headers,
            timeout=timeout,
        )

    async def put_identityproviders_pureengage(
        self,
        *,
        body: _schemas.PureEngage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create PureEngage Identity Provider

        PUT /api/v2/identityproviders/pureengage
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-pureengage
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/pureengage',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_identityproviders_pureengage(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete PureEngage Identity Provider

        DELETE /api/v2/identityproviders/pureengage
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-pureengage
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/pureengage',
            headers=headers,
            timeout=timeout,
        )

    async def get_identityproviders_salesforce(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Salesforce:
        """Get Salesforce Identity Provider

        GET /api/v2/identityproviders/salesforce
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders-salesforce
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders/salesforce',
            headers=headers,
            timeout=timeout,
        )

    async def put_identityproviders_salesforce(
        self,
        *,
        body: _schemas.Salesforce | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IdentityProvider:
        """Update/Create Salesforce Identity Provider

        PUT /api/v2/identityproviders/salesforce
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:add, sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders-salesforce
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/salesforce',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_identityproviders_salesforce(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete Salesforce Identity Provider

        DELETE /api/v2/identityproviders/salesforce
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders-salesforce
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/salesforce',
            headers=headers,
            timeout=timeout,
        )

    async def get_identityprovider(
        self,
        *,
        provider_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomProvider:
        """Get Identity Provider

        GET /api/v2/identityproviders/{providerId}
        OAuth Scopes: identity-providers, identity-providers:readonly
        Permissions (ANY): sso:provider:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-identityproviders--providerId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/identityproviders/{providerId}',
            path_params={'providerId': provider_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_identityprovider(
        self,
        *,
        provider_id: str,
        body: _schemas.CustomProvider | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomProvider:
        """Update Identity Provider

        PUT /api/v2/identityproviders/{providerId}
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-identityproviders--providerId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/identityproviders/{providerId}',
            path_params={'providerId': provider_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_identityprovider(
        self,
        *,
        provider_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Identity Provider

        DELETE /api/v2/identityproviders/{providerId}
        OAuth Scopes: identity-providers
        Permissions (ANY): sso:provider:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-identityproviders--providerId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/identityproviders/{providerId}',
            path_params={'providerId': provider_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['IdentityProviderApi', 'AsyncIdentityProviderApi']
