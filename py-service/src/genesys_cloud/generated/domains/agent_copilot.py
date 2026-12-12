"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Agent Copilot (agent-copilot) — 3 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class AgentCopilotApi:
    """Synchronous Agent Copilot API (3 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_assistants_copilot_featuresupport(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LanguageSupportResponse:
        """Get information about the support of features for all the languages or only for a certain language.

        GET /api/v2/assistants/copilot/featuresupport
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ANY): assistants:copilot:view, assistants:copilotFeatureSupport:view
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-copilot-featuresupport
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants/copilot/featuresupport',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_assistant_copilot(
        self,
        *,
        assistant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Copilot:
        """Get copilot configuration of an assistant.

        GET /api/v2/assistants/{assistantId}/copilot
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:copilot:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--copilot
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}/copilot',
            path_params={'assistantId': assistant_id},
            headers=headers,
            timeout=timeout,
        )

    def put_assistant_copilot(
        self,
        *,
        assistant_id: str,
        body: _schemas.Copilot | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Copilot:
        """Update agent copilot configuration

        PUT /api/v2/assistants/{assistantId}/copilot
        OAuth Scopes: assistants
        Permissions (ALL): assistants:copilot:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-assistants--assistantId--copilot
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/assistants/{assistantId}/copilot',
            path_params={'assistantId': assistant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncAgentCopilotApi:
    """Asynchronous Agent Copilot API (3 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_assistants_copilot_featuresupport(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LanguageSupportResponse:
        """Get information about the support of features for all the languages or only for a certain language.

        GET /api/v2/assistants/copilot/featuresupport
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ANY): assistants:copilot:view, assistants:copilotFeatureSupport:view
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants-copilot-featuresupport
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants/copilot/featuresupport',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_assistant_copilot(
        self,
        *,
        assistant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Copilot:
        """Get copilot configuration of an assistant.

        GET /api/v2/assistants/{assistantId}/copilot
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:copilot:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--copilot
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}/copilot',
            path_params={'assistantId': assistant_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_assistant_copilot(
        self,
        *,
        assistant_id: str,
        body: _schemas.Copilot | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Copilot:
        """Update agent copilot configuration

        PUT /api/v2/assistants/{assistantId}/copilot
        OAuth Scopes: assistants
        Permissions (ALL): assistants:copilot:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-assistants--assistantId--copilot
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/assistants/{assistantId}/copilot',
            path_params={'assistantId': assistant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['AgentCopilotApi', 'AsyncAgentCopilotApi']
