"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Data Privacy (data-privacy) — 6 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class DataPrivacyApi:
    """Synchronous Data Privacy API (6 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_dataprivacy_maskingrules(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MaskingRuleListing:
        """Retrieve the list of masking rules.

        GET /api/v2/dataprivacy/maskingrules
        OAuth Scopes: data-privacy, data-privacy:readonly
        Permissions (ALL): dataprivacy:maskingrule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataprivacy-maskingrules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/dataprivacy/maskingrules',
            headers=headers,
            timeout=timeout,
        )

    def post_dataprivacy_maskingrules(
        self,
        *,
        body: _schemas.MaskingRule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MaskingRule:
        """Create a new masking rule resource.

        POST /api/v2/dataprivacy/maskingrules
        OAuth Scopes: data-privacy
        Permissions (ALL): dataprivacy:maskingrule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-dataprivacy-maskingrules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/dataprivacy/maskingrules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_dataprivacy_maskingrules_validate(
        self,
        *,
        body: _schemas.MaskingRuleValidateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MaskingRuleValidateResponse:
        """Validate masking before creating.

        POST /api/v2/dataprivacy/maskingrules/validate
        OAuth Scopes: data-privacy
        Permissions (ALL): dataprivacy:maskingrule:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-dataprivacy-maskingrules-validate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/dataprivacy/maskingrules/validate',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_dataprivacy_maskingrule(
        self,
        *,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MaskingRule:
        """Fetch details about a masking rule.

        GET /api/v2/dataprivacy/maskingrules/{ruleId}
        OAuth Scopes: data-privacy, data-privacy:readonly
        Permissions (ALL): dataprivacy:maskingrule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataprivacy-maskingrules--ruleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/dataprivacy/maskingrules/{ruleId}',
            path_params={'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_dataprivacy_maskingrule(
        self,
        *,
        rule_id: str,
        body: _schemas.MaskingRule | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MaskingRule:
        """Update information about a masking rule.

        PATCH /api/v2/dataprivacy/maskingrules/{ruleId}
        OAuth Scopes: data-privacy
        Permissions (ALL): dataprivacy:maskingrule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-dataprivacy-maskingrules--ruleId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/dataprivacy/maskingrules/{ruleId}',
            path_params={'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_dataprivacy_maskingrule(
        self,
        *,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a masking rule.

        DELETE /api/v2/dataprivacy/maskingrules/{ruleId}
        OAuth Scopes: data-privacy
        Permissions (ALL): dataprivacy:maskingrule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-dataprivacy-maskingrules--ruleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/dataprivacy/maskingrules/{ruleId}',
            path_params={'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncDataPrivacyApi:
    """Asynchronous Data Privacy API (6 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_dataprivacy_maskingrules(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MaskingRuleListing:
        """Retrieve the list of masking rules.

        GET /api/v2/dataprivacy/maskingrules
        OAuth Scopes: data-privacy, data-privacy:readonly
        Permissions (ALL): dataprivacy:maskingrule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataprivacy-maskingrules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/dataprivacy/maskingrules',
            headers=headers,
            timeout=timeout,
        )

    async def post_dataprivacy_maskingrules(
        self,
        *,
        body: _schemas.MaskingRule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MaskingRule:
        """Create a new masking rule resource.

        POST /api/v2/dataprivacy/maskingrules
        OAuth Scopes: data-privacy
        Permissions (ALL): dataprivacy:maskingrule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-dataprivacy-maskingrules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/dataprivacy/maskingrules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_dataprivacy_maskingrules_validate(
        self,
        *,
        body: _schemas.MaskingRuleValidateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MaskingRuleValidateResponse:
        """Validate masking before creating.

        POST /api/v2/dataprivacy/maskingrules/validate
        OAuth Scopes: data-privacy
        Permissions (ALL): dataprivacy:maskingrule:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-dataprivacy-maskingrules-validate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/dataprivacy/maskingrules/validate',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_dataprivacy_maskingrule(
        self,
        *,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MaskingRule:
        """Fetch details about a masking rule.

        GET /api/v2/dataprivacy/maskingrules/{ruleId}
        OAuth Scopes: data-privacy, data-privacy:readonly
        Permissions (ALL): dataprivacy:maskingrule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-dataprivacy-maskingrules--ruleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/dataprivacy/maskingrules/{ruleId}',
            path_params={'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_dataprivacy_maskingrule(
        self,
        *,
        rule_id: str,
        body: _schemas.MaskingRule | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MaskingRule:
        """Update information about a masking rule.

        PATCH /api/v2/dataprivacy/maskingrules/{ruleId}
        OAuth Scopes: data-privacy
        Permissions (ALL): dataprivacy:maskingrule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-dataprivacy-maskingrules--ruleId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/dataprivacy/maskingrules/{ruleId}',
            path_params={'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_dataprivacy_maskingrule(
        self,
        *,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a masking rule.

        DELETE /api/v2/dataprivacy/maskingrules/{ruleId}
        OAuth Scopes: data-privacy
        Permissions (ALL): dataprivacy:maskingrule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-dataprivacy-maskingrules--ruleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/dataprivacy/maskingrules/{ruleId}',
            path_params={'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['DataPrivacyApi', 'AsyncDataPrivacyApi']
