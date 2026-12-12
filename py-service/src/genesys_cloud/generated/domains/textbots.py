"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Textbots (textbots) — 4 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class TextbotsApi:
    """Synchronous Textbots API (4 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_textbots_botflows_sessions(
        self,
        *,
        body: _schemas.TextBotFlowLaunchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TextBotFlowLaunchResponse:
        """Create an execution instance of a bot flow definition.

        POST /api/v2/textbots/botflows/sessions
        OAuth Scopes: textbots
        Permissions (ANY): textbots:botFlowSession:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-textbots-botflows-sessions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/textbots/botflows/sessions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_textbots_botflows_session_turns(
        self,
        *,
        session_id: str,
        body: _schemas.TextBotFlowTurnRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TextBotFlowTurnResponse:
        """Issue a bot flow turn event

        POST /api/v2/textbots/botflows/sessions/{sessionId}/turns
        OAuth Scopes: textbots
        Permissions (ANY): textbots:botFlowSession:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-textbots-botflows-sessions--sessionId--turns
        """
        return self._http.request(
            method='POST',
            path='/api/v2/textbots/botflows/sessions/{sessionId}/turns',
            path_params={'sessionId': session_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_textbots_bots_execute(
        self,
        *,
        body: _schemas.PostTextRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PostTextResponse:
        """Send an intent to a bot to start a dialog/interact with it via text

        POST /api/v2/textbots/bots/execute
        OAuth Scopes: textbots
        Permissions (ANY): textbots:session:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-textbots-bots-execute
        """
        return self._http.request(
            method='POST',
            path='/api/v2/textbots/bots/execute',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_textbots_bots_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotSearchResponseEntityListing:
        """Find bots using the currently configured friendly name or ID.

        GET /api/v2/textbots/bots/search
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: botType, botName, botId, virtualAgentEnabled, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-textbots-bots-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/textbots/bots/search',
            query=query,
            query_collection_formats={'botType': 'multi', 'botId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

class AsyncTextbotsApi:
    """Asynchronous Textbots API (4 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_textbots_botflows_sessions(
        self,
        *,
        body: _schemas.TextBotFlowLaunchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TextBotFlowLaunchResponse:
        """Create an execution instance of a bot flow definition.

        POST /api/v2/textbots/botflows/sessions
        OAuth Scopes: textbots
        Permissions (ANY): textbots:botFlowSession:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-textbots-botflows-sessions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/textbots/botflows/sessions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_textbots_botflows_session_turns(
        self,
        *,
        session_id: str,
        body: _schemas.TextBotFlowTurnRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TextBotFlowTurnResponse:
        """Issue a bot flow turn event

        POST /api/v2/textbots/botflows/sessions/{sessionId}/turns
        OAuth Scopes: textbots
        Permissions (ANY): textbots:botFlowSession:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-textbots-botflows-sessions--sessionId--turns
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/textbots/botflows/sessions/{sessionId}/turns',
            path_params={'sessionId': session_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_textbots_bots_execute(
        self,
        *,
        body: _schemas.PostTextRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PostTextResponse:
        """Send an intent to a bot to start a dialog/interact with it via text

        POST /api/v2/textbots/bots/execute
        OAuth Scopes: textbots
        Permissions (ANY): textbots:session:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-textbots-bots-execute
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/textbots/bots/execute',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_textbots_bots_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BotSearchResponseEntityListing:
        """Find bots using the currently configured friendly name or ID.

        GET /api/v2/textbots/bots/search
        OAuth Scopes: integrations, integrations:readonly
        Permissions (ANY): integrations:integration:view
        Query params: botType, botName, botId, virtualAgentEnabled, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-textbots-bots-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/textbots/bots/search',
            query=query,
            query_collection_formats={'botType': 'multi', 'botId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['TextbotsApi', 'AsyncTextbotsApi']
