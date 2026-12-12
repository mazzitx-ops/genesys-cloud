"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Voicemail (voicemail) — 27 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class VoicemailApi:
    """Synchronous Voicemail API (27 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_voicemail_group_mailbox(
        self,
        *,
        group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMailboxInfo:
        """Get the group's mailbox information

        GET /api/v2/voicemail/groups/{groupId}/mailbox
        OAuth Scopes: voicemail, voicemail:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-groups--groupId--mailbox
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/groups/{groupId}/mailbox',
            path_params={'groupId': group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_group_messages(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessageEntityListing:
        """List voicemail messages

        GET /api/v2/voicemail/groups/{groupId}/messages
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-groups--groupId--messages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/groups/{groupId}/messages',
            path_params={'groupId': group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_group_policy(
        self,
        *,
        group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailGroupPolicy:
        """Get a group's voicemail policy

        GET /api/v2/voicemail/groups/{groupId}/policy
        OAuth Scopes: voicemail, voicemail:readonly
        Permissions (ANY): voicemail:groupPolicy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-groups--groupId--policy
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/groups/{groupId}/policy',
            path_params={'groupId': group_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_voicemail_group_policy(
        self,
        *,
        group_id: str,
        body: _schemas.VoicemailGroupPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailGroupPolicy:
        """Update a group's voicemail policy

        PATCH /api/v2/voicemail/groups/{groupId}/policy
        OAuth Scopes: voicemail
        Permissions (ANY): voicemail:groupPolicy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-voicemail-groups--groupId--policy
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/voicemail/groups/{groupId}/policy',
            path_params={'groupId': group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_mailbox(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMailboxInfo:
        """Get the current user's mailbox information

        GET /api/v2/voicemail/mailbox
        OAuth Scopes: voicemail, voicemail:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-mailbox
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/mailbox',
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_me_mailbox(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMailboxInfo:
        """Get the current user's mailbox information

        GET /api/v2/voicemail/me/mailbox
        OAuth Scopes: voicemail, voicemail:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-me-mailbox
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/me/mailbox',
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_me_messages(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessageEntityListing:
        """List voicemail messages

        GET /api/v2/voicemail/me/messages
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-me-messages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/me/messages',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_me_policy(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailUserPolicy:
        """Get the current user's voicemail policy

        GET /api/v2/voicemail/me/policy
        OAuth Scopes: voicemail, voicemail:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-me-policy
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/me/policy',
            headers=headers,
            timeout=timeout,
        )

    def patch_voicemail_me_policy(
        self,
        *,
        body: _schemas.VoicemailUserPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailUserPolicy:
        """Update the current user's voicemail policy

        PATCH /api/v2/voicemail/me/policy
        OAuth Scopes: voicemail
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-voicemail-me-policy
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/voicemail/me/policy',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_messages(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessageEntityListing:
        """List voicemail messages

        GET /api/v2/voicemail/messages
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: ids, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-messages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/messages',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_voicemail_messages(
        self,
        *,
        body: _schemas.CopyVoicemailMessage | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessage:
        """Copy a voicemail message to a user or group

        POST /api/v2/voicemail/messages
        OAuth Scopes: voicemail
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-voicemail-messages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/voicemail/messages',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_voicemail_messages(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete all voicemail messages

        DELETE /api/v2/voicemail/messages
        OAuth Scopes: voicemail
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-voicemail-messages
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/voicemail/messages',
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_message(
        self,
        *,
        message_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessage:
        """Get a voicemail message

        GET /api/v2/voicemail/messages/{messageId}
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-messages--messageId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/messages/{messageId}',
            path_params={'messageId': message_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_voicemail_message(
        self,
        *,
        message_id: str,
        body: _schemas.VoicemailMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessage:
        """Update a voicemail message

        PUT /api/v2/voicemail/messages/{messageId}
        OAuth Scopes: voicemail
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-voicemail-messages--messageId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/voicemail/messages/{messageId}',
            path_params={'messageId': message_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_voicemail_message(
        self,
        *,
        message_id: str,
        body: _schemas.VoicemailMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessage:
        """Update a voicemail message

        PATCH /api/v2/voicemail/messages/{messageId}
        OAuth Scopes: voicemail
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-voicemail-messages--messageId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/voicemail/messages/{messageId}',
            path_params={'messageId': message_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_voicemail_message(
        self,
        *,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a voicemail message.

        DELETE /api/v2/voicemail/messages/{messageId}
        OAuth Scopes: voicemail
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-voicemail-messages--messageId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/voicemail/messages/{messageId}',
            path_params={'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_message_media(
        self,
        *,
        message_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMediaInfo:
        """Get media playback URI for this voicemail message

        GET /api/v2/voicemail/messages/{messageId}/media
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: formatId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-messages--messageId--media
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/messages/{messageId}/media',
            path_params={'messageId': message_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_policy(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailOrganizationPolicy:
        """Get a policy

        GET /api/v2/voicemail/policy
        OAuth Scopes: voicemail, voicemail:readonly
        Permissions (ALL): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-policy
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/policy',
            headers=headers,
            timeout=timeout,
        )

    def put_voicemail_policy(
        self,
        *,
        body: _schemas.VoicemailOrganizationPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailOrganizationPolicy:
        """Update a policy

        PUT /api/v2/voicemail/policy
        OAuth Scopes: voicemail
        Permissions (ALL): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-voicemail-policy
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/voicemail/policy',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_queue_messages(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessageEntityListing:
        """List voicemail messages

        GET /api/v2/voicemail/queues/{queueId}/messages
        OAuth Scopes: voicemail, voicemail:readonly
        Permissions (ANY): voicemail:acdvoicemail:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-queues--queueId--messages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/queues/{queueId}/messages',
            path_params={'queueId': queue_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailsSearchResponse:
        """Search voicemails using the q64 value returned from a previous search

        GET /api/v2/voicemail/search
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_voicemail_search(
        self,
        *,
        body: _schemas.VoicemailSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailsSearchResponse:
        """Search voicemails

        POST /api/v2/voicemail/search
        OAuth Scopes: voicemail, voicemail:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-voicemail-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/voicemail/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_userpolicy(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailUserPolicy:
        """Get a user's voicemail policy

        GET /api/v2/voicemail/userpolicies/{userId}
        OAuth Scopes: voicemail, voicemail:readonly
        Permissions (ANY): telephony:plugin:all, voicemail:userPolicy:viewOther
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-userpolicies--userId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/userpolicies/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def put_voicemail_userpolicy(
        self,
        *,
        user_id: str,
        body: _schemas.VoicemailUserPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailUserPolicy:
        """Update a user's voicemail policy

        PUT /api/v2/voicemail/userpolicies/{userId}
        OAuth Scopes: voicemail
        Permissions (ANY): telephony:plugin:all, voicemail:userPolicy:viewOther
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-voicemail-userpolicies--userId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/voicemail/userpolicies/{userId}',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_voicemail_userpolicy(
        self,
        *,
        user_id: str,
        body: _schemas.VoicemailUserPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailUserPolicy:
        """Update a user's voicemail policy

        PATCH /api/v2/voicemail/userpolicies/{userId}
        OAuth Scopes: voicemail
        Permissions (ANY): telephony:plugin:all, voicemail:userPolicy:viewOther
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-voicemail-userpolicies--userId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/voicemail/userpolicies/{userId}',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_user_mailbox(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMailboxInfo:
        """Get a user's mailbox information

        GET /api/v2/voicemail/users/{userId}/mailbox
        OAuth Scopes: voicemail, voicemail:readonly
        Permissions (ANY): voicemail:mailbox:viewOther
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-users--userId--mailbox
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/users/{userId}/mailbox',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_voicemail_user_messages(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessageEntityListing:
        """List voicemail messages

        GET /api/v2/voicemail/users/{userId}/messages
        OAuth Scopes: voicemail, voicemail:readonly
        Permissions (ANY): voicemail:voicemail:viewOther
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-users--userId--messages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/voicemail/users/{userId}/messages',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncVoicemailApi:
    """Asynchronous Voicemail API (27 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_voicemail_group_mailbox(
        self,
        *,
        group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMailboxInfo:
        """Get the group's mailbox information

        GET /api/v2/voicemail/groups/{groupId}/mailbox
        OAuth Scopes: voicemail, voicemail:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-groups--groupId--mailbox
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/groups/{groupId}/mailbox',
            path_params={'groupId': group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_group_messages(
        self,
        *,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessageEntityListing:
        """List voicemail messages

        GET /api/v2/voicemail/groups/{groupId}/messages
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-groups--groupId--messages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/groups/{groupId}/messages',
            path_params={'groupId': group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_group_policy(
        self,
        *,
        group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailGroupPolicy:
        """Get a group's voicemail policy

        GET /api/v2/voicemail/groups/{groupId}/policy
        OAuth Scopes: voicemail, voicemail:readonly
        Permissions (ANY): voicemail:groupPolicy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-groups--groupId--policy
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/groups/{groupId}/policy',
            path_params={'groupId': group_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_voicemail_group_policy(
        self,
        *,
        group_id: str,
        body: _schemas.VoicemailGroupPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailGroupPolicy:
        """Update a group's voicemail policy

        PATCH /api/v2/voicemail/groups/{groupId}/policy
        OAuth Scopes: voicemail
        Permissions (ANY): voicemail:groupPolicy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-voicemail-groups--groupId--policy
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/voicemail/groups/{groupId}/policy',
            path_params={'groupId': group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_mailbox(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMailboxInfo:
        """Get the current user's mailbox information

        GET /api/v2/voicemail/mailbox
        OAuth Scopes: voicemail, voicemail:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-mailbox
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/mailbox',
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_me_mailbox(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMailboxInfo:
        """Get the current user's mailbox information

        GET /api/v2/voicemail/me/mailbox
        OAuth Scopes: voicemail, voicemail:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-me-mailbox
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/me/mailbox',
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_me_messages(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessageEntityListing:
        """List voicemail messages

        GET /api/v2/voicemail/me/messages
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-me-messages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/me/messages',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_me_policy(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailUserPolicy:
        """Get the current user's voicemail policy

        GET /api/v2/voicemail/me/policy
        OAuth Scopes: voicemail, voicemail:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-me-policy
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/me/policy',
            headers=headers,
            timeout=timeout,
        )

    async def patch_voicemail_me_policy(
        self,
        *,
        body: _schemas.VoicemailUserPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailUserPolicy:
        """Update the current user's voicemail policy

        PATCH /api/v2/voicemail/me/policy
        OAuth Scopes: voicemail
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-voicemail-me-policy
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/voicemail/me/policy',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_messages(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessageEntityListing:
        """List voicemail messages

        GET /api/v2/voicemail/messages
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: ids, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-messages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/messages',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_voicemail_messages(
        self,
        *,
        body: _schemas.CopyVoicemailMessage | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessage:
        """Copy a voicemail message to a user or group

        POST /api/v2/voicemail/messages
        OAuth Scopes: voicemail
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-voicemail-messages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/voicemail/messages',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_voicemail_messages(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete all voicemail messages

        DELETE /api/v2/voicemail/messages
        OAuth Scopes: voicemail
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-voicemail-messages
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/voicemail/messages',
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_message(
        self,
        *,
        message_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessage:
        """Get a voicemail message

        GET /api/v2/voicemail/messages/{messageId}
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-messages--messageId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/messages/{messageId}',
            path_params={'messageId': message_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_voicemail_message(
        self,
        *,
        message_id: str,
        body: _schemas.VoicemailMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessage:
        """Update a voicemail message

        PUT /api/v2/voicemail/messages/{messageId}
        OAuth Scopes: voicemail
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-voicemail-messages--messageId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/voicemail/messages/{messageId}',
            path_params={'messageId': message_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_voicemail_message(
        self,
        *,
        message_id: str,
        body: _schemas.VoicemailMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessage:
        """Update a voicemail message

        PATCH /api/v2/voicemail/messages/{messageId}
        OAuth Scopes: voicemail
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-voicemail-messages--messageId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/voicemail/messages/{messageId}',
            path_params={'messageId': message_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_voicemail_message(
        self,
        *,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a voicemail message.

        DELETE /api/v2/voicemail/messages/{messageId}
        OAuth Scopes: voicemail
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-voicemail-messages--messageId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/voicemail/messages/{messageId}',
            path_params={'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_message_media(
        self,
        *,
        message_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMediaInfo:
        """Get media playback URI for this voicemail message

        GET /api/v2/voicemail/messages/{messageId}/media
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: formatId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-messages--messageId--media
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/messages/{messageId}/media',
            path_params={'messageId': message_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_policy(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailOrganizationPolicy:
        """Get a policy

        GET /api/v2/voicemail/policy
        OAuth Scopes: voicemail, voicemail:readonly
        Permissions (ALL): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-policy
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/policy',
            headers=headers,
            timeout=timeout,
        )

    async def put_voicemail_policy(
        self,
        *,
        body: _schemas.VoicemailOrganizationPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailOrganizationPolicy:
        """Update a policy

        PUT /api/v2/voicemail/policy
        OAuth Scopes: voicemail
        Permissions (ALL): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-voicemail-policy
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/voicemail/policy',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_queue_messages(
        self,
        *,
        queue_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessageEntityListing:
        """List voicemail messages

        GET /api/v2/voicemail/queues/{queueId}/messages
        OAuth Scopes: voicemail, voicemail:readonly
        Permissions (ANY): voicemail:acdvoicemail:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-queues--queueId--messages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/queues/{queueId}/messages',
            path_params={'queueId': queue_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailsSearchResponse:
        """Search voicemails using the q64 value returned from a previous search

        GET /api/v2/voicemail/search
        OAuth Scopes: voicemail, voicemail:readonly
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_voicemail_search(
        self,
        *,
        body: _schemas.VoicemailSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailsSearchResponse:
        """Search voicemails

        POST /api/v2/voicemail/search
        OAuth Scopes: voicemail, voicemail:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-voicemail-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/voicemail/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_userpolicy(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailUserPolicy:
        """Get a user's voicemail policy

        GET /api/v2/voicemail/userpolicies/{userId}
        OAuth Scopes: voicemail, voicemail:readonly
        Permissions (ANY): telephony:plugin:all, voicemail:userPolicy:viewOther
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-userpolicies--userId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/userpolicies/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_voicemail_userpolicy(
        self,
        *,
        user_id: str,
        body: _schemas.VoicemailUserPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailUserPolicy:
        """Update a user's voicemail policy

        PUT /api/v2/voicemail/userpolicies/{userId}
        OAuth Scopes: voicemail
        Permissions (ANY): telephony:plugin:all, voicemail:userPolicy:viewOther
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-voicemail-userpolicies--userId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/voicemail/userpolicies/{userId}',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_voicemail_userpolicy(
        self,
        *,
        user_id: str,
        body: _schemas.VoicemailUserPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailUserPolicy:
        """Update a user's voicemail policy

        PATCH /api/v2/voicemail/userpolicies/{userId}
        OAuth Scopes: voicemail
        Permissions (ANY): telephony:plugin:all, voicemail:userPolicy:viewOther
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-voicemail-userpolicies--userId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/voicemail/userpolicies/{userId}',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_user_mailbox(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMailboxInfo:
        """Get a user's mailbox information

        GET /api/v2/voicemail/users/{userId}/mailbox
        OAuth Scopes: voicemail, voicemail:readonly
        Permissions (ANY): voicemail:mailbox:viewOther
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-users--userId--mailbox
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/users/{userId}/mailbox',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_voicemail_user_messages(
        self,
        *,
        user_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VoicemailMessageEntityListing:
        """List voicemail messages

        GET /api/v2/voicemail/users/{userId}/messages
        OAuth Scopes: voicemail, voicemail:readonly
        Permissions (ANY): voicemail:voicemail:viewOther
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-voicemail-users--userId--messages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/voicemail/users/{userId}/messages',
            path_params={'userId': user_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['VoicemailApi', 'AsyncVoicemailApi']
