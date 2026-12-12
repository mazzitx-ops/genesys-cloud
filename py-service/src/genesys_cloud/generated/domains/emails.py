"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Emails (emails) — 5 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class EmailsApi:
    """Synchronous Emails API (5 operations)."""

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

class AsyncEmailsApi:
    """Asynchronous Emails API (5 operations)."""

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

__all__ = ['EmailsApi', 'AsyncEmailsApi']
