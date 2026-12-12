"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Assistant Copilot Variations (assistant-copilot-variations) — 5 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class AssistantCopilotVariationsApi:
    """Synchronous Assistant Copilot Variations API (5 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_assistant_variations(
        self,
        *,
        assistant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantCopilotVariationListing:
        """Get variations of an assistant copilot

        GET /api/v2/assistants/{assistantId}/variations
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:copilot:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--variations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}/variations',
            path_params={'assistantId': assistant_id},
            headers=headers,
            timeout=timeout,
        )

    def post_assistant_variations(
        self,
        *,
        assistant_id: str,
        body: _schemas.AssistantCopilotVariation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantCopilotVariation:
        """Create assistant copilot variation

        POST /api/v2/assistants/{assistantId}/variations
        OAuth Scopes: assistants
        Permissions (ALL): assistants:copilot:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--variations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/assistants/{assistantId}/variations',
            path_params={'assistantId': assistant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_assistant_variation(
        self,
        *,
        assistant_id: str,
        variation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantCopilotVariation:
        """Get assistant copilot variation by id

        GET /api/v2/assistants/{assistantId}/variations/{variationId}
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:copilot:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--variations--variationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}/variations/{variationId}',
            path_params={'assistantId': assistant_id, 'variationId': variation_id},
            headers=headers,
            timeout=timeout,
        )

    def put_assistant_variation(
        self,
        *,
        assistant_id: str,
        variation_id: str,
        body: _schemas.AssistantCopilotVariation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantCopilotVariation:
        """Update assistant copilot variation by id

        PUT /api/v2/assistants/{assistantId}/variations/{variationId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:copilot:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-assistants--assistantId--variations--variationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/assistants/{assistantId}/variations/{variationId}',
            path_params={'assistantId': assistant_id, 'variationId': variation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_assistant_variation(
        self,
        *,
        assistant_id: str,
        variation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete assistant copilot variation by id

        DELETE /api/v2/assistants/{assistantId}/variations/{variationId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:copilot:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants--assistantId--variations--variationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/assistants/{assistantId}/variations/{variationId}',
            path_params={'assistantId': assistant_id, 'variationId': variation_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncAssistantCopilotVariationsApi:
    """Asynchronous Assistant Copilot Variations API (5 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_assistant_variations(
        self,
        *,
        assistant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantCopilotVariationListing:
        """Get variations of an assistant copilot

        GET /api/v2/assistants/{assistantId}/variations
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:copilot:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--variations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}/variations',
            path_params={'assistantId': assistant_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_assistant_variations(
        self,
        *,
        assistant_id: str,
        body: _schemas.AssistantCopilotVariation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantCopilotVariation:
        """Create assistant copilot variation

        POST /api/v2/assistants/{assistantId}/variations
        OAuth Scopes: assistants
        Permissions (ALL): assistants:copilot:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-assistants--assistantId--variations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/assistants/{assistantId}/variations',
            path_params={'assistantId': assistant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_assistant_variation(
        self,
        *,
        assistant_id: str,
        variation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantCopilotVariation:
        """Get assistant copilot variation by id

        GET /api/v2/assistants/{assistantId}/variations/{variationId}
        OAuth Scopes: assistants, assistants:readonly
        Permissions (ALL): assistants:copilot:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-assistants--assistantId--variations--variationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/assistants/{assistantId}/variations/{variationId}',
            path_params={'assistantId': assistant_id, 'variationId': variation_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_assistant_variation(
        self,
        *,
        assistant_id: str,
        variation_id: str,
        body: _schemas.AssistantCopilotVariation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssistantCopilotVariation:
        """Update assistant copilot variation by id

        PUT /api/v2/assistants/{assistantId}/variations/{variationId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:copilot:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-assistants--assistantId--variations--variationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/assistants/{assistantId}/variations/{variationId}',
            path_params={'assistantId': assistant_id, 'variationId': variation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_assistant_variation(
        self,
        *,
        assistant_id: str,
        variation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete assistant copilot variation by id

        DELETE /api/v2/assistants/{assistantId}/variations/{variationId}
        OAuth Scopes: assistants
        Permissions (ALL): assistants:copilot:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-assistants--assistantId--variations--variationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/assistants/{assistantId}/variations/{variationId}',
            path_params={'assistantId': assistant_id, 'variationId': variation_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['AssistantCopilotVariationsApi', 'AsyncAssistantCopilotVariationsApi']
