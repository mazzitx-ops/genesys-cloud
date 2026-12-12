"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Messaging (messaging) — 13 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class MessagingApi:
    """Synchronous Messaging API (13 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_messaging_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingConfigListing:
        """Get a list of messaging settings

        GET /api/v2/messaging/settings
        OAuth Scopes: messaging-platform, messaging-platform:readonly
        Permissions (ALL): messaging:setting:view
        Query params: pageSize, pageNumber
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/messaging/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_messaging_settings(
        self,
        *,
        body: _schemas.MessagingSettingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Create a messaging setting

        POST /api/v2/messaging/settings
        OAuth Scopes: messaging-platform
        Permissions (ANY): messaging:setting:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-messaging-settings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/messaging/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_messaging_settings_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Get the organization's default settings that will be used as the default when creating an integration.

        GET /api/v2/messaging/settings/default
        OAuth Scopes: messaging-platform, messaging-platform:readonly
        Permissions (ALL): messaging:setting:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-settings-default
        """
        return self._http.request(
            method='GET',
            path='/api/v2/messaging/settings/default',
            headers=headers,
            timeout=timeout,
        )

    def put_messaging_settings_default(
        self,
        *,
        body: _schemas.MessagingSettingDefaultRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Set the organization's default settings that may be applied to an integration when it is created.

        PUT /api/v2/messaging/settings/default
        OAuth Scopes: messaging-platform
        Permissions (ALL): messaging:setting:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-messaging-settings-default
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/messaging/settings/default',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_messaging_settings_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the organization's default setting, a global default will be applied to integrations without settings

        DELETE /api/v2/messaging/settings/default
        OAuth Scopes: messaging-platform
        Permissions (ALL): messaging:setting:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-messaging-settings-default
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/messaging/settings/default',
            headers=headers,
            timeout=timeout,
        )

    def get_messaging_setting(
        self,
        *,
        message_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Get a messaging setting

        GET /api/v2/messaging/settings/{messageSettingId}
        OAuth Scopes: messaging-platform, messaging-platform:readonly
        Permissions (ALL): messaging:setting:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-settings--messageSettingId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/messaging/settings/{messageSettingId}',
            path_params={'messageSettingId': message_setting_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_messaging_setting(
        self,
        *,
        message_setting_id: str,
        body: _schemas.MessagingSettingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Update a messaging setting

        PATCH /api/v2/messaging/settings/{messageSettingId}
        OAuth Scopes: messaging-platform
        Permissions (ALL): messaging:setting:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-messaging-settings--messageSettingId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/messaging/settings/{messageSettingId}',
            path_params={'messageSettingId': message_setting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_messaging_setting(
        self,
        *,
        message_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a messaging setting

        DELETE /api/v2/messaging/settings/{messageSettingId}
        OAuth Scopes: messaging-platform
        Permissions (ALL): messaging:setting:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-messaging-settings--messageSettingId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/messaging/settings/{messageSettingId}',
            path_params={'messageSettingId': message_setting_id},
            headers=headers,
            timeout=timeout,
        )

    def get_messaging_supportedcontent(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContentListing:
        """Get a list of Supported Content profiles

        GET /api/v2/messaging/supportedcontent
        OAuth Scopes: messaging-platform, messaging-platform:readonly
        Permissions (ALL): messaging:supportedContent:view
        Query params: pageSize, pageNumber
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-supportedcontent
        """
        return self._http.request(
            method='GET',
            path='/api/v2/messaging/supportedcontent',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_messaging_supportedcontent(
        self,
        *,
        body: _schemas.SupportedContent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Create a Supported Content profile

        POST /api/v2/messaging/supportedcontent
        OAuth Scopes: messaging-platform
        Permissions (ANY): messaging:supportedContent:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-messaging-supportedcontent
        """
        return self._http.request(
            method='POST',
            path='/api/v2/messaging/supportedcontent',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_messaging_supportedcontent_supported_content_id(
        self,
        *,
        supported_content_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Get a supported content profile

        GET /api/v2/messaging/supportedcontent/{supportedContentId}
        OAuth Scopes: messaging-platform, messaging-platform:readonly
        Permissions (ALL): messaging:supportedContent:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-supportedcontent--supportedContentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/messaging/supportedcontent/{supportedContentId}',
            path_params={'supportedContentId': supported_content_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_messaging_supportedcontent_supported_content_id(
        self,
        *,
        supported_content_id: str,
        body: _schemas.SupportedContent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Update a supported content profile

        PATCH /api/v2/messaging/supportedcontent/{supportedContentId}
        OAuth Scopes: messaging-platform
        Permissions (ALL): messaging:supportedContent:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-messaging-supportedcontent--supportedContentId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/messaging/supportedcontent/{supportedContentId}',
            path_params={'supportedContentId': supported_content_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_messaging_supportedcontent_supported_content_id(
        self,
        *,
        supported_content_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a supported content profile

        DELETE /api/v2/messaging/supportedcontent/{supportedContentId}
        OAuth Scopes: messaging-platform
        Permissions (ALL): messaging:supportedContent:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-messaging-supportedcontent--supportedContentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/messaging/supportedcontent/{supportedContentId}',
            path_params={'supportedContentId': supported_content_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncMessagingApi:
    """Asynchronous Messaging API (13 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_messaging_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingConfigListing:
        """Get a list of messaging settings

        GET /api/v2/messaging/settings
        OAuth Scopes: messaging-platform, messaging-platform:readonly
        Permissions (ALL): messaging:setting:view
        Query params: pageSize, pageNumber
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/messaging/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_messaging_settings(
        self,
        *,
        body: _schemas.MessagingSettingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Create a messaging setting

        POST /api/v2/messaging/settings
        OAuth Scopes: messaging-platform
        Permissions (ANY): messaging:setting:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-messaging-settings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/messaging/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_messaging_settings_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Get the organization's default settings that will be used as the default when creating an integration.

        GET /api/v2/messaging/settings/default
        OAuth Scopes: messaging-platform, messaging-platform:readonly
        Permissions (ALL): messaging:setting:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-settings-default
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/messaging/settings/default',
            headers=headers,
            timeout=timeout,
        )

    async def put_messaging_settings_default(
        self,
        *,
        body: _schemas.MessagingSettingDefaultRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Set the organization's default settings that may be applied to an integration when it is created.

        PUT /api/v2/messaging/settings/default
        OAuth Scopes: messaging-platform
        Permissions (ALL): messaging:setting:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-messaging-settings-default
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/messaging/settings/default',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_messaging_settings_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the organization's default setting, a global default will be applied to integrations without settings

        DELETE /api/v2/messaging/settings/default
        OAuth Scopes: messaging-platform
        Permissions (ALL): messaging:setting:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-messaging-settings-default
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/messaging/settings/default',
            headers=headers,
            timeout=timeout,
        )

    async def get_messaging_setting(
        self,
        *,
        message_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Get a messaging setting

        GET /api/v2/messaging/settings/{messageSettingId}
        OAuth Scopes: messaging-platform, messaging-platform:readonly
        Permissions (ALL): messaging:setting:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-settings--messageSettingId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/messaging/settings/{messageSettingId}',
            path_params={'messageSettingId': message_setting_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_messaging_setting(
        self,
        *,
        message_setting_id: str,
        body: _schemas.MessagingSettingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Update a messaging setting

        PATCH /api/v2/messaging/settings/{messageSettingId}
        OAuth Scopes: messaging-platform
        Permissions (ALL): messaging:setting:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-messaging-settings--messageSettingId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/messaging/settings/{messageSettingId}',
            path_params={'messageSettingId': message_setting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_messaging_setting(
        self,
        *,
        message_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a messaging setting

        DELETE /api/v2/messaging/settings/{messageSettingId}
        OAuth Scopes: messaging-platform
        Permissions (ALL): messaging:setting:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-messaging-settings--messageSettingId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/messaging/settings/{messageSettingId}',
            path_params={'messageSettingId': message_setting_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_messaging_supportedcontent(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContentListing:
        """Get a list of Supported Content profiles

        GET /api/v2/messaging/supportedcontent
        OAuth Scopes: messaging-platform, messaging-platform:readonly
        Permissions (ALL): messaging:supportedContent:view
        Query params: pageSize, pageNumber
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-supportedcontent
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/messaging/supportedcontent',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_messaging_supportedcontent(
        self,
        *,
        body: _schemas.SupportedContent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Create a Supported Content profile

        POST /api/v2/messaging/supportedcontent
        OAuth Scopes: messaging-platform
        Permissions (ANY): messaging:supportedContent:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-messaging-supportedcontent
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/messaging/supportedcontent',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_messaging_supportedcontent_supported_content_id(
        self,
        *,
        supported_content_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Get a supported content profile

        GET /api/v2/messaging/supportedcontent/{supportedContentId}
        OAuth Scopes: messaging-platform, messaging-platform:readonly
        Permissions (ALL): messaging:supportedContent:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-messaging-supportedcontent--supportedContentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/messaging/supportedcontent/{supportedContentId}',
            path_params={'supportedContentId': supported_content_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_messaging_supportedcontent_supported_content_id(
        self,
        *,
        supported_content_id: str,
        body: _schemas.SupportedContent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Update a supported content profile

        PATCH /api/v2/messaging/supportedcontent/{supportedContentId}
        OAuth Scopes: messaging-platform
        Permissions (ALL): messaging:supportedContent:edit
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-messaging-supportedcontent--supportedContentId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/messaging/supportedcontent/{supportedContentId}',
            path_params={'supportedContentId': supported_content_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_messaging_supportedcontent_supported_content_id(
        self,
        *,
        supported_content_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a supported content profile

        DELETE /api/v2/messaging/supportedcontent/{supportedContentId}
        OAuth Scopes: messaging-platform
        Permissions (ALL): messaging:supportedContent:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-messaging-supportedcontent--supportedContentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/messaging/supportedcontent/{supportedContentId}',
            path_params={'supportedContentId': supported_content_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['MessagingApi', 'AsyncMessagingApi']
