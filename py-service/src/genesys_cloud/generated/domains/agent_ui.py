"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Agent UI (agent-ui) — 4 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class AgentUiApi:
    """Synchronous Agent UI API (4 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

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

class AsyncAgentUiApi:
    """Asynchronous Agent UI API (4 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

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

__all__ = ['AgentUiApi', 'AsyncAgentUiApi']
