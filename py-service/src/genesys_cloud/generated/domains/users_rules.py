"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Users Rules (users-rules) — 9 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class UsersRulesApi:
    """Synchronous Users Rules API (9 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_users_rules(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesRuleList:
        """Get the list of users rules

        GET /api/v2/users/rules
        OAuth Scopes: users-rules, users-rules:readonly
        Permissions (ANY): users:rules:view
        Query params: pageNumber, pageSize, types, expand, enabled, searchTerm, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/rules',
            query=query,
            query_collection_formats={'types': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_users_rules(
        self,
        *,
        body: _schemas.UsersRulesCreateRuleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesRule:
        """Create a new rule

        POST /api/v2/users/rules
        OAuth Scopes: users-rules
        Permissions (ANY): users:rules:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-rules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/rules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_users_rules_query(
        self,
        *,
        body: _schemas.UsersRulesQueryRuleRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesQueryResponse:
        """Query the result of a users rule

        POST /api/v2/users/rules/query
        OAuth Scopes: users-rules, users-rules:readonly
        Permissions (ANY): users:ruleUsers:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-rules-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/users/rules/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_users_rules_setting(
        self,
        *,
        rule_type: _t.Literal['Learning', 'ActivityPlan'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesRuleSettings:
        """Get the settings for a specific users rule type

        GET /api/v2/users/rules/settings/{ruleType}
        OAuth Scopes: users-rules, users-rules:readonly
        Permissions (ANY): users:rules:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules-settings--ruleType-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/rules/settings/{ruleType}',
            path_params={'ruleType': rule_type},
            headers=headers,
            timeout=timeout,
        )

    def get_users_rule(
        self,
        *,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesRule:
        """Get a users rule

        GET /api/v2/users/rules/{ruleId}
        OAuth Scopes: users-rules, users-rules:readonly
        Permissions (ANY): users:rules:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules--ruleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/rules/{ruleId}',
            path_params={'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_users_rule(
        self,
        *,
        rule_id: str,
        body: _schemas.UsersRulesUpdateRuleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesRule:
        """Update an existing users rule

        PATCH /api/v2/users/rules/{ruleId}
        OAuth Scopes: users-rules
        Permissions (ANY): users:rules:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users-rules--ruleId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/rules/{ruleId}',
            path_params={'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_users_rule(
        self,
        *,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an existing users rule

        DELETE /api/v2/users/rules/{ruleId}
        OAuth Scopes: users-rules
        Permissions (ANY): users:rules:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-rules--ruleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/rules/{ruleId}',
            path_params={'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    def get_users_rule_dependents(
        self,
        *,
        rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesDependentList:
        """Get dependents for a users rule

        GET /api/v2/users/rules/{ruleId}/dependents
        OAuth Scopes: users-rules, users-rules:readonly
        Permissions (ANY): users:ruleDependents:view
        Query params: pageSize, pageNumber, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules--ruleId--dependents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/rules/{ruleId}/dependents',
            path_params={'ruleId': rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_users_rule_dependent_type_id(
        self,
        *,
        rule_id: str,
        rule_type: _t.Literal['learning', 'activityplan'],
        type_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesDependent:
        """Get dependent of a users rule

        GET /api/v2/users/rules/{ruleId}/dependents/{ruleType}/{typeId}
        OAuth Scopes: users-rules, users-rules:readonly
        Permissions (ANY): users:ruleDependents:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules--ruleId--dependents--ruleType---typeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/rules/{ruleId}/dependents/{ruleType}/{typeId}',
            path_params={'ruleId': rule_id, 'ruleType': rule_type, 'typeId': type_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncUsersRulesApi:
    """Asynchronous Users Rules API (9 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_users_rules(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesRuleList:
        """Get the list of users rules

        GET /api/v2/users/rules
        OAuth Scopes: users-rules, users-rules:readonly
        Permissions (ANY): users:rules:view
        Query params: pageNumber, pageSize, types, expand, enabled, searchTerm, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/rules',
            query=query,
            query_collection_formats={'types': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_users_rules(
        self,
        *,
        body: _schemas.UsersRulesCreateRuleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesRule:
        """Create a new rule

        POST /api/v2/users/rules
        OAuth Scopes: users-rules
        Permissions (ANY): users:rules:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-rules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/rules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_users_rules_query(
        self,
        *,
        body: _schemas.UsersRulesQueryRuleRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesQueryResponse:
        """Query the result of a users rule

        POST /api/v2/users/rules/query
        OAuth Scopes: users-rules, users-rules:readonly
        Permissions (ANY): users:ruleUsers:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-users-rules-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/users/rules/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_rules_setting(
        self,
        *,
        rule_type: _t.Literal['Learning', 'ActivityPlan'],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesRuleSettings:
        """Get the settings for a specific users rule type

        GET /api/v2/users/rules/settings/{ruleType}
        OAuth Scopes: users-rules, users-rules:readonly
        Permissions (ANY): users:rules:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules-settings--ruleType-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/rules/settings/{ruleType}',
            path_params={'ruleType': rule_type},
            headers=headers,
            timeout=timeout,
        )

    async def get_users_rule(
        self,
        *,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesRule:
        """Get a users rule

        GET /api/v2/users/rules/{ruleId}
        OAuth Scopes: users-rules, users-rules:readonly
        Permissions (ANY): users:rules:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules--ruleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/rules/{ruleId}',
            path_params={'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_users_rule(
        self,
        *,
        rule_id: str,
        body: _schemas.UsersRulesUpdateRuleRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesRule:
        """Update an existing users rule

        PATCH /api/v2/users/rules/{ruleId}
        OAuth Scopes: users-rules
        Permissions (ANY): users:rules:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users-rules--ruleId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/rules/{ruleId}',
            path_params={'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_users_rule(
        self,
        *,
        rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an existing users rule

        DELETE /api/v2/users/rules/{ruleId}
        OAuth Scopes: users-rules
        Permissions (ANY): users:rules:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-rules--ruleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/rules/{ruleId}',
            path_params={'ruleId': rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_users_rule_dependents(
        self,
        *,
        rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesDependentList:
        """Get dependents for a users rule

        GET /api/v2/users/rules/{ruleId}/dependents
        OAuth Scopes: users-rules, users-rules:readonly
        Permissions (ANY): users:ruleDependents:view
        Query params: pageSize, pageNumber, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules--ruleId--dependents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/rules/{ruleId}/dependents',
            path_params={'ruleId': rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_rule_dependent_type_id(
        self,
        *,
        rule_id: str,
        rule_type: _t.Literal['learning', 'activityplan'],
        type_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UsersRulesDependent:
        """Get dependent of a users rule

        GET /api/v2/users/rules/{ruleId}/dependents/{ruleType}/{typeId}
        OAuth Scopes: users-rules, users-rules:readonly
        Permissions (ANY): users:ruleDependents:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-rules--ruleId--dependents--ruleType---typeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/rules/{ruleId}/dependents/{ruleType}/{typeId}',
            path_params={'ruleId': rule_id, 'ruleType': rule_type, 'typeId': type_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['UsersRulesApi', 'AsyncUsersRulesApi']
