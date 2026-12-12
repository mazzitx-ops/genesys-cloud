"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Chat (chat) — 34 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class ChatApi:
    """Synchronous Chat API (34 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_chats_message(
        self,
        *,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatMessageResponse:
        """Get a message

        GET /api/v2/chats/messages/{messageId}
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:1on1Message:view, chat:chat:access, chat:room:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-messages--messageId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/messages/{messageId}',
            path_params={'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    def put_chats_message_reactions(
        self,
        *,
        message_id: str,
        body: _schemas.ChatReactionUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update reactions to a message

        PUT /api/v2/chats/messages/{messageId}/reactions
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:reactions:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-chats-messages--messageId--reactions
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/chats/messages/{messageId}/reactions',
            path_params={'messageId': message_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_chats_rooms(
        self,
        *,
        body: _schemas.CreateRoomRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateRoomResponse:
        """Create an adhoc room

        POST /api/v2/chats/rooms
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-rooms
        """
        return self._http.request(
            method='POST',
            path='/api/v2/chats/rooms',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_chats_room(
        self,
        *,
        room_jid: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Room:
        """Get a room

        GET /api/v2/chats/rooms/{roomJid}
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/rooms/{roomJid}',
            path_params={'roomJid': room_jid},
            headers=headers,
            timeout=timeout,
        )

    def patch_chats_room(
        self,
        *,
        room_jid: str,
        body: _schemas.RoomUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set properties for a room

        PATCH /api/v2/chats/rooms/{roomJid}
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:room:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-rooms--roomJid-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/chats/rooms/{roomJid}',
            path_params={'roomJid': room_jid},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_chats_room_messages(
        self,
        *,
        room_jid: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatMessageEntityListing:
        """Get a room's message history

        GET /api/v2/chats/rooms/{roomJid}/messages
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:view
        Query params: limit, before, after, excludeMetadata
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid--messages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/rooms/{roomJid}/messages',
            path_params={'roomJid': room_jid},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_chats_room_messages(
        self,
        *,
        room_jid: str,
        body: _schemas.SendMessageBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSendMessageResponse:
        """Send a message to a room

        POST /api/v2/chats/rooms/{roomJid}/messages
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:roomMessage:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-rooms--roomJid--messages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/chats/rooms/{roomJid}/messages',
            path_params={'roomJid': room_jid},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_chats_room_messages_pins(
        self,
        *,
        room_jid: str,
        body: _schemas.PinnedMessageRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add pinned messages for a room, up to a maximum of 5 pinned messages

        POST /api/v2/chats/rooms/{roomJid}/messages/pins
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-rooms--roomJid--messages-pins
        """
        return self._http.request(
            method='POST',
            path='/api/v2/chats/rooms/{roomJid}/messages/pins',
            path_params={'roomJid': room_jid},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_chats_room_messages_pin(
        self,
        *,
        room_jid: str,
        pinned_message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a pinned message from a room

        DELETE /api/v2/chats/rooms/{roomJid}/messages/pins/{pinnedMessageId}
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:room:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-rooms--roomJid--messages-pins--pinnedMessageId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/chats/rooms/{roomJid}/messages/pins/{pinnedMessageId}',
            path_params={'roomJid': room_jid, 'pinnedMessageId': pinned_message_id},
            headers=headers,
            timeout=timeout,
        )

    def get_chats_room_message(
        self,
        *,
        room_jid: str,
        message_ids: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatMessageEntityListing:
        """Get messages by id(s) from a room

        GET /api/v2/chats/rooms/{roomJid}/messages/{messageIds}
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid--messages--messageIds-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/rooms/{roomJid}/messages/{messageIds}',
            path_params={'roomJid': room_jid, 'messageIds': message_ids},
            headers=headers,
            timeout=timeout,
        )

    def patch_chats_room_message(
        self,
        *,
        room_jid: str,
        message_id: str,
        body: _schemas.SendMessageBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSendMessageResponse:
        """Edit a message in a room

        PATCH /api/v2/chats/rooms/{roomJid}/messages/{messageId}
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:roomMessage:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-rooms--roomJid--messages--messageId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/chats/rooms/{roomJid}/messages/{messageId}',
            path_params={'roomJid': room_jid, 'messageId': message_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_chats_room_message(
        self,
        *,
        room_jid: str,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a message in a room

        DELETE /api/v2/chats/rooms/{roomJid}/messages/{messageId}
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:roomMessage:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-rooms--roomJid--messages--messageId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/chats/rooms/{roomJid}/messages/{messageId}',
            path_params={'roomJid': room_jid, 'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    def get_chats_room_participants(
        self,
        *,
        room_jid: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoomParticipantsResponse:
        """Get room participants in a room

        GET /api/v2/chats/rooms/{roomJid}/participants
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:view
        Query params: notify
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid--participants
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/rooms/{roomJid}/participants',
            path_params={'roomJid': room_jid},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_chats_room_participant(
        self,
        *,
        room_jid: str,
        participant_jid: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoomParticipant:
        """Get a room participant

        GET /api/v2/chats/rooms/{roomJid}/participants/{participantJid}
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid--participants--participantJid-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/rooms/{roomJid}/participants/{participantJid}',
            path_params={'roomJid': room_jid, 'participantJid': participant_jid},
            headers=headers,
            timeout=timeout,
        )

    def post_chats_room_participant(
        self,
        *,
        room_jid: str,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Join a room

        POST /api/v2/chats/rooms/{roomJid}/participants/{userId}
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:participant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-rooms--roomJid--participants--userId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/chats/rooms/{roomJid}/participants/{userId}',
            path_params={'roomJid': room_jid, 'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_chats_room_participant(
        self,
        *,
        room_jid: str,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a user from a room.

        DELETE /api/v2/chats/rooms/{roomJid}/participants/{userId}
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:participant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-rooms--roomJid--participants--userId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/chats/rooms/{roomJid}/participants/{userId}',
            path_params={'roomJid': room_jid, 'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_chats_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSettings:
        """Get Chat Settings.

        GET /api/v2/chats/settings
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:setting:edit, chat:setting:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_chats_settings(
        self,
        *,
        body: _schemas.ChatSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSettings:
        """Update Chat Settings.

        PUT /api/v2/chats/settings
        OAuth Scopes: organization
        Permissions (ANY): chat:setting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-chats-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/chats/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_chats_settings(
        self,
        *,
        body: _schemas.ChatSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSettings:
        """Patch Chat Settings.

        PATCH /api/v2/chats/settings
        OAuth Scopes: organization
        Permissions (ANY): chat:setting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/chats/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_chats_thread_messages(
        self,
        *,
        thread_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatMessageEntityListing:
        """Get history by thread

        GET /api/v2/chats/threads/{threadId}/messages
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:view
        Query params: limit, before, after, excludeMetadata
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-threads--threadId--messages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/threads/{threadId}/messages',
            path_params={'threadId': thread_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_chats_users_me_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserSettingsForChat:
        """Get a user's chat settings

        GET /api/v2/chats/users/me/settings
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users-me-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/users/me/settings',
            headers=headers,
            timeout=timeout,
        )

    def post_chats_users_me_settings(
        self,
        *,
        body: _schemas.UserChatSettingsPost | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Create a user's chat settings

        POST /api/v2/chats/users/me/settings
        OAuth Scopes: organization
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-users-me-settings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/chats/users/me/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_chats_users_me_settings(
        self,
        *,
        body: _schemas.UserSettingsForChat | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserSettingsForChat:
        """Update a user's chat settings

        PATCH /api/v2/chats/users/me/settings
        OAuth Scopes: organization
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-users-me-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/chats/users/me/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_chats_users_me_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a user's chat settings

        DELETE /api/v2/chats/users/me/settings
        OAuth Scopes: organization
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-users-me-settings
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/chats/users/me/settings',
            headers=headers,
            timeout=timeout,
        )

    def get_chats_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OneOnOne:
        """Get information for a 1on1

        GET /api/v2/chats/users/{userId}
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:1on1:view, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users--userId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_chats_user_messages(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatMessageResponse:
        """Get 1on1 History between a user

        GET /api/v2/chats/users/{userId}/messages
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:1on1Message:view, chat:chat:access
        Query params: limit, before, after, excludeMetadata
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users--userId--messages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/users/{userId}/messages',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_chats_user_messages(
        self,
        *,
        user_id: str,
        body: _schemas.SendMessageBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSendMessageResponse:
        """Send a message to a user

        POST /api/v2/chats/users/{userId}/messages
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:1on1Message:add, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-users--userId--messages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/chats/users/{userId}/messages',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_chats_user_messages_pins(
        self,
        *,
        user_id: str,
        body: _schemas.PinnedMessageRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add pinned messages for a 1on1, up to a maximum of 5 pinned messages

        POST /api/v2/chats/users/{userId}/messages/pins
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:1on1:edit, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-users--userId--messages-pins
        """
        return self._http.request(
            method='POST',
            path='/api/v2/chats/users/{userId}/messages/pins',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_chats_user_messages_pin(
        self,
        *,
        user_id: str,
        pinned_message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a pinned message from a 1on1

        DELETE /api/v2/chats/users/{userId}/messages/pins/{pinnedMessageId}
        OAuth Scopes: organization
        Permissions (ANY): chat:1on1:edit, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-users--userId--messages-pins--pinnedMessageId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/chats/users/{userId}/messages/pins/{pinnedMessageId}',
            path_params={'userId': user_id, 'pinnedMessageId': pinned_message_id},
            headers=headers,
            timeout=timeout,
        )

    def get_chats_user_message(
        self,
        *,
        user_id: str,
        message_ids: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatMessageEntityListing:
        """Get messages by id(s) from a 1on1

        GET /api/v2/chats/users/{userId}/messages/{messageIds}
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:1on1Message:view, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users--userId--messages--messageIds-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/users/{userId}/messages/{messageIds}',
            path_params={'userId': user_id, 'messageIds': message_ids},
            headers=headers,
            timeout=timeout,
        )

    def patch_chats_user_message(
        self,
        *,
        user_id: str,
        message_id: str,
        body: _schemas.SendMessageBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSendMessageResponse:
        """Edit a message to a user

        PATCH /api/v2/chats/users/{userId}/messages/{messageId}
        OAuth Scopes: organization
        Permissions (ANY): chat:1on1Message:view, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-users--userId--messages--messageId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/chats/users/{userId}/messages/{messageId}',
            path_params={'userId': user_id, 'messageId': message_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_chats_user_message(
        self,
        *,
        user_id: str,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a message to a user

        DELETE /api/v2/chats/users/{userId}/messages/{messageId}
        OAuth Scopes: organization
        Permissions (ANY): chat:1on1Message:delete, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-users--userId--messages--messageId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/chats/users/{userId}/messages/{messageId}',
            path_params={'userId': user_id, 'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    def get_chats_user_settings(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatUserSettings:
        """Get a user's chat settings

        GET /api/v2/chats/users/{userId}/settings
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:setting:view, chat:usersettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users--userId--settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/chats/users/{userId}/settings',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_chats_user_settings(
        self,
        *,
        user_id: str,
        body: _schemas.ChatUserSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatUserSettings:
        """Update a user's chat settings

        PATCH /api/v2/chats/users/{userId}/settings
        OAuth Scopes: organization
        Permissions (ANY): chat:setting:edit, chat:usersettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-users--userId--settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/chats/users/{userId}/settings',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncChatApi:
    """Asynchronous Chat API (34 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_chats_message(
        self,
        *,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatMessageResponse:
        """Get a message

        GET /api/v2/chats/messages/{messageId}
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:1on1Message:view, chat:chat:access, chat:room:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-messages--messageId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/messages/{messageId}',
            path_params={'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_chats_message_reactions(
        self,
        *,
        message_id: str,
        body: _schemas.ChatReactionUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update reactions to a message

        PUT /api/v2/chats/messages/{messageId}/reactions
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:reactions:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-chats-messages--messageId--reactions
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/chats/messages/{messageId}/reactions',
            path_params={'messageId': message_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_chats_rooms(
        self,
        *,
        body: _schemas.CreateRoomRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateRoomResponse:
        """Create an adhoc room

        POST /api/v2/chats/rooms
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-rooms
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/chats/rooms',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_chats_room(
        self,
        *,
        room_jid: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Room:
        """Get a room

        GET /api/v2/chats/rooms/{roomJid}
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/rooms/{roomJid}',
            path_params={'roomJid': room_jid},
            headers=headers,
            timeout=timeout,
        )

    async def patch_chats_room(
        self,
        *,
        room_jid: str,
        body: _schemas.RoomUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set properties for a room

        PATCH /api/v2/chats/rooms/{roomJid}
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:room:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-rooms--roomJid-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/chats/rooms/{roomJid}',
            path_params={'roomJid': room_jid},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_chats_room_messages(
        self,
        *,
        room_jid: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatMessageEntityListing:
        """Get a room's message history

        GET /api/v2/chats/rooms/{roomJid}/messages
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:view
        Query params: limit, before, after, excludeMetadata
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid--messages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/rooms/{roomJid}/messages',
            path_params={'roomJid': room_jid},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_chats_room_messages(
        self,
        *,
        room_jid: str,
        body: _schemas.SendMessageBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSendMessageResponse:
        """Send a message to a room

        POST /api/v2/chats/rooms/{roomJid}/messages
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:roomMessage:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-rooms--roomJid--messages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/chats/rooms/{roomJid}/messages',
            path_params={'roomJid': room_jid},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_chats_room_messages_pins(
        self,
        *,
        room_jid: str,
        body: _schemas.PinnedMessageRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add pinned messages for a room, up to a maximum of 5 pinned messages

        POST /api/v2/chats/rooms/{roomJid}/messages/pins
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-rooms--roomJid--messages-pins
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/chats/rooms/{roomJid}/messages/pins',
            path_params={'roomJid': room_jid},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_chats_room_messages_pin(
        self,
        *,
        room_jid: str,
        pinned_message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a pinned message from a room

        DELETE /api/v2/chats/rooms/{roomJid}/messages/pins/{pinnedMessageId}
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:room:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-rooms--roomJid--messages-pins--pinnedMessageId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/chats/rooms/{roomJid}/messages/pins/{pinnedMessageId}',
            path_params={'roomJid': room_jid, 'pinnedMessageId': pinned_message_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_chats_room_message(
        self,
        *,
        room_jid: str,
        message_ids: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatMessageEntityListing:
        """Get messages by id(s) from a room

        GET /api/v2/chats/rooms/{roomJid}/messages/{messageIds}
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid--messages--messageIds-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/rooms/{roomJid}/messages/{messageIds}',
            path_params={'roomJid': room_jid, 'messageIds': message_ids},
            headers=headers,
            timeout=timeout,
        )

    async def patch_chats_room_message(
        self,
        *,
        room_jid: str,
        message_id: str,
        body: _schemas.SendMessageBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSendMessageResponse:
        """Edit a message in a room

        PATCH /api/v2/chats/rooms/{roomJid}/messages/{messageId}
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:roomMessage:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-rooms--roomJid--messages--messageId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/chats/rooms/{roomJid}/messages/{messageId}',
            path_params={'roomJid': room_jid, 'messageId': message_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_chats_room_message(
        self,
        *,
        room_jid: str,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a message in a room

        DELETE /api/v2/chats/rooms/{roomJid}/messages/{messageId}
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:roomMessage:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-rooms--roomJid--messages--messageId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/chats/rooms/{roomJid}/messages/{messageId}',
            path_params={'roomJid': room_jid, 'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_chats_room_participants(
        self,
        *,
        room_jid: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoomParticipantsResponse:
        """Get room participants in a room

        GET /api/v2/chats/rooms/{roomJid}/participants
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:view
        Query params: notify
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid--participants
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/rooms/{roomJid}/participants',
            path_params={'roomJid': room_jid},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_chats_room_participant(
        self,
        *,
        room_jid: str,
        participant_jid: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RoomParticipant:
        """Get a room participant

        GET /api/v2/chats/rooms/{roomJid}/participants/{participantJid}
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-rooms--roomJid--participants--participantJid-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/rooms/{roomJid}/participants/{participantJid}',
            path_params={'roomJid': room_jid, 'participantJid': participant_jid},
            headers=headers,
            timeout=timeout,
        )

    async def post_chats_room_participant(
        self,
        *,
        room_jid: str,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Join a room

        POST /api/v2/chats/rooms/{roomJid}/participants/{userId}
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:participant:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-rooms--roomJid--participants--userId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/chats/rooms/{roomJid}/participants/{userId}',
            path_params={'roomJid': room_jid, 'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_chats_room_participant(
        self,
        *,
        room_jid: str,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a user from a room.

        DELETE /api/v2/chats/rooms/{roomJid}/participants/{userId}
        OAuth Scopes: organization
        Permissions (ANY): chat:chat:access, chat:participant:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-rooms--roomJid--participants--userId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/chats/rooms/{roomJid}/participants/{userId}',
            path_params={'roomJid': room_jid, 'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_chats_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSettings:
        """Get Chat Settings.

        GET /api/v2/chats/settings
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:setting:edit, chat:setting:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_chats_settings(
        self,
        *,
        body: _schemas.ChatSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSettings:
        """Update Chat Settings.

        PUT /api/v2/chats/settings
        OAuth Scopes: organization
        Permissions (ANY): chat:setting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-chats-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/chats/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_chats_settings(
        self,
        *,
        body: _schemas.ChatSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSettings:
        """Patch Chat Settings.

        PATCH /api/v2/chats/settings
        OAuth Scopes: organization
        Permissions (ANY): chat:setting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/chats/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_chats_thread_messages(
        self,
        *,
        thread_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatMessageEntityListing:
        """Get history by thread

        GET /api/v2/chats/threads/{threadId}/messages
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:chat:access, chat:room:view
        Query params: limit, before, after, excludeMetadata
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-threads--threadId--messages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/threads/{threadId}/messages',
            path_params={'threadId': thread_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_chats_users_me_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserSettingsForChat:
        """Get a user's chat settings

        GET /api/v2/chats/users/me/settings
        OAuth Scopes: organization, organization:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users-me-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/users/me/settings',
            headers=headers,
            timeout=timeout,
        )

    async def post_chats_users_me_settings(
        self,
        *,
        body: _schemas.UserChatSettingsPost | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Create a user's chat settings

        POST /api/v2/chats/users/me/settings
        OAuth Scopes: organization
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-users-me-settings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/chats/users/me/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_chats_users_me_settings(
        self,
        *,
        body: _schemas.UserSettingsForChat | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserSettingsForChat:
        """Update a user's chat settings

        PATCH /api/v2/chats/users/me/settings
        OAuth Scopes: organization
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-users-me-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/chats/users/me/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_chats_users_me_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a user's chat settings

        DELETE /api/v2/chats/users/me/settings
        OAuth Scopes: organization
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-users-me-settings
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/chats/users/me/settings',
            headers=headers,
            timeout=timeout,
        )

    async def get_chats_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OneOnOne:
        """Get information for a 1on1

        GET /api/v2/chats/users/{userId}
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:1on1:view, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users--userId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_chats_user_messages(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatMessageResponse:
        """Get 1on1 History between a user

        GET /api/v2/chats/users/{userId}/messages
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:1on1Message:view, chat:chat:access
        Query params: limit, before, after, excludeMetadata
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users--userId--messages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/users/{userId}/messages',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_chats_user_messages(
        self,
        *,
        user_id: str,
        body: _schemas.SendMessageBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSendMessageResponse:
        """Send a message to a user

        POST /api/v2/chats/users/{userId}/messages
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:1on1Message:add, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-users--userId--messages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/chats/users/{userId}/messages',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_chats_user_messages_pins(
        self,
        *,
        user_id: str,
        body: _schemas.PinnedMessageRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add pinned messages for a 1on1, up to a maximum of 5 pinned messages

        POST /api/v2/chats/users/{userId}/messages/pins
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:1on1:edit, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-chats-users--userId--messages-pins
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/chats/users/{userId}/messages/pins',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_chats_user_messages_pin(
        self,
        *,
        user_id: str,
        pinned_message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a pinned message from a 1on1

        DELETE /api/v2/chats/users/{userId}/messages/pins/{pinnedMessageId}
        OAuth Scopes: organization
        Permissions (ANY): chat:1on1:edit, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-users--userId--messages-pins--pinnedMessageId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/chats/users/{userId}/messages/pins/{pinnedMessageId}',
            path_params={'userId': user_id, 'pinnedMessageId': pinned_message_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_chats_user_message(
        self,
        *,
        user_id: str,
        message_ids: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatMessageEntityListing:
        """Get messages by id(s) from a 1on1

        GET /api/v2/chats/users/{userId}/messages/{messageIds}
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:1on1Message:view, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users--userId--messages--messageIds-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/users/{userId}/messages/{messageIds}',
            path_params={'userId': user_id, 'messageIds': message_ids},
            headers=headers,
            timeout=timeout,
        )

    async def patch_chats_user_message(
        self,
        *,
        user_id: str,
        message_id: str,
        body: _schemas.SendMessageBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatSendMessageResponse:
        """Edit a message to a user

        PATCH /api/v2/chats/users/{userId}/messages/{messageId}
        OAuth Scopes: organization
        Permissions (ANY): chat:1on1Message:view, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-users--userId--messages--messageId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/chats/users/{userId}/messages/{messageId}',
            path_params={'userId': user_id, 'messageId': message_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_chats_user_message(
        self,
        *,
        user_id: str,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a message to a user

        DELETE /api/v2/chats/users/{userId}/messages/{messageId}
        OAuth Scopes: organization
        Permissions (ANY): chat:1on1Message:delete, chat:chat:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-chats-users--userId--messages--messageId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/chats/users/{userId}/messages/{messageId}',
            path_params={'userId': user_id, 'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_chats_user_settings(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatUserSettings:
        """Get a user's chat settings

        GET /api/v2/chats/users/{userId}/settings
        OAuth Scopes: organization, organization:readonly
        Permissions (ANY): chat:setting:view, chat:usersettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-chats-users--userId--settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/chats/users/{userId}/settings',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_chats_user_settings(
        self,
        *,
        user_id: str,
        body: _schemas.ChatUserSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChatUserSettings:
        """Update a user's chat settings

        PATCH /api/v2/chats/users/{userId}/settings
        OAuth Scopes: organization
        Permissions (ANY): chat:setting:edit, chat:usersettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-chats-users--userId--settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/chats/users/{userId}/settings',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['ChatApi', 'AsyncChatApi']
