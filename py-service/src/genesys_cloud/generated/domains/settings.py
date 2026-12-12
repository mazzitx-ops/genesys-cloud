"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Settings (settings) — 14 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class SettingsApi:
    """Synchronous Settings API (14 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_emails_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSettings:
        """Get email Contact Center settings

        GET /api/v2/emails/settings
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-emails-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/emails/settings',
            headers=headers,
            timeout=timeout,
        )

    def patch_emails_settings(
        self,
        *,
        body: _schemas.EmailSettings | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSettings:
        """Patch email Contact Center settings

        PATCH /api/v2/emails/settings
        OAuth Scopes: conversations
        Permissions (ANY): conversation:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-emails-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/emails/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_emails_settings_threading(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailThreadingSettings:
        """Get email threading settings

        GET /api/v2/emails/settings/threading
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:emailThreadingSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-emails-settings-threading
        """
        return self._http.request(
            method='GET',
            path='/api/v2/emails/settings/threading',
            headers=headers,
            timeout=timeout,
        )

    def patch_emails_settings_threading(
        self,
        *,
        body: _schemas.EmailThreadingSettings | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailThreadingSettings:
        """Patch email threading settings

        PATCH /api/v2/emails/settings/threading
        OAuth Scopes: conversations
        Permissions (ANY): conversation:emailThreadingSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-emails-settings-threading
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/emails/settings/threading',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_emails_settings_threading(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Reset email threading settings to default

        DELETE /api/v2/emails/settings/threading
        OAuth Scopes: conversations
        Permissions (ANY): conversation:emailThreadingSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-emails-settings-threading
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/emails/settings/threading',
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContactsSettings:
        """Get settings

        GET /api/v2/externalcontacts/settings
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_settings(
        self,
        *,
        body: _schemas.ExternalContactsSettings | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdatedSettingsResponse:
        """Set settings

        PUT /api/v2/externalcontacts/settings
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_externalcontacts_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdatedSettingsResponse | None:
        """Delete settings

        DELETE /api/v2/externalcontacts/settings
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:settings:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-settings
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/settings',
            headers=headers,
            timeout=timeout,
        )

    def get_settings_executiondata(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExecutionDataGlobalSettingsResponse:
        """Get the execution history enabled setting.

        GET /api/v2/settings/executiondata
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): settings:executiondata:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-settings-executiondata
        """
        return self._http.request(
            method='GET',
            path='/api/v2/settings/executiondata',
            headers=headers,
            timeout=timeout,
        )

    def patch_settings_executiondata(
        self,
        *,
        body: _schemas.ExecutionDataSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExecutionDataGlobalSettingsResponse:
        """Edit the execution history on off setting.

        PATCH /api/v2/settings/executiondata
        OAuth Scopes: architect
        Permissions (ANY): settings:executiondata:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-settings-executiondata
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/settings/executiondata',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_users_agentui_agents_autoanswer_agent_id_settings(
        self,
        *,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AutoAnswerSettings:
        """Get agent auto answer settings

        GET /api/v2/users/agentui/agents/autoanswer/{agentId}/settings
        OAuth Scopes: users, users:readonly
        Permissions (ANY): agentUI:agents:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-agentui-agents-autoanswer--agentId--settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/users/agentui/agents/autoanswer/{agentId}/settings',
            path_params={'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    def put_users_agentui_agents_autoanswer_agent_id_settings(
        self,
        *,
        agent_id: str,
        body: _schemas.AutoAnswerSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AutoAnswerSettings:
        """Set agent auto answer settings

        PUT /api/v2/users/agentui/agents/autoanswer/{agentId}/settings
        OAuth Scopes: users
        Permissions (ANY): agentUI:agents:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-agentui-agents-autoanswer--agentId--settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/users/agentui/agents/autoanswer/{agentId}/settings',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_users_agentui_agents_autoanswer_agent_id_settings(
        self,
        *,
        agent_id: str,
        body: _schemas.AutoAnswerSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AutoAnswerSettings:
        """Update agent auto answer settings

        PATCH /api/v2/users/agentui/agents/autoanswer/{agentId}/settings
        OAuth Scopes: users
        Permissions (ANY): agentUI:agents:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users-agentui-agents-autoanswer--agentId--settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/users/agentui/agents/autoanswer/{agentId}/settings',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_users_agentui_agents_autoanswer_agent_id_settings(
        self,
        *,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete agent auto answer settings

        DELETE /api/v2/users/agentui/agents/autoanswer/{agentId}/settings
        OAuth Scopes: users
        Permissions (ANY): agentUI:agents:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-agentui-agents-autoanswer--agentId--settings
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/users/agentui/agents/autoanswer/{agentId}/settings',
            path_params={'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncSettingsApi:
    """Asynchronous Settings API (14 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_emails_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSettings:
        """Get email Contact Center settings

        GET /api/v2/emails/settings
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-emails-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/emails/settings',
            headers=headers,
            timeout=timeout,
        )

    async def patch_emails_settings(
        self,
        *,
        body: _schemas.EmailSettings | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSettings:
        """Patch email Contact Center settings

        PATCH /api/v2/emails/settings
        OAuth Scopes: conversations
        Permissions (ANY): conversation:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-emails-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/emails/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_emails_settings_threading(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailThreadingSettings:
        """Get email threading settings

        GET /api/v2/emails/settings/threading
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:emailThreadingSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-emails-settings-threading
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/emails/settings/threading',
            headers=headers,
            timeout=timeout,
        )

    async def patch_emails_settings_threading(
        self,
        *,
        body: _schemas.EmailThreadingSettings | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailThreadingSettings:
        """Patch email threading settings

        PATCH /api/v2/emails/settings/threading
        OAuth Scopes: conversations
        Permissions (ANY): conversation:emailThreadingSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-emails-settings-threading
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/emails/settings/threading',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_emails_settings_threading(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Reset email threading settings to default

        DELETE /api/v2/emails/settings/threading
        OAuth Scopes: conversations
        Permissions (ANY): conversation:emailThreadingSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-emails-settings-threading
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/emails/settings/threading',
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContactsSettings:
        """Get settings

        GET /api/v2/externalcontacts/settings
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_settings(
        self,
        *,
        body: _schemas.ExternalContactsSettings | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdatedSettingsResponse:
        """Set settings

        PUT /api/v2/externalcontacts/settings
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_externalcontacts_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdatedSettingsResponse | None:
        """Delete settings

        DELETE /api/v2/externalcontacts/settings
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:settings:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-settings
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/settings',
            headers=headers,
            timeout=timeout,
        )

    async def get_settings_executiondata(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExecutionDataGlobalSettingsResponse:
        """Get the execution history enabled setting.

        GET /api/v2/settings/executiondata
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): settings:executiondata:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-settings-executiondata
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/settings/executiondata',
            headers=headers,
            timeout=timeout,
        )

    async def patch_settings_executiondata(
        self,
        *,
        body: _schemas.ExecutionDataSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExecutionDataGlobalSettingsResponse:
        """Edit the execution history on off setting.

        PATCH /api/v2/settings/executiondata
        OAuth Scopes: architect
        Permissions (ANY): settings:executiondata:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-settings-executiondata
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/settings/executiondata',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_users_agentui_agents_autoanswer_agent_id_settings(
        self,
        *,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AutoAnswerSettings:
        """Get agent auto answer settings

        GET /api/v2/users/agentui/agents/autoanswer/{agentId}/settings
        OAuth Scopes: users, users:readonly
        Permissions (ANY): agentUI:agents:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-users-agentui-agents-autoanswer--agentId--settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/users/agentui/agents/autoanswer/{agentId}/settings',
            path_params={'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_users_agentui_agents_autoanswer_agent_id_settings(
        self,
        *,
        agent_id: str,
        body: _schemas.AutoAnswerSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AutoAnswerSettings:
        """Set agent auto answer settings

        PUT /api/v2/users/agentui/agents/autoanswer/{agentId}/settings
        OAuth Scopes: users
        Permissions (ANY): agentUI:agents:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-users-agentui-agents-autoanswer--agentId--settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/users/agentui/agents/autoanswer/{agentId}/settings',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_users_agentui_agents_autoanswer_agent_id_settings(
        self,
        *,
        agent_id: str,
        body: _schemas.AutoAnswerSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AutoAnswerSettings:
        """Update agent auto answer settings

        PATCH /api/v2/users/agentui/agents/autoanswer/{agentId}/settings
        OAuth Scopes: users
        Permissions (ANY): agentUI:agents:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-users-agentui-agents-autoanswer--agentId--settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/users/agentui/agents/autoanswer/{agentId}/settings',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_users_agentui_agents_autoanswer_agent_id_settings(
        self,
        *,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete agent auto answer settings

        DELETE /api/v2/users/agentui/agents/autoanswer/{agentId}/settings
        OAuth Scopes: users
        Permissions (ANY): agentUI:agents:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-users-agentui-agents-autoanswer--agentId--settings
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/users/agentui/agents/autoanswer/{agentId}/settings',
            path_params={'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['SettingsApi', 'AsyncSettingsApi']
