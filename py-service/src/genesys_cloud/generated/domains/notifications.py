"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Notifications (notifications) — 8 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class NotificationsApi:
    """Synchronous Notifications API (8 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_notifications_availabletopics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AvailableTopicEntityListing:
        """Get available notification topics.

        GET /api/v2/notifications/availabletopics
        OAuth Scopes: notifications
        Query params: expand, includePreview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-notifications-availabletopics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/notifications/availabletopics',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_notifications_channels(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChannelEntityListing:
        """The list of existing channels

        GET /api/v2/notifications/channels
        OAuth Scopes: notifications
        Query params: includechannels
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-notifications-channels
        """
        return self._http.request(
            method='GET',
            path='/api/v2/notifications/channels',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_notifications_channels(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Channel:
        """Create a new channel

        POST /api/v2/notifications/channels
        OAuth Scopes: notifications
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-notifications-channels
        """
        return self._http.request(
            method='POST',
            path='/api/v2/notifications/channels',
            headers=headers,
            timeout=timeout,
        )

    def head_notifications_channel(
        self,
        *,
        channel_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Verify a channel still exists and is valid

        HEAD /api/v2/notifications/channels/{channelId}
        OAuth Scopes: notifications
        Docs: https://developer.genesys.cloud/devapps/api-explorer#head-api-v2-notifications-channels--channelId-
        """
        return self._http.request(
            method='HEAD',
            path='/api/v2/notifications/channels/{channelId}',
            path_params={'channelId': channel_id},
            headers=headers,
            timeout=timeout,
        )

    def get_notifications_channel_subscriptions(
        self,
        *,
        channel_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChannelTopicEntityListing:
        """The list of all subscriptions for this channel

        GET /api/v2/notifications/channels/{channelId}/subscriptions
        OAuth Scopes: notifications
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-notifications-channels--channelId--subscriptions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/notifications/channels/{channelId}/subscriptions',
            path_params={'channelId': channel_id},
            headers=headers,
            timeout=timeout,
        )

    def post_notifications_channel_subscriptions(
        self,
        *,
        channel_id: str,
        body: list[_schemas.ChannelTopic] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChannelTopicEntityListing:
        """Add a list of subscriptions to the existing list of subscriptions

        POST /api/v2/notifications/channels/{channelId}/subscriptions
        OAuth Scopes: notifications
        Query params: ignoreErrors
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-notifications-channels--channelId--subscriptions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/notifications/channels/{channelId}/subscriptions',
            path_params={'channelId': channel_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_notifications_channel_subscriptions(
        self,
        *,
        channel_id: str,
        body: list[_schemas.ChannelTopic] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChannelTopicEntityListing:
        """Replace the current list of subscriptions with a new list.

        PUT /api/v2/notifications/channels/{channelId}/subscriptions
        OAuth Scopes: notifications
        Query params: ignoreErrors
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-notifications-channels--channelId--subscriptions
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/notifications/channels/{channelId}/subscriptions',
            path_params={'channelId': channel_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_notifications_channel_subscriptions(
        self,
        *,
        channel_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Remove all subscriptions

        DELETE /api/v2/notifications/channels/{channelId}/subscriptions
        OAuth Scopes: notifications
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-notifications-channels--channelId--subscriptions
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/notifications/channels/{channelId}/subscriptions',
            path_params={'channelId': channel_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncNotificationsApi:
    """Asynchronous Notifications API (8 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_notifications_availabletopics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AvailableTopicEntityListing:
        """Get available notification topics.

        GET /api/v2/notifications/availabletopics
        OAuth Scopes: notifications
        Query params: expand, includePreview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-notifications-availabletopics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/notifications/availabletopics',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_notifications_channels(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChannelEntityListing:
        """The list of existing channels

        GET /api/v2/notifications/channels
        OAuth Scopes: notifications
        Query params: includechannels
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-notifications-channels
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/notifications/channels',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_notifications_channels(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Channel:
        """Create a new channel

        POST /api/v2/notifications/channels
        OAuth Scopes: notifications
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-notifications-channels
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/notifications/channels',
            headers=headers,
            timeout=timeout,
        )

    async def head_notifications_channel(
        self,
        *,
        channel_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Verify a channel still exists and is valid

        HEAD /api/v2/notifications/channels/{channelId}
        OAuth Scopes: notifications
        Docs: https://developer.genesys.cloud/devapps/api-explorer#head-api-v2-notifications-channels--channelId-
        """
        return await self._http.request(
            method='HEAD',
            path='/api/v2/notifications/channels/{channelId}',
            path_params={'channelId': channel_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_notifications_channel_subscriptions(
        self,
        *,
        channel_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChannelTopicEntityListing:
        """The list of all subscriptions for this channel

        GET /api/v2/notifications/channels/{channelId}/subscriptions
        OAuth Scopes: notifications
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-notifications-channels--channelId--subscriptions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/notifications/channels/{channelId}/subscriptions',
            path_params={'channelId': channel_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_notifications_channel_subscriptions(
        self,
        *,
        channel_id: str,
        body: list[_schemas.ChannelTopic] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChannelTopicEntityListing:
        """Add a list of subscriptions to the existing list of subscriptions

        POST /api/v2/notifications/channels/{channelId}/subscriptions
        OAuth Scopes: notifications
        Query params: ignoreErrors
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-notifications-channels--channelId--subscriptions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/notifications/channels/{channelId}/subscriptions',
            path_params={'channelId': channel_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_notifications_channel_subscriptions(
        self,
        *,
        channel_id: str,
        body: list[_schemas.ChannelTopic] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChannelTopicEntityListing:
        """Replace the current list of subscriptions with a new list.

        PUT /api/v2/notifications/channels/{channelId}/subscriptions
        OAuth Scopes: notifications
        Query params: ignoreErrors
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-notifications-channels--channelId--subscriptions
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/notifications/channels/{channelId}/subscriptions',
            path_params={'channelId': channel_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_notifications_channel_subscriptions(
        self,
        *,
        channel_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Remove all subscriptions

        DELETE /api/v2/notifications/channels/{channelId}/subscriptions
        OAuth Scopes: notifications
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-notifications-channels--channelId--subscriptions
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/notifications/channels/{channelId}/subscriptions',
            path_params={'channelId': channel_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['NotificationsApi', 'AsyncNotificationsApi']
