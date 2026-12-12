"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Conversations (conversations) — 309 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class ConversationsApi:
    """Synchronous Conversations API (309 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_analytics_conversations_activity_query(
        self,
        *,
        body: _schemas.ConversationActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationActivityResponse:
        """Query for conversation activity observations

        POST /api/v2/analytics/conversations/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:queueObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-activity-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_conversations_aggregates_jobs(
        self,
        *,
        body: _schemas.ConversationAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for conversation aggregates asynchronously

        POST /api/v2/analytics/conversations/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversations_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for conversation aggregates

        GET /api/v2/analytics/conversations/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_conversations_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for conversation aggregates

        DELETE /api/v2/analytics/conversations/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-conversations-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/conversations/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversations_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/conversations/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_conversations_aggregates_query(
        self,
        *,
        body: _schemas.ConversationAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationAggregateQueryResponse:
        """Query for conversation aggregates

        POST /api/v2/analytics/conversations/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversations_details(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationWithoutAttributesMultiGetResponse:
        """Gets multiple conversations by id

        GET /api/v2/analytics/conversations/details
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_conversations_details_jobs(
        self,
        *,
        body: _schemas.AsyncConversationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for conversation details asynchronously

        POST /api/v2/analytics/conversations/details/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view, externalContacts:conversation:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-details-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/details/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversations_details_jobs_availability(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataAvailabilityResponse:
        """Lookup the datalake availability date and time

        GET /api/v2/analytics/conversations/details/jobs/availability
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs-availability
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details/jobs/availability',
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversations_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for conversation details

        GET /api/v2/analytics/conversations/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_conversations_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async details job

        DELETE /api/v2/analytics/conversations/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-conversations-details-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/conversations/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversations_details_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationAsyncQueryResponse:
        """Fetch a page of results for an async details job

        GET /api/v2/analytics/conversations/details/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Query params: cursor, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_conversations_details_query(
        self,
        *,
        body: _schemas.ConversationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationQueryResponse:
        """Query for conversation details

        POST /api/v2/analytics/conversations/details/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view, externalContacts:conversation:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-details-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/details/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_conversation_details(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationWithoutAttributes:
        """Get a conversation by id

        GET /api/v2/analytics/conversations/{conversationId}/details
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations--conversationId--details
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/{conversationId}/details',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_conversation_details_properties(
        self,
        *,
        conversation_id: str,
        body: _schemas.PropertyIndexRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PropertyIndexRequest:
        """Index conversation properties

        POST /api/v2/analytics/conversations/{conversationId}/details/properties
        OAuth Scopes: analytics
        Permissions (ANY): analytics:conversationProperties:index
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations--conversationId--details-properties
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/{conversationId}/details/properties',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationEntityListing:
        """Get active conversations for the logged in user

        GET /api/v2/conversations
        OAuth Scopes: conversations, conversations:readonly
        Query params: communicationType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_aftercallwork_conversation_id_participant_communication(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.AfterCallWorkUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AfterCallWorkUpdate:
        """Update after-call work for this conversation communication.

        PATCH /api/v2/conversations/aftercallwork/{conversationId}/participants/{participantId}/communications/{communicationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-aftercallwork--conversationId--participants--participantId--communications--communicationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/aftercallwork/{conversationId}/participants/{participantId}/communications/{communicationId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_callbacks(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallbackConversationEntityListing:
        """Get the logged-in user's active conversations and their Callback participants state.

        GET /api/v2/conversations/callbacks
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/callbacks',
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_callbacks(
        self,
        *,
        body: _schemas.CreateCallbackCommand | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateCallbackResponse | None:
        """Create a Callback

        POST /api/v2/conversations/callbacks
        OAuth Scopes: conversations
        Permissions (ALL): conversation:callback:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/callbacks',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_callbacks(
        self,
        *,
        body: _schemas.PatchCallbackRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PatchCallbackResponse:
        """Update a scheduled callback

        PATCH /api/v2/conversations/callbacks
        OAuth Scopes: conversations
        Permissions (ANY): conversation:callback:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/callbacks',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_callbacks_bulk_disconnect(
        self,
        *,
        body: _schemas.BulkCallbackDisconnectRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Disconnect multiple scheduled callbacks

        POST /api/v2/conversations/callbacks/bulk/disconnect
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks-bulk-disconnect
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/callbacks/bulk/disconnect',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_callbacks_bulk_update(
        self,
        *,
        body: _schemas.BulkCallbackPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkCallbackPatchResponse:
        """Update multiple scheduled callbacks

        POST /api/v2/conversations/callbacks/bulk/update
        OAuth Scopes: conversations
        Permissions (ANY): conversation:callback:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks-bulk-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/callbacks/bulk/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_callback(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallbackConversation:
        """Get callback conversation

        GET /api/v2/conversations/callbacks/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks--conversationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/callbacks/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_callback(
        self,
        *,
        conversation_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Update a conversation by disconnecting all of the participants

        PATCH /api/v2/conversations/callbacks/{conversationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks--conversationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/callbacks/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_callback_participant(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation participant

        PATCH /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks--conversationId--participants--participantId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_callback_participant_attributes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParticipantAttributes | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ParticipantAttributes:
        """Update the attributes on a conversation participant.

        PATCH /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/attributes
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks--conversationId--participants--participantId--attributes
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/attributes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_callback_participant_communication(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Update conversation participant's communication by disconnecting it.

        PATCH /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks--conversationId--participants--participantId--communications--communicationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_callback_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_callback_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_callback_participant_replace(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified user and/or address

        POST /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/replace
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks--conversationId--participants--participantId--replace
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/replace',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_callback_participant_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation participant.

        GET /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks--conversationId--participants--participantId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_callback_participant_wrapupcodes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Get list of wrapup codes for this conversation participant

        GET /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/wrapupcodes
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks--conversationId--participants--participantId--wrapupcodes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/wrapupcodes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_callback_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/callbacks/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-callbacks--conversationId--recordingstate
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/callbacks/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_calls(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallConversationEntityListing:
        """Get the logged-in user's active conversations and their Call participants state.

        GET /api/v2/conversations/calls
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/calls',
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_calls(
        self,
        *,
        body: _schemas.CreateCallRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateCallResponse:
        """Create a call conversation

        POST /api/v2/conversations/calls
        OAuth Scopes: conversations
        Permissions (ANY): conversation:conference:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_calls_history(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallHistoryConversationEntityListing:
        """Get call history

        GET /api/v2/conversations/calls/history
        OAuth Scopes: conversations, conversations:readonly
        Query params: pageSize, pageNumber, interval, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls-history
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/calls/history',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_calls_maximumconferenceparties(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MaxParticipants:
        """Get the maximum number of participants that this user can have on a conference

        GET /api/v2/conversations/calls/maximumconferenceparties
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls-maximumconferenceparties
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/calls/maximumconferenceparties',
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_calls_user_user_id(
        self,
        *,
        user_id: str,
        body: _schemas.CreateCallRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateCallResponse:
        """Create a call conversation on behalf of a user

        POST /api/v2/conversations/calls/user/{userId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:agentlessCall:add, conversation:call:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls-user--userId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/user/{userId}',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_call(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallConversation:
        """Get call conversation

        GET /api/v2/conversations/calls/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls--conversationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/calls/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call(
        self,
        *,
        conversation_id: str,
        body: _schemas.CallCommand | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Place a new call as part of a callback conversation.

        POST /api/v2/conversations/calls/{conversationId}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_call(
        self,
        *,
        conversation_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Update a conversation by setting its recording state, merging in other conversations to create a conference, or disconnecting all of the participants

        PATCH /api/v2/conversations/calls/{conversationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_call_conference(
        self,
        *,
        conversation_id: str,
        body: _schemas.UpdateConferenceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update a conversation by merging in other conversations to create a conference

        PATCH /api/v2/conversations/calls/{conversationId}/conference
        OAuth Scopes: conversations
        Permissions (ANY): conversation:conference:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--conference
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/conference',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participants(
        self,
        *,
        conversation_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Add participants to a conversation

        POST /api/v2/conversations/calls/{conversationId}/participants
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participants_user_user_id(
        self,
        *,
        conversation_id: str,
        user_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Add participants to a conversation on behalf of a user

        POST /api/v2/conversations/calls/{conversationId}/participants/user/{userId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:agentlessCall:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants-user--userId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/user/{userId}',
            path_params={'conversationId': conversation_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_call_participant(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation participant

        PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_call_participant_attributes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParticipantAttributes | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ParticipantAttributes:
        """Update the attributes on a conversation participant.

        PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/attributes
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--attributes
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/attributes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_barge(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Barge a given participant's call creating a barged in conference of connected participants.

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/barge
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:call:barge
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--barge
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/barge',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_coach(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Listen in on the conversation from the point of view of a given participant while speaking to just the given participant.

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/coach
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:call:coach
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--coach
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/coach',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_call_participant_communication(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Update conversation participant's communication by disconnecting it. This endpoint does not update wrapup.

        PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_call_participant_communication_postflowaction(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.MandatoryPostCallActionInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set mandatory post call actions.  If both values are null or blank error will occur.

        PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/postflowaction
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:setMandatoryPostFlowAction
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--postflowaction
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/postflowaction',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_call_participant_communication_postflowaction(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove mandatory post call actions.

        DELETE /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/postflowaction
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:deleteMandatoryPostFlowAction
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--postflowaction
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/postflowaction',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_communication_summaries(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.OnDemandConversationSummaryRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OnDemandSummaryAcceptedResponse:
        """Request an on-demand summary for a call communication.

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/summaries
        OAuth Scopes: conversations
        Permissions (ALL): conversation:summary:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--summaries
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/summaries',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_call_participant_communication_uuidata(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.SetUuiDataRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Set uuiData to be sent on future commands.

        PUT /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/uuidata
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--uuidata
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/uuidata',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_call_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_consult(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransfer | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Initiate and update consult transfer (Deprecated)

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:consultTransfer
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_call_participant_consult(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransferUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Change who can speak

        PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--consult
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_call_participant_consult(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Cancel the transfer

        DELETE /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-calls--conversationId--participants--participantId--consult
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_consult_agent(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransferToAgent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Initiate a consult transfer to an agent

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/agent
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:consultTransfer, conversation:communication:consultTransferAgent
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult-agent
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/agent',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_consult_contact_external(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransferToExternalContact | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Initiate a consult transfer to an external contact

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/contact/external
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:consultTransfer, conversation:communication:consultTransferExternalContact
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult-contact-external
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/contact/external',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_consult_external(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransferToExternal | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Initiate a consult transfer to an external contact (Deprecated)

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/external
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:consultTransfer, conversation:communication:consultTransferExternal
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult-external
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/external',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_consult_queue(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransferToQueue | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Initiate a consult transfer to a queue

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/queue
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:consultTransfer, conversation:communication:consultTransferQueue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult-queue
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/queue',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_monitor(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Listen in on the conversation from the point of view of a given participant.

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/monitor
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:call:monitor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--monitor
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/monitor',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_replace(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified user and/or address

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/replace
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--replace
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/replace',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_snippet_record(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.SnippetRecordingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Start/stop the snippet recording for a participant

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/snippet/record
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:snippetRecord
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--snippet-record
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/snippet/record',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_call_participant_user_user_id(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        user_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation participant on behalf of a user

        PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/user/{userId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:agentlessCall:add, conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--user--userId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/user/{userId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_call_participant_voice_consult(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransferToAddress | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Initiate voice consult transfer

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/voice/consult
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:consultTransfer
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--voice-consult
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/voice/consult',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_call_participant_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation participant.

        GET /api/v2/conversations/calls/{conversationId}/participants/{participantId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls--conversationId--participants--participantId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_call_participant_wrapupcodes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Get list of wrapup codes for this conversation participant

        GET /api/v2/conversations/calls/{conversationId}/participants/{participantId}/wrapupcodes
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls--conversationId--participants--participantId--wrapupcodes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/wrapupcodes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_call_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/calls/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-calls--conversationId--recordingstate
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/calls/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_cobrowsesessions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CobrowseConversationEntityListing:
        """Get active cobrowse conversations for the logged in user

        GET /api/v2/conversations/cobrowsesessions
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/cobrowsesessions',
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_cobrowsesession(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CobrowseConversation:
        """Get cobrowse conversation

        GET /api/v2/conversations/cobrowsesessions/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions--conversationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_cobrowsesession(
        self,
        *,
        conversation_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Update a conversation by disconnecting all of the participants

        PATCH /api/v2/conversations/cobrowsesessions/{conversationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-cobrowsesessions--conversationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_cobrowsesession_participant(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation participant

        PATCH /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_cobrowsesession_participant_attributes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParticipantAttributes | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ParticipantAttributes:
        """Update the attributes on a conversation participant.

        PATCH /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/attributes
        OAuth Scopes: conversations
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--attributes
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/attributes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_cobrowsesession_participant_communication(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Update conversation participant's communication by disconnecting it.

        PATCH /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}
        OAuth Scopes: conversations
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--communications--communicationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_cobrowsesession_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_cobrowsesession_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_cobrowsesession_participant_replace(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified user and/or address

        POST /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/replace
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--replace
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/replace',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_cobrowsesession_participant_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation participant.

        GET /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_cobrowsesession_participant_wrapupcodes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Get list of wrapup codes for this conversation participant

        GET /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/wrapupcodes
        OAuth Scopes: conversations, conversations:readonly
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--wrapupcodes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/wrapupcodes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_cobrowsesession_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/cobrowsesessions/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-cobrowsesessions--conversationId--recordingstate
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_customattributes_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationDataSchemaListing:
        """Get a list of schemas.

        GET /api/v2/conversations/customattributes/schemas
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas',
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_customattributes_schemas(
        self,
        *,
        body: _schemas.ConversationJsonSchemaRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationDataSchema:
        """Create a schema

        POST /api/v2/conversations/customattributes/schemas
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:schemaAdd
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-customattributes-schemas
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/customattributes/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_customattributes_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the list of core types enabled for a specific namespace.

        GET /api/v2/conversations/customattributes/schemas/coretypes
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas-coretypes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_customattributes_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get the core types from which all schemas are built.

        GET /api/v2/conversations/customattributes/schemas/coretypes/{coreTypeName}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas-coretypes--coreTypeName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_customattributes_schemas_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/conversations/customattributes/schemas/limits
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas-limits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas/limits',
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_customattributes_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationDataSchema:
        """Get a schema

        GET /api/v2/conversations/customattributes/schemas/{schemaId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas--schemaId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_customattributes_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.ConversationSchemaUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationDataSchema:
        """Update a schema

        PUT /api/v2/conversations/customattributes/schemas/{schemaId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:schemaEdit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-customattributes-schemas--schemaId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/customattributes/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_customattributes_schema_versions(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationDataSchemaListing:
        """Get all versions of a CCA schema

        GET /api/v2/conversations/customattributes/schemas/{schemaId}/versions
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas--schemaId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_customattributes_schema_version(
        self,
        *,
        schema_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationDataSchema:
        """Get a specific version of a schema

        GET /api/v2/conversations/customattributes/schemas/{schemaId}/versions/{versionId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas--schemaId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas/{schemaId}/versions/{versionId}',
            path_params={'schemaId': schema_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_customattributes_search(
        self,
        *,
        body: _schemas.ConversationCustomAttributesSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSearchResponse:
        """Search resources.

        POST /api/v2/conversations/customattributes/search
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-customattributes-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/customattributes/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_emails(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailConversationEntityListing:
        """Get the logged-in user's active conversations and their Email participants state.

        GET /api/v2/conversations/emails
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/emails',
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_emails(
        self,
        *,
        body: _schemas.CreateEmailRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailConversation:
        """Create an email conversation

        POST /api/v2/conversations/emails
        OAuth Scopes: conversations
        Permissions (ANY): conversation:email:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_emails_agentless(
        self,
        *,
        body: _schemas.AgentlessEmailSendRequestDto | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentlessEmailSendResponseDto:
        """Create an email conversation, per API

        POST /api/v2/conversations/emails/agentless
        OAuth Scopes: conversations
        Permissions (ANY): conversation:agentlessEmail:send, conversation:email:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails-agentless
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/agentless',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_email(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailConversation:
        """Get email conversation

        GET /api/v2/conversations/emails/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_email(
        self,
        *,
        conversation_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Update a conversation by disconnecting all of the participants

        PATCH /api/v2/conversations/emails/{conversationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_email_draft(
        self,
        *,
        conversation_id: str,
        body: _schemas.CreateDraftRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Create and initialize an email draft

        POST /api/v2/conversations/emails/{conversationId}/draft
        OAuth Scopes: conversations
        Permissions (ANY): conversation:emailDraft:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--draft
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/draft',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_email_draft(
        self,
        *,
        conversation_id: str,
        body: _schemas.PatchDraftRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Update email draft headers or include message history

        PATCH /api/v2/conversations/emails/{conversationId}/draft
        OAuth Scopes: conversations
        Permissions (ANY): conversation:emailDraft:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--draft
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}/draft',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_email_draft(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Discard an email draft and reset to initial state

        DELETE /api/v2/conversations/emails/{conversationId}/draft
        OAuth Scopes: conversations
        Permissions (ANY): conversation:emailDraft:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-emails--conversationId--draft
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/emails/{conversationId}/draft',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_email_inboundmessages(
        self,
        *,
        conversation_id: str,
        body: _schemas.InboundMessageRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailConversation:
        """Send an email to an external conversation. An external conversation is one where the provider is not PureCloud based. This endpoint allows the sender of the external email to reply or send a new message to the existing conversation. The new message will be treated as part of the existing conversation and chained to it.

        POST /api/v2/conversations/emails/{conversationId}/inboundmessages
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--inboundmessages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/inboundmessages',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_email_messages(
        self,
        *,
        conversation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessagePreviewListing:
        """Get conversation messages

        GET /api/v2/conversations/emails/{conversationId}/messages
        OAuth Scopes: conversations, conversations:readonly
        Query params: includeAgentlessStitchedMessages
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--messages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/messages',
            path_params={'conversationId': conversation_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_email_messages(
        self,
        *,
        conversation_id: str,
        body: _schemas.EmailMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessageReply:
        """Send an email reply

        POST /api/v2/conversations/emails/{conversationId}/messages
        OAuth Scopes: conversations
        Permissions (ANY): conversation:email:send
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--messages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/messages',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_email_messages_draft(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Get conversation draft reply

        GET /api/v2/conversations/emails/{conversationId}/messages/draft
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--messages-draft
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/messages/draft',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_email_messages_draft(
        self,
        *,
        conversation_id: str,
        body: _schemas.EmailMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Update conversation draft reply

        PUT /api/v2/conversations/emails/{conversationId}/messages/draft
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-emails--conversationId--messages-draft
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/emails/{conversationId}/messages/draft',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_email_messages_draft(
        self,
        *,
        conversation_id: str,
        body: _schemas.DraftManipulationRequest | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Reset conversation draft to its initial state and/or auto-fill draft content

        PATCH /api/v2/conversations/emails/{conversationId}/messages/draft
        OAuth Scopes: conversations
        Query params: autoFill, discard
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--messages-draft
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}/messages/draft',
            path_params={'conversationId': conversation_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_email_messages_draft_attachments_copy(
        self,
        *,
        conversation_id: str,
        body: _schemas.CopyAttachmentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Copy attachments from an email message to the current draft.

        POST /api/v2/conversations/emails/{conversationId}/messages/draft/attachments/copy
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--messages-draft-attachments-copy
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/messages/draft/attachments/copy',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_email_messages_draft_attachments_uploads(
        self,
        *,
        conversation_id: str,
        body: _schemas.UploadAttachmentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadAttachmentResponse:
        """Create a URL to upload a message attachment file

        POST /api/v2/conversations/emails/{conversationId}/messages/draft/attachments/uploads
        OAuth Scopes: conversations
        Permissions (ANY): conversation:emailAttachment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--messages-draft-attachments-uploads
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/messages/draft/attachments/uploads',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_email_messages_draft_attachment(
        self,
        *,
        conversation_id: str,
        attachment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete attachment from draft

        DELETE /api/v2/conversations/emails/{conversationId}/messages/draft/attachments/{attachmentId}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-emails--conversationId--messages-draft-attachments--attachmentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/emails/{conversationId}/messages/draft/attachments/{attachmentId}',
            path_params={'conversationId': conversation_id, 'attachmentId': attachment_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_email_message(
        self,
        *,
        conversation_id: str,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Get conversation message

        GET /api/v2/conversations/emails/{conversationId}/messages/{messageId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--messages--messageId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/messages/{messageId}',
            path_params={'conversationId': conversation_id, 'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_email_participant(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation participant

        PATCH /api/v2/conversations/emails/{conversationId}/participants/{participantId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:email:park, conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--participants--participantId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_email_participant_attributes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParticipantAttributes | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ParticipantAttributes:
        """Update the attributes on a conversation participant.

        PATCH /api/v2/conversations/emails/{conversationId}/participants/{participantId}/attributes
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--participants--participantId--attributes
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/attributes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_email_participant_communication(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Update conversation participant's communication by disconnecting it. This endpoint does not update wrapup.

        PATCH /api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--participants--participantId--communications--communicationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_email_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_email_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_email_participant_parkingstate(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParkingStateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation by setting its parking state

        PATCH /api/v2/conversations/emails/{conversationId}/participants/{participantId}/parkingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:email:park
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--participants--participantId--parkingstate
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/parkingstate',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_email_participant_replace(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified user and/or address

        POST /api/v2/conversations/emails/{conversationId}/participants/{participantId}/replace
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--participants--participantId--replace
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/replace',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_email_participant_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation participant.

        GET /api/v2/conversations/emails/{conversationId}/participants/{participantId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--participants--participantId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_email_participant_wrapupcodes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Get list of wrapup codes for this conversation participant

        GET /api/v2/conversations/emails/{conversationId}/participants/{participantId}/wrapupcodes
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--participants--participantId--wrapupcodes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/wrapupcodes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_email_reconnect(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Reconnect the user to the most recently disconnected customer on a fully disconnected email conversation

        POST /api/v2/conversations/emails/{conversationId}/reconnect
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:reconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--reconnect
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/reconnect',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_email_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/emails/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-emails--conversationId--recordingstate
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/emails/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_email_settings(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailsSettings:
        """Get emails settings for a given conversation

        GET /api/v2/conversations/emails/{conversationId}/settings
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/settings',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_email_summaries(
        self,
        *,
        conversation_id: str,
        body: _schemas.OnDemandConversationSummaryRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OnDemandEmailSummaryAcceptedResponse:
        """Request an on-demand summary for an email conversation.

        POST /api/v2/conversations/emails/{conversationId}/summaries
        OAuth Scopes: conversations
        Permissions (ALL): conversation:emailSummary:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--summaries
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/summaries',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_faxes(
        self,
        *,
        body: _schemas.FaxSendRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxSendResponse:
        """Create Fax Conversation

        POST /api/v2/conversations/faxes
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-faxes
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/faxes',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_internalmessages(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InternalMessageConversationEntityListing:
        """Get the logged-in user's active conversations and their InternalMessage participants state.

        GET /api/v2/conversations/internalmessages
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:internalMessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-internalmessages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/internalmessages',
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_internalmessage(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InternalMessageConversation:
        """Get internal message conversation

        GET /api/v2/conversations/internalmessages/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:internalMessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-internalmessages--conversationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/internalmessages/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_keyconfigurations(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationEncryptionConfigurationListing:
        """Get a list of key configurations data

        GET /api/v2/conversations/keyconfigurations
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:encryptionKey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-keyconfigurations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/keyconfigurations',
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_keyconfigurations(
        self,
        *,
        body: _schemas.ConversationEncryptionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationEncryptionConfiguration:
        """Setup configurations for encryption key creation

        POST /api/v2/conversations/keyconfigurations
        OAuth Scopes: conversations
        Permissions (ANY): conversation:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-keyconfigurations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/keyconfigurations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_keyconfigurations_validate(
        self,
        *,
        body: _schemas.ConversationEncryptionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationEncryptionConfiguration:
        """Validate encryption key configurations without saving it

        POST /api/v2/conversations/keyconfigurations/validate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-keyconfigurations-validate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/keyconfigurations/validate',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_keyconfiguration(
        self,
        *,
        keyconfigurations_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationEncryptionConfiguration:
        """Get the encryption key configurations

        GET /api/v2/conversations/keyconfigurations/{keyconfigurationsId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:encryptionKey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-keyconfigurations--keyconfigurationsId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/keyconfigurations/{keyconfigurationsId}',
            path_params={'keyconfigurationsId': keyconfigurations_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_keyconfiguration(
        self,
        *,
        keyconfigurations_id: str,
        body: _schemas.ConversationEncryptionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationEncryptionConfiguration:
        """Update the encryption key configurations

        PUT /api/v2/conversations/keyconfigurations/{keyconfigurationsId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-keyconfigurations--keyconfigurationsId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/keyconfigurations/{keyconfigurationsId}',
            path_params={'keyconfigurationsId': keyconfigurations_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messages(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageConversationEntityListing:
        """Get the logged-in user's active conversations and their Message participants state.

        GET /api/v2/conversations/messages
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messages',
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_messages(
        self,
        *,
        body: _schemas.CreateOutboundMessagingConversationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateOutboundMessagingConversationResponse:
        """Create an outbound messaging conversation.

        POST /api/v2/conversations/messages
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_messages_agentless(
        self,
        *,
        body: _schemas.SendAgentlessOutboundMessageRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SendAgentlessOutboundMessageResponse | None:
        """Send an agentless outbound message

        POST /api/v2/conversations/messages/agentless
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages-agentless
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/agentless',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messages_cachedmedia(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CachedMediaItemEntityListing:
        """Get a list of cached media items

        GET /api/v2/conversations/messages/cachedmedia
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:cachedMedia:view
        Query params: pageSize, pageNumber, url
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages-cachedmedia
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/cachedmedia',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messages_cachedmedia_cached_media_item_id(
        self,
        *,
        cached_media_item_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CachedMediaItem:
        """Get a cached media item

        GET /api/v2/conversations/messages/cachedmedia/{cachedMediaItemId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:cachedMedia:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages-cachedmedia--cachedMediaItemId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/cachedmedia/{cachedMediaItemId}',
            path_params={'cachedMediaItemId': cached_media_item_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_messages_cachedmedia_cached_media_item_id(
        self,
        *,
        cached_media_item_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a cached media item asychronously

        DELETE /api/v2/conversations/messages/cachedmedia/{cachedMediaItemId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:cachedMedia:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messages-cachedmedia--cachedMediaItemId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messages/cachedmedia/{cachedMediaItemId}',
            path_params={'cachedMediaItemId': cached_media_item_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_messages_inbound_open(
        self,
        *,
        body: _schemas.OpenNormalizedMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenNormalizedMessage:
        """Send an inbound Open Message

        POST /api/v2/conversations/messages/inbound/open
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:receive
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages-inbound-open
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/inbound/open',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_message(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageConversation:
        """Get message conversation

        GET /api/v2/conversations/messages/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_message(
        self,
        *,
        conversation_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Update a conversation by disconnecting all of the participants

        PATCH /api/v2/conversations/messages/{conversationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect, conversation:message:park
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messages/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_communication_messages(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        body: _schemas.AdditionalMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageData | None:
        """Send message

        POST /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages
        OAuth Scopes: conversations
        Permissions (ANY): conversation:message:create, conversation:webmessaging:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--communications--communicationId--messages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_message_communication_messages_media(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageMediaListing:
        """Get message media list by status

        GET /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:messageMedia:view
        Query params: status, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--communications--communicationId--messages-media
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_communication_messages_media_uploads(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        body: _schemas.UploadMediaRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageMediaUploadData:
        """Create a URL to upload a message media file

        POST /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media/uploads
        OAuth Scopes: conversations
        Permissions (ANY): conversation:message:create, conversation:socialmedia:create, conversation:webmessaging:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--communications--communicationId--messages-media-uploads
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media/uploads',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_message_communication_messages_media_media_id(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        media_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageMediaData:
        """Get media

        GET /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media/{mediaId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:message:view, conversation:webmessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--communications--communicationId--messages-media--mediaId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media/{mediaId}',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'mediaId': media_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_communication_socialmedia_messages(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        body: _schemas.AdditionalSocialMediaMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialMediaMessageData:
        """Send a social media message

        POST /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/socialmedia/messages
        OAuth Scopes: conversations
        Permissions (ANY): conversation:socialmedia:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--communications--communicationId--socialmedia-messages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/socialmedia/messages',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_communication_typing(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        body: _schemas.MessageTypingEventRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Send message typing event

        POST /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/typing
        OAuth Scopes: conversations
        Permissions (ANY): conversation:message:create, conversation:webmessaging:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--communications--communicationId--typing
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/typing',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_messages_bulk(
        self,
        *,
        conversation_id: str,
        body: list[str] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TextMessageListing:
        """Get messages in batch

        POST /api/v2/conversations/messages/{conversationId}/messages/bulk
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:message:view, conversation:webmessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--messages-bulk
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/messages/bulk',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_message_message(
        self,
        *,
        conversation_id: str,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageData:
        """Get conversation message

        GET /api/v2/conversations/messages/{conversationId}/messages/{messageId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:message:view, conversation:webmessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--messages--messageId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}/messages/{messageId}',
            path_params={'conversationId': conversation_id, 'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_message_participant(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation participant

        PATCH /api/v2/conversations/messages/{conversationId}/participants/{participantId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId--participants--participantId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_message_participant_attributes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParticipantAttributes | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ParticipantAttributes:
        """Update the attributes on a conversation participant.

        PATCH /api/v2/conversations/messages/{conversationId}/participants/{participantId}/attributes
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId--participants--participantId--attributes
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/attributes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_message_participant_communication(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Update conversation participant's communication by disconnecting it. This endpoint does not update wrapup.

        PATCH /api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId--participants--participantId--communications--communicationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_participant_communication_summaries(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.OnDemandConversationSummaryRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OnDemandSummaryAcceptedResponse:
        """Request an on-demand summary for a message communication.

        POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/summaries
        OAuth Scopes: conversations
        Permissions (ALL): conversation:summary:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--communications--communicationId--summaries
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/summaries',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_message_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_participant_monitor(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Listen in on the conversation from the point of view of a given participant.

        POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/monitor
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:message:monitor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--monitor
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/monitor',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_message_participant_parkingstate(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParkingStateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation by setting its parking state

        PATCH /api/v2/conversations/messages/{conversationId}/participants/{participantId}/parkingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:message:park
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId--participants--participantId--parkingstate
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/parkingstate',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_participant_replace(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified user and/or address

        POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/replace
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--replace
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/replace',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_participant_takeover(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """The User performing this action will takeover the conversation from the participant specified.

        POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/takeover
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:message:takeover
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--takeover
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/takeover',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_message_participant_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation participant.

        GET /api/v2/conversations/messages/{conversationId}/participants/{participantId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--participants--participantId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_message_participant_wrapupcodes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Get list of wrapup codes for this conversation participant

        GET /api/v2/conversations/messages/{conversationId}/participants/{participantId}/wrapupcodes
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--participants--participantId--wrapupcodes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/wrapupcodes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_message_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/messages/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messages--conversationId--recordingstate
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/messages/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_inbound_open_event(
        self,
        *,
        integration_id: str,
        body: _schemas.OpenInboundNormalizedEvent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenEventNormalizedMessage:
        """Send an inbound Open Event Message

        POST /api/v2/conversations/messages/{integrationId}/inbound/open/event
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:receive
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--integrationId--inbound-open-event
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{integrationId}/inbound/open/event',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_inbound_open_message(
        self,
        *,
        integration_id: str,
        body: _schemas.OpenInboundNormalizedMessage | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenMessageNormalizedMessage:
        """Send inbound Open Message

        POST /api/v2/conversations/messages/{integrationId}/inbound/open/message
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:receive
        Query params: prefetchConversationId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--integrationId--inbound-open-message
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{integrationId}/inbound/open/message',
            path_params={'integrationId': integration_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_inbound_open_receipt(
        self,
        *,
        integration_id: str,
        body: _schemas.OpenInboundNormalizedReceipt | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenReceiptNormalizedMessage:
        """Send an inbound Open Receipt Message

        POST /api/v2/conversations/messages/{integrationId}/inbound/open/receipt
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:receive
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--integrationId--inbound-open-receipt
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{integrationId}/inbound/open/receipt',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_message_inbound_open_structured_response(
        self,
        *,
        integration_id: str,
        body: _schemas.OpenInboundStructuredResponseMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenStructuredResponseNormalizedMessage:
        """Send inbound Open Response

        POST /api/v2/conversations/messages/{integrationId}/inbound/open/structured/response
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:receive
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--integrationId--inbound-open-structured-response
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{integrationId}/inbound/open/structured/response',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_message_details(
        self,
        *,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageData:
        """Get message

        GET /api/v2/conversations/messages/{messageId}/details
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:message:view, conversation:webmessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--messageId--details
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{messageId}/details',
            path_params={'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_facebook_app(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookAppCredentials:
        """Get Genesys Facebook App Id

        GET /api/v2/conversations/messaging/facebook/app
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-facebook-app
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/facebook/app',
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_facebook_permissions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookPermissionEntityListing:
        """Get a list of Facebook Permissions

        GET /api/v2/conversations/messaging/facebook/permissions
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ANY): messaging:conversationInstagramIntegration:add, messaging:integration:add, messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-facebook-permissions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/facebook/permissions',
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_identityresolution_integrations_apple_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppleIdentityResolutionConfig:
        """Get Apple messaging integration identity resolution settings

        GET /api/v2/conversations/messaging/identityresolution/integrations/apple/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:identityResolutionApple:view, messaging:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-apple--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/identityresolution/integrations/apple/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_messaging_identityresolution_integrations_apple_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.AppleIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppleIdentityResolutionConfig:
        """Create an identity resolution settings for a Apple messaging integration

        PUT /api/v2/conversations/messaging/identityresolution/integrations/apple/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:identityResolutionApple:edit, messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-apple--integrationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/identityresolution/integrations/apple/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_identityresolution_integrations_facebook_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookIdentityResolutionConfig:
        """Get Facebook messaging integration identity resolution settings

        GET /api/v2/conversations/messaging/identityresolution/integrations/facebook/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:identityResolutionFacebook:view, messaging:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-facebook--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/identityresolution/integrations/facebook/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_messaging_identityresolution_integrations_facebook_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.FacebookIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookIdentityResolutionConfig:
        """Create an identity resolution settings for a Facebook messaging integration

        PUT /api/v2/conversations/messaging/identityresolution/integrations/facebook/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:identityResolutionFacebook:edit, messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-facebook--integrationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/identityresolution/integrations/facebook/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_identityresolution_integrations_instagram_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramIdentityResolutionConfig:
        """Get an Instagram integration identity resolution settings

        GET /api/v2/conversations/messaging/identityresolution/integrations/instagram/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:identityResolutionInstagram:view, messaging:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-instagram--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/identityresolution/integrations/instagram/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_messaging_identityresolution_integrations_instagram_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.InstagramIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramIdentityResolutionConfig:
        """Create identity resolution settings for an Instagram messaging integration

        PUT /api/v2/conversations/messaging/identityresolution/integrations/instagram/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:identityResolutionInstagram:edit, messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-instagram--integrationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/identityresolution/integrations/instagram/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_identityresolution_integrations_open_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenMessagingIdentityResolutionConfig:
        """Get an open messaging integration Identity Resolution settings

        GET /api/v2/conversations/messaging/identityresolution/integrations/open/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:identityResolutionOpen:view, messaging:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-open--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/identityresolution/integrations/open/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_messaging_identityresolution_integrations_open_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.OpenMessagingIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenMessagingIdentityResolutionConfig:
        """Update an open messaging integration Identity Resolution settings

        PUT /api/v2/conversations/messaging/identityresolution/integrations/open/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:identityResolutionOpen:edit, messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-open--integrationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/identityresolution/integrations/open/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_identityresolution_integrations_twitter_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterIdentityResolutionConfig:
        """Get X (Formally Twitter) messaging integration identity resolution settings

        GET /api/v2/conversations/messaging/identityresolution/integrations/twitter/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:identityResolutionX:view, messaging:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-twitter--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/identityresolution/integrations/twitter/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_messaging_identityresolution_integrations_twitter_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.TwitterIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterIdentityResolutionConfig:
        """Create an identity resolution settings for an X (Formally Twitter) messaging integration

        PUT /api/v2/conversations/messaging/identityresolution/integrations/twitter/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:XIntegration:edit, messaging:identityResolutionX:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-twitter--integrationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/identityresolution/integrations/twitter/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_identityresolution_integrations_whatsapp_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIdentityResolutionConfig:
        """Get a whatsApp integration Identity Resolution settings

        GET /api/v2/conversations/messaging/identityresolution/integrations/whatsapp/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:identityResolutionWhatsApp:view, messaging:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-whatsapp--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/identityresolution/integrations/whatsapp/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_messaging_identityresolution_integrations_whatsapp_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.WhatsAppIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIdentityResolutionConfig:
        """Update a whatsApp integration Identity Resolution settings

        PUT /api/v2/conversations/messaging/identityresolution/integrations/whatsapp/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:identityResolutionWhatsApp:edit, messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-whatsapp--integrationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/identityresolution/integrations/whatsapp/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingIntegrationEntityListing:
        """Get a list of Integrations

        GET /api/v2/conversations/messaging/integrations
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_apple(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppleIntegrationEntityListing:
        """Get a list of Apple Integrations

        GET /api/v2/conversations/messaging/integrations/apple
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-apple
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/apple',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_messaging_integrations_apple(
        self,
        *,
        body: _schemas.AppleIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppleIntegration:
        """Create Apple Integration

        POST /api/v2/conversations/messaging/integrations/apple
        OAuth Scopes: messaging
        Permissions (ALL): messaging:appleIntegration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-apple
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/apple',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_apple_integration_id(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppleIntegration:
        """Get an Apple messaging integration

        GET /api/v2/conversations/messaging/integrations/apple/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-apple--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/apple/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_messaging_integrations_apple_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.AppleIntegrationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppleIntegration:
        """Update an Apple messaging integration

        PATCH /api/v2/conversations/messaging/integrations/apple/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:appleIntegration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-apple--integrationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/apple/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_messaging_integrations_apple_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an Apple messaging integration

        DELETE /api/v2/conversations/messaging/integrations/apple/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-apple--integrationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/integrations/apple/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_facebook(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookIntegrationEntityListing:
        """Get a list of Facebook Integrations

        GET /api/v2/conversations/messaging/integrations/facebook
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-facebook
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/facebook',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_messaging_integrations_facebook(
        self,
        *,
        body: _schemas.FacebookIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookIntegration:
        """Create a Facebook Integration

        POST /api/v2/conversations/messaging/integrations/facebook
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-facebook
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/facebook',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_facebook_integration_id(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookIntegration:
        """Get a Facebook messaging integration

        GET /api/v2/conversations/messaging/integrations/facebook/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-facebook--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/facebook/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_messaging_integrations_facebook_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.FacebookIntegrationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookIntegration:
        """Update Facebook messaging integration

        PATCH /api/v2/conversations/messaging/integrations/facebook/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-facebook--integrationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/facebook/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_messaging_integrations_facebook_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Facebook messaging integration

        DELETE /api/v2/conversations/messaging/integrations/facebook/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-facebook--integrationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/integrations/facebook/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_instagram(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramIntegrationEntityListing:
        """Get a list of Instagram Integrations

        GET /api/v2/conversations/messaging/integrations/instagram
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-instagram
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/instagram',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_messaging_integrations_instagram(
        self,
        *,
        body: _schemas.InstagramIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramIntegration:
        """Create Instagram Integration

        POST /api/v2/conversations/messaging/integrations/instagram
        OAuth Scopes: messaging
        Permissions (ALL): messaging:conversationInstagramIntegration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-instagram
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/instagram',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_instagram_integration_id(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramIntegration:
        """Get Instagram messaging integration

        GET /api/v2/conversations/messaging/integrations/instagram/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-instagram--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/instagram/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_messaging_integrations_instagram_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.InstagramIntegrationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramIntegration:
        """Update Instagram messaging integration

        PATCH /api/v2/conversations/messaging/integrations/instagram/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-instagram--integrationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/instagram/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_messaging_integrations_instagram_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Instagram messaging integration

        DELETE /api/v2/conversations/messaging/integrations/instagram/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-instagram--integrationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/integrations/instagram/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_open(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenIntegrationEntityListing:
        """Get a list of Open messaging integrations

        GET /api/v2/conversations/messaging/integrations/open
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-open
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/open',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_messaging_integrations_open(
        self,
        *,
        body: _schemas.OpenIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenIntegration:
        """Create an Open messaging integration

        POST /api/v2/conversations/messaging/integrations/open
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-open
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/open',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_open_integration_id(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenIntegration:
        """Get an Open messaging integration

        GET /api/v2/conversations/messaging/integrations/open/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-open--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/open/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_messaging_integrations_open_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.OpenIntegrationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenIntegration:
        """Update an Open messaging integration

        PATCH /api/v2/conversations/messaging/integrations/open/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-open--integrationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/open/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_messaging_integrations_open_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an Open messaging integration

        DELETE /api/v2/conversations/messaging/integrations/open/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-open--integrationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/integrations/open/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_twitter(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterIntegrationEntityListing:
        """Get a list of Twitter Integrations

        GET /api/v2/conversations/messaging/integrations/twitter
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-twitter
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/twitter',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_messaging_integrations_twitter(
        self,
        *,
        body: _schemas.TwitterIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterIntegration:
        """Create Twitter Integration

        POST /api/v2/conversations/messaging/integrations/twitter
        OAuth Scopes: messaging
        Permissions (ALL): messaging:XIntegration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-twitter
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/twitter',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_twitter_oauth_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterSignupOAuthSettings:
        """Get twitter oauth settings

        GET /api/v2/conversations/messaging/integrations/twitter/oauth/settings
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:XIntegration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-twitter-oauth-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/twitter/oauth/settings',
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_twitter_integration_id(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterIntegration:
        """Get Twitter messaging integration

        GET /api/v2/conversations/messaging/integrations/twitter/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-twitter--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/twitter/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_messaging_integrations_twitter_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.TwitterIntegrationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterIntegration:
        """Update a Twitter messaging integration

        PATCH /api/v2/conversations/messaging/integrations/twitter/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:XIntegration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-twitter--integrationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/twitter/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_messaging_integrations_twitter_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Twitter messaging integration

        DELETE /api/v2/conversations/messaging/integrations/twitter/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-twitter--integrationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/integrations/twitter/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_whatsapp(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegrationEntityListing:
        """Get a list of WhatsApp Integrations

        GET /api/v2/conversations/messaging/integrations/whatsapp
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-whatsapp
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/whatsapp',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_messaging_integrations_whatsapp(
        self,
        *,
        body: _schemas.WhatsAppIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegration:
        """[This API is deprecated. Use POST /api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup instead] Create a WhatsApp Integration

        POST /api/v2/conversations/messaging/integrations/whatsapp
        OAuth Scopes: messaging
        Permissions (ALL): messaging:whatsappIntegration:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-whatsapp
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/whatsapp',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_messaging_integrations_whatsapp_embeddedsignup(
        self,
        *,
        body: _schemas.WhatsAppEmbeddedSignupIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegration:
        """Create a WhatsApp Integration using the WhatsApp embedded signup flow

        POST /api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup
        OAuth Scopes: messaging
        Permissions (ALL): messaging:whatsappIntegration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-whatsapp-embeddedsignup
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_messaging_integrations_whatsapp_embeddedsignup_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.WhatsAppEmbeddedSignupIntegrationActivationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegration:
        """Activate a WhatsApp messaging integration created using the WhatsApp embedded signup flow

        PATCH /api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-whatsapp-embeddedsignup--integrationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integrations_whatsapp_integration_id(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegration:
        """Get a WhatsApp messaging integration

        GET /api/v2/conversations/messaging/integrations/whatsapp/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-whatsapp--integrationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/whatsapp/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_messaging_integrations_whatsapp_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.WhatsAppIntegrationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegration:
        """Update a WhatsApp messaging integration

        PATCH /api/v2/conversations/messaging/integrations/whatsapp/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-whatsapp--integrationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/whatsapp/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_messaging_integrations_whatsapp_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegration | None:
        """Delete a WhatsApp messaging integration

        DELETE /api/v2/conversations/messaging/integrations/whatsapp/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-whatsapp--integrationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/integrations/whatsapp/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_integration_twitter_oauth_settings(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterOAuthSettings:
        """Get twitter oauth settings to patch an integration

        GET /api/v2/conversations/messaging/integrations/{integrationId}/twitter/oauth/settings
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:XIntegration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations--integrationId--twitter-oauth-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/{integrationId}/twitter/oauth/settings',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_oauth_apple_callback(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthAppleAuthorizationResponse:
        """Call Authentication provider callback to validate state and code

        GET /api/v2/conversations/messaging/oauth/apple/callback
        Query params: code, state, error
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-oauth-apple-callback
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/oauth/apple/callback',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingConfigListing:
        """Get a list of messaging settings

        GET /api/v2/conversations/messaging/settings
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:setting:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_messaging_settings(
        self,
        *,
        body: _schemas.MessagingSettingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Create a messaging setting

        POST /api/v2/conversations/messaging/settings
        OAuth Scopes: messaging
        Permissions (ALL): messaging:setting:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-settings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_settings_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Get the organization's default settings that will be used as the default when creating an integration.

        GET /api/v2/conversations/messaging/settings/default
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:setting:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-settings-default
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/settings/default',
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_messaging_settings_default(
        self,
        *,
        body: _schemas.MessagingSettingDefaultRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Set the organization's default setting that may be applied to to integrations without settings

        PUT /api/v2/conversations/messaging/settings/default
        OAuth Scopes: messaging
        Permissions (ALL): messaging:setting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-settings-default
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/settings/default',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_messaging_settings_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the organization's default setting, a global default will be applied to integrations without settings

        DELETE /api/v2/conversations/messaging/settings/default
        OAuth Scopes: messaging
        Permissions (ALL): messaging:setting:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-settings-default
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/settings/default',
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_setting(
        self,
        *,
        message_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Get a messaging setting

        GET /api/v2/conversations/messaging/settings/{messageSettingId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:setting:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-settings--messageSettingId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/settings/{messageSettingId}',
            path_params={'messageSettingId': message_setting_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_messaging_setting(
        self,
        *,
        message_setting_id: str,
        body: _schemas.MessagingSettingPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Update a messaging setting

        PATCH /api/v2/conversations/messaging/settings/{messageSettingId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:setting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-settings--messageSettingId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/settings/{messageSettingId}',
            path_params={'messageSettingId': message_setting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_messaging_setting(
        self,
        *,
        message_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a messaging setting

        DELETE /api/v2/conversations/messaging/settings/{messageSettingId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:setting:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-settings--messageSettingId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/settings/{messageSettingId}',
            path_params={'messageSettingId': message_setting_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_supportedcontent(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContentListing:
        """Get a list of Supported Content profiles

        GET /api/v2/conversations/messaging/supportedcontent
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:supportedContent:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-supportedcontent
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/supportedcontent',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_messaging_supportedcontent(
        self,
        *,
        body: _schemas.SupportedContent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Create a Supported Content profile

        POST /api/v2/conversations/messaging/supportedcontent
        OAuth Scopes: messaging
        Permissions (ANY): messaging:supportedContent:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-supportedcontent
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/supportedcontent',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_supportedcontent_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Get the organization's default supported content profile that will be used as the default when creating an integration.

        GET /api/v2/conversations/messaging/supportedcontent/default
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:supportedContent:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-supportedcontent-default
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/supportedcontent/default',
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_messaging_supportedcontent_default(
        self,
        *,
        body: _schemas.SupportedContentReference | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Set the organization's default supported content profile that may be assigned to an integration when it is created.

        PUT /api/v2/conversations/messaging/supportedcontent/default
        OAuth Scopes: messaging
        Permissions (ALL): messaging:supportedContent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-supportedcontent-default
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/supportedcontent/default',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_supportedcontent_supported_content_id(
        self,
        *,
        supported_content_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Get a supported content profile

        GET /api/v2/conversations/messaging/supportedcontent/{supportedContentId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:supportedContent:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-supportedcontent--supportedContentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/supportedcontent/{supportedContentId}',
            path_params={'supportedContentId': supported_content_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_messaging_supportedcontent_supported_content_id(
        self,
        *,
        supported_content_id: str,
        body: _schemas.SupportedContent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Update a supported content profile

        PATCH /api/v2/conversations/messaging/supportedcontent/{supportedContentId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:supportedContent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-supportedcontent--supportedContentId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/supportedcontent/{supportedContentId}',
            path_params={'supportedContentId': supported_content_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_messaging_supportedcontent_supported_content_id(
        self,
        *,
        supported_content_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a supported content profile

        DELETE /api/v2/conversations/messaging/supportedcontent/{supportedContentId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:supportedContent:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-supportedcontent--supportedContentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/supportedcontent/{supportedContentId}',
            path_params={'supportedContentId': supported_content_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_messaging_threadingtimeline(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationThreadingWindow:
        """Get conversation threading window timeline for each messaging type

        GET /api/v2/conversations/messaging/threadingtimeline
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:threadingTimeline:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-threadingtimeline
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/threadingtimeline',
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_messaging_threadingtimeline(
        self,
        *,
        body: _schemas.ConversationThreadingWindow | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationThreadingWindow:
        """Update conversation threading window timeline for each messaging type

        PUT /api/v2/conversations/messaging/threadingtimeline
        OAuth Scopes: conversations
        Permissions (ALL): conversation:threadingTimeline:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-threadingtimeline
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/threadingtimeline',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_participants_attributes_search(
        self,
        *,
        body: _schemas.ConversationParticipantSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonCursorSearchResponse:
        """Search conversations

        POST /api/v2/conversations/participants/attributes/search
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:participant:attributesview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-participants-attributes-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/participants/attributes/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_screenmonitors(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringConversationEntityListing:
        """Get active screen monitoring conversations for the logged in user

        GET /api/v2/conversations/screenmonitors
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:screenMonitor:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-screenmonitors
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/screenmonitors',
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_screenmonitor(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringConversation:
        """Get screen monitoring conversation

        GET /api/v2/conversations/screenmonitors/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:screenMonitor:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-screenmonitors--conversationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/screenmonitors/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_screenshare_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/screenshares/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-screenshares--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/screenshares/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_screenshare_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/screenshares/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-screenshares--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/screenshares/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_screenshare_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/screenshares/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-screenshares--conversationId--recordingstate
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/screenshares/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Settings:
        """Get Settings

        GET /api/v2/conversations/settings
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/settings',
            headers=headers,
            timeout=timeout,
        )

    def patch_conversations_settings(
        self,
        *,
        body: _schemas.Settings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update Settings

        PATCH /api/v2/conversations/settings
        OAuth Scopes: conversations
        Permissions (ANY): conversation:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_social_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/socials/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-socials--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/socials/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_social_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/socials/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-socials--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/socials/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_social_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/socials/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-socials--conversationId--recordingstate
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/socials/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_videos_meetings(
        self,
        *,
        body: _schemas.GenerateMeetingIdRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MeetingIdRecord:
        """Generate a meetingId for a given conferenceId

        POST /api/v2/conversations/videos/meetings
        OAuth Scopes: conversations
        Permissions (ANY): video:video:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-videos-meetings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/videos/meetings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_videos_meeting(
        self,
        *,
        meeting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MeetingIdRecord:
        """Gets a record for a given meetingId

        GET /api/v2/conversations/videos/meetings/{meetingId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): video:video:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-videos-meetings--meetingId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/videos/meetings/{meetingId}',
            path_params={'meetingId': meeting_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_video_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/videos/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-videos--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/videos/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_video_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/videos/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-videos--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/videos/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_video_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/videos/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-videos--conversationId--recordingstate
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/videos/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Get conversation

        GET /api/v2/conversations/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:communication:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_conversation(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update a conversation by disconnecting all of the participants

        DELETE /api/v2/conversations/{conversationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_accessattributes(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationAccessAttributesResponse:
        """Get the access attributes on a conversation.

        GET /api/v2/conversations/{conversationId}/accessattributes
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:accessAttributes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--accessattributes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/accessattributes',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversation_accessattributes(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationAccessAttributesUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Set the access attributes on a conversation.

        PUT /api/v2/conversations/{conversationId}/accessattributes
        OAuth Scopes: conversations
        Permissions (ANY): conversation:accessAttributes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--accessattributes
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/accessattributes',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_assign(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationUser | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Attempts to manually assign a specified conversation to a specified user.  Ignores bullseye ring, PAR score, skills, and languages.

        POST /api/v2/conversations/{conversationId}/assign
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:assign, conversation:call:pull, conversation:callback:assign, conversation:callback:pull, conversation:email:assign, conversation:email:pull, conversation:message:assign, conversation:message:pull, conversation:webchat:assign, conversation:webchat:pull
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--assign
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/assign',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_barge(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Barge a conversation creating a barged in conference of connected participants.

        POST /api/v2/conversations/{conversationId}/barge
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:call:barge
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--barge
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/barge',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_cobrowse(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CobrowseWebMessagingSession:
        """Creates a cobrowse session. Requires "conversation:cobrowse:add" (for web messaging) or "conversation:cobrowsevoice:add" permission.

        POST /api/v2/conversations/{conversationId}/cobrowse
        OAuth Scopes: conversations
        Permissions (ANY): conversation:cobrowse:add, conversation:cobrowseVoice:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--cobrowse
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/cobrowse',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_communication_agentchecklists(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklistResponseList:
        """Get information of all checklists associated with a conversation.

        GET /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:agentchecklist:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--agentchecklists
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_communication_agentchecklists_finalize(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        body: _schemas.ChecklistFinalizePayload | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklistResponseList:
        """API invoked to finalize agent checklist evaluation.

        POST /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/finalize
        OAuth Scopes: conversations
        Permissions (ALL): conversation:agentchecklist:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--agentchecklists-finalize
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/finalize',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_communication_agentchecklist(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        agent_checklist_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklistResponse:
        """Get checklist info for a single checklist.

        GET /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:agentchecklist:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'agentChecklistId': agent_checklist_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_communication_agentchecklist(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        agent_checklist_id: str,
        body: _schemas.ChecklistActivationPayload | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklistResponse:
        """Agent Checklist activation API

        POST /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}
        OAuth Scopes: conversations
        Permissions (ALL): conversation:agentchecklist:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'agentChecklistId': agent_checklist_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_communication_agentchecklist_agentaction(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        agent_checklist_id: str,
        body: _schemas.AgentActionPayload | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklistResponse:
        """API invoked to capture an agent action.

        POST /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/agentaction
        OAuth Scopes: conversations
        Permissions (ALL): conversation:agentchecklist:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId--agentaction
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/agentaction',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'agentChecklistId': agent_checklist_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_communication_agentchecklist_jobs(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        agent_checklist_id: str,
        body: _schemas.ChecklistInferenceJobPayload | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChecklistInferenceJobCreationResponse:
        """Create inference job

        POST /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/jobs
        OAuth Scopes: conversations
        Permissions (ALL): conversation:agentchecklist:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId--jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/jobs',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'agentChecklistId': agent_checklist_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_communication_agentchecklist_job(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        agent_checklist_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChecklistInferenceJobResponse:
        """Get inference job status

        GET /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/jobs/{jobId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:agentchecklist:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId--jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/jobs/{jobId}',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'agentChecklistId': agent_checklist_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_communication_internalmessages(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InternalMessageDataEntityListing:
        """Get messages for communication

        GET /api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:internalMessaging:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--internalmessages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_communication_internalmessages(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        body: _schemas.InternalMessageRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InternalMessageData:
        """Send internal message

        POST /api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages
        OAuth Scopes: conversations
        Permissions (ANY): conversation:internalMessaging:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--internalmessages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_communication_internalmessage(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InternalMessageData:
        """Get message

        GET /api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages/{messageId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:internalMessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--internalmessages--messageId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages/{messageId}',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_customattributes(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomAttributesListing:
        """Get a list of custom attributes for a conversation.

        GET /api/v2/conversations/{conversationId}/customattributes
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--customattributes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/customattributes',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversation_customattributes(
        self,
        *,
        conversation_id: str,
        body: _schemas.CustomAttributesUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomAttributesIdResponse:
        """Create or update a single custom attributes record. Updating replaces all data with the provided fields.

        PUT /api/v2/conversations/{conversationId}/customattributes
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--customattributes
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/customattributes',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversation_customattributes(
        self,
        *,
        conversation_id: str,
        body: _schemas.CustomAttributesPatchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update a single custom attributes record by amending the data with only the provided fields.

        PATCH /api/v2/conversations/{conversationId}/customattributes
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--customattributes
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/customattributes',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_conversation_customattributes_bulk(
        self,
        *,
        conversation_id: str,
        body: list[_schemas.CustomAttributesUpdateRequest] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomAttributesBulkUpdateResponseMap:
        """Create or update a list of custom attributes records. Updating replaces all data with the provided fields.

        PUT /api/v2/conversations/{conversationId}/customattributes/bulk
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--customattributes-bulk
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/customattributes/bulk',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversation_customattributes_bulk(
        self,
        *,
        conversation_id: str,
        body: list[_schemas.CustomAttributesPatchRequest] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomAttributesBulkUpdateResponseMap:
        """Update a list of custom attributes record by amending the data with only the provided fields.

        PATCH /api/v2/conversations/{conversationId}/customattributes/bulk
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--customattributes-bulk
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/customattributes/bulk',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_customattribute(
        self,
        *,
        conversation_id: str,
        attributes_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomAttributes:
        """Get custom attributes by id

        GET /api/v2/conversations/{conversationId}/customattributes/{attributesId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--customattributes--attributesId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/customattributes/{attributesId}',
            path_params={'conversationId': conversation_id, 'attributesId': attributes_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_conversation_customattribute(
        self,
        *,
        conversation_id: str,
        attributes_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a custom attributes record.

        DELETE /api/v2/conversations/{conversationId}/customattributes/{attributesId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--customattributes--attributesId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/{conversationId}/customattributes/{attributesId}',
            path_params={'conversationId': conversation_id, 'attributesId': attributes_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_disconnect(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Performs a full conversation teardown. Issues disconnect requests for any connected media. Applies a system wrap-up code to any participants that are pending wrap-up. This is not intended to be the normal way of ending interactions but is available in the event of problems with the application to allow a resynchronization of state across all components. It is recommended that users submit a support case if they are relying on this endpoint systematically as there is likely something that needs investigation.

        POST /api/v2/conversations/{conversationId}/disconnect
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--disconnect
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/disconnect',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversation_participant(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update a participant.

        PATCH /api/v2/conversations/{conversationId}/participants/{participantId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--participants--participantId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversation_participant_attributes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParticipantAttributes | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the attributes on a conversation participant.

        PATCH /api/v2/conversations/{conversationId}/participants/{participantId}/attributes
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--participants--participantId--attributes
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/attributes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_participant_callbacks(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.CreateCallbackOnConversationCommand | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Create a new callback for the specified participant on the conversation.

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/callbacks
        OAuth Scopes: conversations
        Permissions (ALL): conversation:callback:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--callbacks
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/callbacks',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversation_participant_code(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        add_communication_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete a code used to add a communication to this participant

        DELETE /api/v2/conversations/{conversationId}/participants/{participantId}/codes/{addCommunicationCode}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--participants--participantId--codes--addCommunicationCode-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/codes/{addCommunicationCode}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'addCommunicationCode': add_communication_code},
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_participant_digits(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.Digits | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Sends DTMF to the participant

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/digits
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--digits
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/digits',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_conversation_participant_flaggedreason(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set flagged reason on conversation participant to indicate bad conversation quality.

        PUT /api/v2/conversations/{conversationId}/participants/{participantId}/flaggedreason
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--participants--participantId--flaggedreason
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/flaggedreason',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_conversation_participant_flaggedreason(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove flagged reason from conversation participant.

        DELETE /api/v2/conversations/{conversationId}/participants/{participantId}/flaggedreason
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--participants--participantId--flaggedreason
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/flaggedreason',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_participant_internalmessages_users_communications(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MessagingConferWithUserRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingConferResponse:
        """Setup internal message communication with user

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/internalmessages/users/communications
        OAuth Scopes: conversations
        Permissions (ANY): conversation:internalMessaging:setupWithUser
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--internalmessages-users-communications
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/internalmessages/users/communications',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_participant_replace(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant (Deprecated)

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/replace',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_participant_replace_agent(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferToAgentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified agent

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace/agent
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer, conversation:communication:blindTransferAgent
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace-agent
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/replace/agent',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_participant_replace_contact_external(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferToExternalContactRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the an external contact

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace/contact/external
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer, conversation:communication:blindTransferExternalContact
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace-contact-external
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/replace/contact/external',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_participant_replace_external(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferToExternalRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the an external contact (Deprecated)

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace/external
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer, conversation:communication:blindTransferExternal
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace-external
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/replace/external',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_participant_replace_queue(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferToQueueRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified queue

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace/queue
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer, conversation:communication:blindTransferQueue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace-queue
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/replace/queue',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_participant_secureivrsessions(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SecureSessionEntityListing:
        """Get a list of secure sessions for this participant.

        GET /api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--secureivrsessions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_participant_secureivrsessions(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.CreateSecureSession | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SecureSession:
        """Create secure IVR session. Only a participant in the conversation can invoke a secure IVR.

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--secureivrsessions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_participant_secureivrsession(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        secure_session_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SecureSession:
        """Fetch info on a secure session

        GET /api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions/{secureSessionId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--secureivrsessions--secureSessionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions/{secureSessionId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'secureSessionId': secure_session_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_participant_transfer(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferToAddressRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant by another one using the address of the destination.

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/transfer
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--transfer
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/transfer',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_participant_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation participant.

        GET /api/v2/conversations/{conversationId}/participants/{participantId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--wrapup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_participant_wrapupcodes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Get list of wrapup codes for this conversation participant

        GET /api/v2/conversations/{conversationId}/participants/{participantId}/wrapupcodes
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--wrapupcodes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/wrapupcodes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversation_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update a conversation by setting its recording state

        PATCH /api/v2/conversations/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--recordingstate
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_secureattributes(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationSecureAttributes:
        """Get the secure attributes on a conversation.

        GET /api/v2/conversations/{conversationId}/secureattributes
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:participant:attributesview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--secureattributes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/secureattributes',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversation_secureattributes(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationSecureAttributes | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Set the secure attributes on a conversation.

        PUT /api/v2/conversations/{conversationId}/secureattributes
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:attributesedit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--secureattributes
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/secureattributes',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversation_secureattributes(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationSecureAttributes | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Update the secure attributes on a conversation.

        PATCH /api/v2/conversations/{conversationId}/secureattributes
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:attributesedit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--secureattributes
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/secureattributes',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_suggestions(
        self,
        *,
        conversation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SuggestionListing:
        """Get all suggestions for a conversation.

        GET /api/v2/conversations/{conversationId}/suggestions
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:suggestion:view
        Query params: before, after, pageSize, type, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--suggestions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/suggestions',
            path_params={'conversationId': conversation_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_suggestions_feedback(
        self,
        *,
        conversation_id: str,
        body: _schemas.Feedback | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Suggestion feedback.

        POST /api/v2/conversations/{conversationId}/suggestions/feedback
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:suggestionFeedback:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--suggestions-feedback
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/suggestions/feedback',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_suggestion(
        self,
        *,
        conversation_id: str,
        suggestion_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Suggestion:
        """Get Suggestion.

        GET /api/v2/conversations/{conversationId}/suggestions/{suggestionId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:suggestion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--suggestions--suggestionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/suggestions/{suggestionId}',
            path_params={'conversationId': conversation_id, 'suggestionId': suggestion_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversation_suggestion(
        self,
        *,
        conversation_id: str,
        suggestion_id: str,
        body: _schemas.SuggestionPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Suggestion:
        """Update a suggestion.

        PATCH /api/v2/conversations/{conversationId}/suggestions/{suggestionId}
        OAuth Scopes: conversations
        Permissions (ALL): conversation:suggestion:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--suggestions--suggestionId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/suggestions/{suggestionId}',
            path_params={'conversationId': conversation_id, 'suggestionId': suggestion_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_suggestion_engagement(
        self,
        *,
        conversation_id: str,
        suggestion_id: str,
        body: _schemas.SuggestionEngagement | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SuggestionEngagement:
        """Save an engagement on the suggestion.

        POST /api/v2/conversations/{conversationId}/suggestions/{suggestionId}/engagement
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:suggestionEngagement:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--suggestions--suggestionId--engagement
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/suggestions/{suggestionId}/engagement',
            path_params={'conversationId': conversation_id, 'suggestionId': suggestion_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_summaries(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationSummariesGetResponse:
        """Get the summaries of the conversation.

        GET /api/v2/conversations/{conversationId}/summaries
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:summary:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--summaries
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/summaries',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_summary(
        self,
        *,
        conversation_id: str,
        summary_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationSummary:
        """Get a single conversation summary by ID.

        GET /api/v2/conversations/{conversationId}/summaries/{summaryId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:summary:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--summaries--summaryId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/summaries/{summaryId}',
            path_params={'conversationId': conversation_id, 'summaryId': summary_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_conversation_summary_engagements(
        self,
        *,
        conversation_id: str,
        summary_id: str,
        body: _schemas.EngagementRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update agent's engagement for the summary.

        PATCH /api/v2/conversations/{conversationId}/summaries/{summaryId}/engagements
        OAuth Scopes: conversations
        Permissions (ALL): conversation:summaryEngagement:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--summaries--summaryId--engagements
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/summaries/{summaryId}/engagements',
            path_params={'conversationId': conversation_id, 'summaryId': summary_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_summary_feedback(
        self,
        *,
        conversation_id: str,
        summary_id: str,
        body: _schemas.FeedbackAddRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Submit feedback for the summary.

        POST /api/v2/conversations/{conversationId}/summaries/{summaryId}/feedback
        OAuth Scopes: conversations
        Permissions (ALL): conversation:summaryFeedback:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--summaries--summaryId--feedback
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/summaries/{summaryId}/feedback',
            path_params={'conversationId': conversation_id, 'summaryId': summary_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversation_summary_feedback(
        self,
        *,
        conversation_id: str,
        summary_id: str,
        body: _schemas.FeedbackUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the feedback for the summary.

        PATCH /api/v2/conversations/{conversationId}/summaries/{summaryId}/feedback
        OAuth Scopes: conversations
        Permissions (ALL): conversation:summaryFeedback:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--summaries--summaryId--feedback
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/summaries/{summaryId}/feedback',
            path_params={'conversationId': conversation_id, 'summaryId': summary_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_conversation_tags(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationTagsUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Update the tags on a conversation.

        PUT /api/v2/conversations/{conversationId}/tags
        OAuth Scopes: conversations
        Permissions (ANY): conversation:externalTag:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--tags
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/tags',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_conversation_utilizationlabel(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationUtilizationLabelUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Update the utilization label on a conversation. When there is no value provided, the system default label is applied

        PATCH /api/v2/conversations/{conversationId}/utilizationlabel
        OAuth Scopes: conversations
        Permissions (ANY): conversation:utilizationLabel:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--utilizationlabel
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/utilizationlabel',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncConversationsApi:
    """Asynchronous Conversations API (309 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_analytics_conversations_activity_query(
        self,
        *,
        body: _schemas.ConversationActivityQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationActivityResponse:
        """Query for conversation activity observations

        POST /api/v2/analytics/conversations/activity/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:queueObservation:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-activity-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/activity/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_conversations_aggregates_jobs(
        self,
        *,
        body: _schemas.ConversationAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for conversation aggregates asynchronously

        POST /api/v2/analytics/conversations/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversations_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for conversation aggregates

        GET /api/v2/analytics/conversations/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_conversations_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for conversation aggregates

        DELETE /api/v2/analytics/conversations/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-conversations-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/conversations/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversations_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/conversations/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_conversations_aggregates_query(
        self,
        *,
        body: _schemas.ConversationAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationAggregateQueryResponse:
        """Query for conversation aggregates

        POST /api/v2/analytics/conversations/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/aggregates/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversations_details(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationWithoutAttributesMultiGetResponse:
        """Gets multiple conversations by id

        GET /api/v2/analytics/conversations/details
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_conversations_details_jobs(
        self,
        *,
        body: _schemas.AsyncConversationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for conversation details asynchronously

        POST /api/v2/analytics/conversations/details/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view, externalContacts:conversation:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-details-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/details/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversations_details_jobs_availability(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataAvailabilityResponse:
        """Lookup the datalake availability date and time

        GET /api/v2/analytics/conversations/details/jobs/availability
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs-availability
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details/jobs/availability',
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversations_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for conversation details

        GET /api/v2/analytics/conversations/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_conversations_details_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async details job

        DELETE /api/v2/analytics/conversations/details/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-conversations-details-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/conversations/details/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversations_details_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationAsyncQueryResponse:
        """Fetch a page of results for an async details job

        GET /api/v2/analytics/conversations/details/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Query params: cursor, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations-details-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/details/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_conversations_details_query(
        self,
        *,
        body: _schemas.ConversationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationQueryResponse:
        """Query for conversation details

        POST /api/v2/analytics/conversations/details/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view, externalContacts:conversation:viewAll
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations-details-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/details/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_conversation_details(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AnalyticsConversationWithoutAttributes:
        """Get a conversation by id

        GET /api/v2/analytics/conversations/{conversationId}/details
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:agentConversationDetail:view, analytics:conversationDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-conversations--conversationId--details
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/conversations/{conversationId}/details',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_conversation_details_properties(
        self,
        *,
        conversation_id: str,
        body: _schemas.PropertyIndexRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PropertyIndexRequest:
        """Index conversation properties

        POST /api/v2/analytics/conversations/{conversationId}/details/properties
        OAuth Scopes: analytics
        Permissions (ANY): analytics:conversationProperties:index
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-conversations--conversationId--details-properties
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/conversations/{conversationId}/details/properties',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationEntityListing:
        """Get active conversations for the logged in user

        GET /api/v2/conversations
        OAuth Scopes: conversations, conversations:readonly
        Query params: communicationType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_aftercallwork_conversation_id_participant_communication(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.AfterCallWorkUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AfterCallWorkUpdate:
        """Update after-call work for this conversation communication.

        PATCH /api/v2/conversations/aftercallwork/{conversationId}/participants/{participantId}/communications/{communicationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-aftercallwork--conversationId--participants--participantId--communications--communicationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/aftercallwork/{conversationId}/participants/{participantId}/communications/{communicationId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_callbacks(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallbackConversationEntityListing:
        """Get the logged-in user's active conversations and their Callback participants state.

        GET /api/v2/conversations/callbacks
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/callbacks',
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_callbacks(
        self,
        *,
        body: _schemas.CreateCallbackCommand | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateCallbackResponse | None:
        """Create a Callback

        POST /api/v2/conversations/callbacks
        OAuth Scopes: conversations
        Permissions (ALL): conversation:callback:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/callbacks',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_callbacks(
        self,
        *,
        body: _schemas.PatchCallbackRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PatchCallbackResponse:
        """Update a scheduled callback

        PATCH /api/v2/conversations/callbacks
        OAuth Scopes: conversations
        Permissions (ANY): conversation:callback:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/callbacks',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_callbacks_bulk_disconnect(
        self,
        *,
        body: _schemas.BulkCallbackDisconnectRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Disconnect multiple scheduled callbacks

        POST /api/v2/conversations/callbacks/bulk/disconnect
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks-bulk-disconnect
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/callbacks/bulk/disconnect',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_callbacks_bulk_update(
        self,
        *,
        body: _schemas.BulkCallbackPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkCallbackPatchResponse:
        """Update multiple scheduled callbacks

        POST /api/v2/conversations/callbacks/bulk/update
        OAuth Scopes: conversations
        Permissions (ANY): conversation:callback:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks-bulk-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/callbacks/bulk/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_callback(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallbackConversation:
        """Get callback conversation

        GET /api/v2/conversations/callbacks/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks--conversationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/callbacks/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_callback(
        self,
        *,
        conversation_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Update a conversation by disconnecting all of the participants

        PATCH /api/v2/conversations/callbacks/{conversationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks--conversationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/callbacks/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_callback_participant(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation participant

        PATCH /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks--conversationId--participants--participantId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_callback_participant_attributes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParticipantAttributes | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ParticipantAttributes:
        """Update the attributes on a conversation participant.

        PATCH /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/attributes
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks--conversationId--participants--participantId--attributes
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/attributes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_callback_participant_communication(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Update conversation participant's communication by disconnecting it.

        PATCH /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-callbacks--conversationId--participants--participantId--communications--communicationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_callback_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_callback_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_callback_participant_replace(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified user and/or address

        POST /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/replace
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-callbacks--conversationId--participants--participantId--replace
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/replace',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_callback_participant_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation participant.

        GET /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks--conversationId--participants--participantId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_callback_participant_wrapupcodes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Get list of wrapup codes for this conversation participant

        GET /api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/wrapupcodes
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-callbacks--conversationId--participants--participantId--wrapupcodes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/callbacks/{conversationId}/participants/{participantId}/wrapupcodes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_callback_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/callbacks/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-callbacks--conversationId--recordingstate
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/callbacks/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_calls(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallConversationEntityListing:
        """Get the logged-in user's active conversations and their Call participants state.

        GET /api/v2/conversations/calls
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/calls',
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_calls(
        self,
        *,
        body: _schemas.CreateCallRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateCallResponse:
        """Create a call conversation

        POST /api/v2/conversations/calls
        OAuth Scopes: conversations
        Permissions (ANY): conversation:conference:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_calls_history(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallHistoryConversationEntityListing:
        """Get call history

        GET /api/v2/conversations/calls/history
        OAuth Scopes: conversations, conversations:readonly
        Query params: pageSize, pageNumber, interval, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls-history
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/calls/history',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_calls_maximumconferenceparties(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MaxParticipants:
        """Get the maximum number of participants that this user can have on a conference

        GET /api/v2/conversations/calls/maximumconferenceparties
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls-maximumconferenceparties
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/calls/maximumconferenceparties',
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_calls_user_user_id(
        self,
        *,
        user_id: str,
        body: _schemas.CreateCallRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateCallResponse:
        """Create a call conversation on behalf of a user

        POST /api/v2/conversations/calls/user/{userId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:agentlessCall:add, conversation:call:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls-user--userId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/user/{userId}',
            path_params={'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_call(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallConversation:
        """Get call conversation

        GET /api/v2/conversations/calls/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls--conversationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/calls/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call(
        self,
        *,
        conversation_id: str,
        body: _schemas.CallCommand | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Place a new call as part of a callback conversation.

        POST /api/v2/conversations/calls/{conversationId}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_call(
        self,
        *,
        conversation_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Update a conversation by setting its recording state, merging in other conversations to create a conference, or disconnecting all of the participants

        PATCH /api/v2/conversations/calls/{conversationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_call_conference(
        self,
        *,
        conversation_id: str,
        body: _schemas.UpdateConferenceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update a conversation by merging in other conversations to create a conference

        PATCH /api/v2/conversations/calls/{conversationId}/conference
        OAuth Scopes: conversations
        Permissions (ANY): conversation:conference:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--conference
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/conference',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participants(
        self,
        *,
        conversation_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Add participants to a conversation

        POST /api/v2/conversations/calls/{conversationId}/participants
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participants_user_user_id(
        self,
        *,
        conversation_id: str,
        user_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Add participants to a conversation on behalf of a user

        POST /api/v2/conversations/calls/{conversationId}/participants/user/{userId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:agentlessCall:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants-user--userId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/user/{userId}',
            path_params={'conversationId': conversation_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_call_participant(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation participant

        PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_call_participant_attributes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParticipantAttributes | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ParticipantAttributes:
        """Update the attributes on a conversation participant.

        PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/attributes
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--attributes
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/attributes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_barge(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Barge a given participant's call creating a barged in conference of connected participants.

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/barge
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:call:barge
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--barge
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/barge',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_coach(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Listen in on the conversation from the point of view of a given participant while speaking to just the given participant.

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/coach
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:call:coach
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--coach
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/coach',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_call_participant_communication(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Update conversation participant's communication by disconnecting it. This endpoint does not update wrapup.

        PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_call_participant_communication_postflowaction(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.MandatoryPostCallActionInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set mandatory post call actions.  If both values are null or blank error will occur.

        PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/postflowaction
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:setMandatoryPostFlowAction
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--postflowaction
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/postflowaction',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_call_participant_communication_postflowaction(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove mandatory post call actions.

        DELETE /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/postflowaction
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:deleteMandatoryPostFlowAction
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--postflowaction
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/postflowaction',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_communication_summaries(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.OnDemandConversationSummaryRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OnDemandSummaryAcceptedResponse:
        """Request an on-demand summary for a call communication.

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/summaries
        OAuth Scopes: conversations
        Permissions (ALL): conversation:summary:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--summaries
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/summaries',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_call_participant_communication_uuidata(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.SetUuiDataRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Set uuiData to be sent on future commands.

        PUT /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/uuidata
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--uuidata
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/uuidata',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_call_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_consult(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransfer | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Initiate and update consult transfer (Deprecated)

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:consultTransfer
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_call_participant_consult(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransferUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Change who can speak

        PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--consult
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_call_participant_consult(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Cancel the transfer

        DELETE /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-calls--conversationId--participants--participantId--consult
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_consult_agent(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransferToAgent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Initiate a consult transfer to an agent

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/agent
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:consultTransfer, conversation:communication:consultTransferAgent
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult-agent
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/agent',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_consult_contact_external(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransferToExternalContact | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Initiate a consult transfer to an external contact

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/contact/external
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:consultTransfer, conversation:communication:consultTransferExternalContact
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult-contact-external
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/contact/external',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_consult_external(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransferToExternal | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Initiate a consult transfer to an external contact (Deprecated)

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/external
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:consultTransfer, conversation:communication:consultTransferExternal
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult-external
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/external',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_consult_queue(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransferToQueue | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Initiate a consult transfer to a queue

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/queue
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:consultTransfer, conversation:communication:consultTransferQueue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--consult-queue
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/consult/queue',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_monitor(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Listen in on the conversation from the point of view of a given participant.

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/monitor
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:call:monitor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--monitor
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/monitor',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_replace(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified user and/or address

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/replace
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--replace
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/replace',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_snippet_record(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.SnippetRecordingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Start/stop the snippet recording for a participant

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/snippet/record
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:snippetRecord
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--snippet-record
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/snippet/record',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_call_participant_user_user_id(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        user_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation participant on behalf of a user

        PATCH /api/v2/conversations/calls/{conversationId}/participants/{participantId}/user/{userId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:agentlessCall:add, conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-calls--conversationId--participants--participantId--user--userId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/user/{userId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_call_participant_voice_consult(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ConsultTransferToAddress | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsultTransferResponse:
        """Initiate voice consult transfer

        POST /api/v2/conversations/calls/{conversationId}/participants/{participantId}/voice/consult
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:consultTransfer
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-calls--conversationId--participants--participantId--voice-consult
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/voice/consult',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_call_participant_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation participant.

        GET /api/v2/conversations/calls/{conversationId}/participants/{participantId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls--conversationId--participants--participantId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_call_participant_wrapupcodes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Get list of wrapup codes for this conversation participant

        GET /api/v2/conversations/calls/{conversationId}/participants/{participantId}/wrapupcodes
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-calls--conversationId--participants--participantId--wrapupcodes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/calls/{conversationId}/participants/{participantId}/wrapupcodes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_call_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/calls/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-calls--conversationId--recordingstate
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/calls/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_cobrowsesessions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CobrowseConversationEntityListing:
        """Get active cobrowse conversations for the logged in user

        GET /api/v2/conversations/cobrowsesessions
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/cobrowsesessions',
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_cobrowsesession(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CobrowseConversation:
        """Get cobrowse conversation

        GET /api/v2/conversations/cobrowsesessions/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions--conversationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_cobrowsesession(
        self,
        *,
        conversation_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Update a conversation by disconnecting all of the participants

        PATCH /api/v2/conversations/cobrowsesessions/{conversationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-cobrowsesessions--conversationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_cobrowsesession_participant(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation participant

        PATCH /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_cobrowsesession_participant_attributes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParticipantAttributes | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ParticipantAttributes:
        """Update the attributes on a conversation participant.

        PATCH /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/attributes
        OAuth Scopes: conversations
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--attributes
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/attributes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_cobrowsesession_participant_communication(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Update conversation participant's communication by disconnecting it.

        PATCH /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}
        OAuth Scopes: conversations
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--communications--communicationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_cobrowsesession_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_cobrowsesession_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_cobrowsesession_participant_replace(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified user and/or address

        POST /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/replace
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--replace
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/replace',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_cobrowsesession_participant_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation participant.

        GET /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_cobrowsesession_participant_wrapupcodes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Get list of wrapup codes for this conversation participant

        GET /api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/wrapupcodes
        OAuth Scopes: conversations, conversations:readonly
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-cobrowsesessions--conversationId--participants--participantId--wrapupcodes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/participants/{participantId}/wrapupcodes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_cobrowsesession_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/cobrowsesessions/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-cobrowsesessions--conversationId--recordingstate
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/cobrowsesessions/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_customattributes_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationDataSchemaListing:
        """Get a list of schemas.

        GET /api/v2/conversations/customattributes/schemas
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas',
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_customattributes_schemas(
        self,
        *,
        body: _schemas.ConversationJsonSchemaRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationDataSchema:
        """Create a schema

        POST /api/v2/conversations/customattributes/schemas
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:schemaAdd
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-customattributes-schemas
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/customattributes/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_customattributes_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the list of core types enabled for a specific namespace.

        GET /api/v2/conversations/customattributes/schemas/coretypes
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas-coretypes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_customattributes_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get the core types from which all schemas are built.

        GET /api/v2/conversations/customattributes/schemas/coretypes/{coreTypeName}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas-coretypes--coreTypeName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_customattributes_schemas_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/conversations/customattributes/schemas/limits
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas-limits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas/limits',
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_customattributes_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationDataSchema:
        """Get a schema

        GET /api/v2/conversations/customattributes/schemas/{schemaId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas--schemaId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_customattributes_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.ConversationSchemaUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationDataSchema:
        """Update a schema

        PUT /api/v2/conversations/customattributes/schemas/{schemaId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:schemaEdit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-customattributes-schemas--schemaId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/customattributes/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_customattributes_schema_versions(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationDataSchemaListing:
        """Get all versions of a CCA schema

        GET /api/v2/conversations/customattributes/schemas/{schemaId}/versions
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas--schemaId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_customattributes_schema_version(
        self,
        *,
        schema_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationDataSchema:
        """Get a specific version of a schema

        GET /api/v2/conversations/customattributes/schemas/{schemaId}/versions/{versionId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:schemaView
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-customattributes-schemas--schemaId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/customattributes/schemas/{schemaId}/versions/{versionId}',
            path_params={'schemaId': schema_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_customattributes_search(
        self,
        *,
        body: _schemas.ConversationCustomAttributesSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSearchResponse:
        """Search resources.

        POST /api/v2/conversations/customattributes/search
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-customattributes-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/customattributes/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_emails(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailConversationEntityListing:
        """Get the logged-in user's active conversations and their Email participants state.

        GET /api/v2/conversations/emails
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/emails',
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_emails(
        self,
        *,
        body: _schemas.CreateEmailRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailConversation:
        """Create an email conversation

        POST /api/v2/conversations/emails
        OAuth Scopes: conversations
        Permissions (ANY): conversation:email:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_emails_agentless(
        self,
        *,
        body: _schemas.AgentlessEmailSendRequestDto | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentlessEmailSendResponseDto:
        """Create an email conversation, per API

        POST /api/v2/conversations/emails/agentless
        OAuth Scopes: conversations
        Permissions (ANY): conversation:agentlessEmail:send, conversation:email:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails-agentless
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/agentless',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_email(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailConversation:
        """Get email conversation

        GET /api/v2/conversations/emails/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_email(
        self,
        *,
        conversation_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Update a conversation by disconnecting all of the participants

        PATCH /api/v2/conversations/emails/{conversationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_email_draft(
        self,
        *,
        conversation_id: str,
        body: _schemas.CreateDraftRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Create and initialize an email draft

        POST /api/v2/conversations/emails/{conversationId}/draft
        OAuth Scopes: conversations
        Permissions (ANY): conversation:emailDraft:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--draft
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/draft',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_email_draft(
        self,
        *,
        conversation_id: str,
        body: _schemas.PatchDraftRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Update email draft headers or include message history

        PATCH /api/v2/conversations/emails/{conversationId}/draft
        OAuth Scopes: conversations
        Permissions (ANY): conversation:emailDraft:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--draft
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}/draft',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_email_draft(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Discard an email draft and reset to initial state

        DELETE /api/v2/conversations/emails/{conversationId}/draft
        OAuth Scopes: conversations
        Permissions (ANY): conversation:emailDraft:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-emails--conversationId--draft
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/emails/{conversationId}/draft',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_email_inboundmessages(
        self,
        *,
        conversation_id: str,
        body: _schemas.InboundMessageRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailConversation:
        """Send an email to an external conversation. An external conversation is one where the provider is not PureCloud based. This endpoint allows the sender of the external email to reply or send a new message to the existing conversation. The new message will be treated as part of the existing conversation and chained to it.

        POST /api/v2/conversations/emails/{conversationId}/inboundmessages
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--inboundmessages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/inboundmessages',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_email_messages(
        self,
        *,
        conversation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessagePreviewListing:
        """Get conversation messages

        GET /api/v2/conversations/emails/{conversationId}/messages
        OAuth Scopes: conversations, conversations:readonly
        Query params: includeAgentlessStitchedMessages
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--messages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/messages',
            path_params={'conversationId': conversation_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_email_messages(
        self,
        *,
        conversation_id: str,
        body: _schemas.EmailMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessageReply:
        """Send an email reply

        POST /api/v2/conversations/emails/{conversationId}/messages
        OAuth Scopes: conversations
        Permissions (ANY): conversation:email:send
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--messages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/messages',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_email_messages_draft(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Get conversation draft reply

        GET /api/v2/conversations/emails/{conversationId}/messages/draft
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--messages-draft
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/messages/draft',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_email_messages_draft(
        self,
        *,
        conversation_id: str,
        body: _schemas.EmailMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Update conversation draft reply

        PUT /api/v2/conversations/emails/{conversationId}/messages/draft
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-emails--conversationId--messages-draft
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/emails/{conversationId}/messages/draft',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_email_messages_draft(
        self,
        *,
        conversation_id: str,
        body: _schemas.DraftManipulationRequest | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Reset conversation draft to its initial state and/or auto-fill draft content

        PATCH /api/v2/conversations/emails/{conversationId}/messages/draft
        OAuth Scopes: conversations
        Query params: autoFill, discard
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--messages-draft
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}/messages/draft',
            path_params={'conversationId': conversation_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_email_messages_draft_attachments_copy(
        self,
        *,
        conversation_id: str,
        body: _schemas.CopyAttachmentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Copy attachments from an email message to the current draft.

        POST /api/v2/conversations/emails/{conversationId}/messages/draft/attachments/copy
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--messages-draft-attachments-copy
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/messages/draft/attachments/copy',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_email_messages_draft_attachments_uploads(
        self,
        *,
        conversation_id: str,
        body: _schemas.UploadAttachmentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadAttachmentResponse:
        """Create a URL to upload a message attachment file

        POST /api/v2/conversations/emails/{conversationId}/messages/draft/attachments/uploads
        OAuth Scopes: conversations
        Permissions (ANY): conversation:emailAttachment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--messages-draft-attachments-uploads
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/messages/draft/attachments/uploads',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_email_messages_draft_attachment(
        self,
        *,
        conversation_id: str,
        attachment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete attachment from draft

        DELETE /api/v2/conversations/emails/{conversationId}/messages/draft/attachments/{attachmentId}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-emails--conversationId--messages-draft-attachments--attachmentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/emails/{conversationId}/messages/draft/attachments/{attachmentId}',
            path_params={'conversationId': conversation_id, 'attachmentId': attachment_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_email_message(
        self,
        *,
        conversation_id: str,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailMessage:
        """Get conversation message

        GET /api/v2/conversations/emails/{conversationId}/messages/{messageId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--messages--messageId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/messages/{messageId}',
            path_params={'conversationId': conversation_id, 'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_email_participant(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation participant

        PATCH /api/v2/conversations/emails/{conversationId}/participants/{participantId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:email:park, conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--participants--participantId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_email_participant_attributes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParticipantAttributes | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ParticipantAttributes:
        """Update the attributes on a conversation participant.

        PATCH /api/v2/conversations/emails/{conversationId}/participants/{participantId}/attributes
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--participants--participantId--attributes
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/attributes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_email_participant_communication(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Update conversation participant's communication by disconnecting it. This endpoint does not update wrapup.

        PATCH /api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--participants--participantId--communications--communicationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_email_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_email_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_email_participant_parkingstate(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParkingStateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation by setting its parking state

        PATCH /api/v2/conversations/emails/{conversationId}/participants/{participantId}/parkingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:email:park
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-emails--conversationId--participants--participantId--parkingstate
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/parkingstate',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_email_participant_replace(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified user and/or address

        POST /api/v2/conversations/emails/{conversationId}/participants/{participantId}/replace
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--participants--participantId--replace
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/replace',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_email_participant_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation participant.

        GET /api/v2/conversations/emails/{conversationId}/participants/{participantId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--participants--participantId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_email_participant_wrapupcodes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Get list of wrapup codes for this conversation participant

        GET /api/v2/conversations/emails/{conversationId}/participants/{participantId}/wrapupcodes
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--participants--participantId--wrapupcodes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/participants/{participantId}/wrapupcodes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_email_reconnect(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Reconnect the user to the most recently disconnected customer on a fully disconnected email conversation

        POST /api/v2/conversations/emails/{conversationId}/reconnect
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:reconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--reconnect
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/reconnect',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_email_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/emails/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-emails--conversationId--recordingstate
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/emails/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_email_settings(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailsSettings:
        """Get emails settings for a given conversation

        GET /api/v2/conversations/emails/{conversationId}/settings
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails--conversationId--settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/{conversationId}/settings',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_email_summaries(
        self,
        *,
        conversation_id: str,
        body: _schemas.OnDemandConversationSummaryRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OnDemandEmailSummaryAcceptedResponse:
        """Request an on-demand summary for an email conversation.

        POST /api/v2/conversations/emails/{conversationId}/summaries
        OAuth Scopes: conversations
        Permissions (ALL): conversation:emailSummary:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails--conversationId--summaries
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/{conversationId}/summaries',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_faxes(
        self,
        *,
        body: _schemas.FaxSendRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxSendResponse:
        """Create Fax Conversation

        POST /api/v2/conversations/faxes
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-faxes
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/faxes',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_internalmessages(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InternalMessageConversationEntityListing:
        """Get the logged-in user's active conversations and their InternalMessage participants state.

        GET /api/v2/conversations/internalmessages
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:internalMessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-internalmessages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/internalmessages',
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_internalmessage(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InternalMessageConversation:
        """Get internal message conversation

        GET /api/v2/conversations/internalmessages/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:internalMessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-internalmessages--conversationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/internalmessages/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_keyconfigurations(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationEncryptionConfigurationListing:
        """Get a list of key configurations data

        GET /api/v2/conversations/keyconfigurations
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:encryptionKey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-keyconfigurations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/keyconfigurations',
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_keyconfigurations(
        self,
        *,
        body: _schemas.ConversationEncryptionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationEncryptionConfiguration:
        """Setup configurations for encryption key creation

        POST /api/v2/conversations/keyconfigurations
        OAuth Scopes: conversations
        Permissions (ANY): conversation:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-keyconfigurations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/keyconfigurations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_keyconfigurations_validate(
        self,
        *,
        body: _schemas.ConversationEncryptionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationEncryptionConfiguration:
        """Validate encryption key configurations without saving it

        POST /api/v2/conversations/keyconfigurations/validate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-keyconfigurations-validate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/keyconfigurations/validate',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_keyconfiguration(
        self,
        *,
        keyconfigurations_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationEncryptionConfiguration:
        """Get the encryption key configurations

        GET /api/v2/conversations/keyconfigurations/{keyconfigurationsId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:encryptionKey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-keyconfigurations--keyconfigurationsId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/keyconfigurations/{keyconfigurationsId}',
            path_params={'keyconfigurationsId': keyconfigurations_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_keyconfiguration(
        self,
        *,
        keyconfigurations_id: str,
        body: _schemas.ConversationEncryptionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationEncryptionConfiguration:
        """Update the encryption key configurations

        PUT /api/v2/conversations/keyconfigurations/{keyconfigurationsId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-keyconfigurations--keyconfigurationsId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/keyconfigurations/{keyconfigurationsId}',
            path_params={'keyconfigurationsId': keyconfigurations_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messages(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageConversationEntityListing:
        """Get the logged-in user's active conversations and their Message participants state.

        GET /api/v2/conversations/messages
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messages',
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_messages(
        self,
        *,
        body: _schemas.CreateOutboundMessagingConversationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateOutboundMessagingConversationResponse:
        """Create an outbound messaging conversation.

        POST /api/v2/conversations/messages
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_messages_agentless(
        self,
        *,
        body: _schemas.SendAgentlessOutboundMessageRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SendAgentlessOutboundMessageResponse | None:
        """Send an agentless outbound message

        POST /api/v2/conversations/messages/agentless
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages-agentless
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/agentless',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messages_cachedmedia(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CachedMediaItemEntityListing:
        """Get a list of cached media items

        GET /api/v2/conversations/messages/cachedmedia
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:cachedMedia:view
        Query params: pageSize, pageNumber, url
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages-cachedmedia
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/cachedmedia',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messages_cachedmedia_cached_media_item_id(
        self,
        *,
        cached_media_item_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CachedMediaItem:
        """Get a cached media item

        GET /api/v2/conversations/messages/cachedmedia/{cachedMediaItemId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:cachedMedia:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages-cachedmedia--cachedMediaItemId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/cachedmedia/{cachedMediaItemId}',
            path_params={'cachedMediaItemId': cached_media_item_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_messages_cachedmedia_cached_media_item_id(
        self,
        *,
        cached_media_item_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a cached media item asychronously

        DELETE /api/v2/conversations/messages/cachedmedia/{cachedMediaItemId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:cachedMedia:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messages-cachedmedia--cachedMediaItemId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messages/cachedmedia/{cachedMediaItemId}',
            path_params={'cachedMediaItemId': cached_media_item_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_messages_inbound_open(
        self,
        *,
        body: _schemas.OpenNormalizedMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenNormalizedMessage:
        """Send an inbound Open Message

        POST /api/v2/conversations/messages/inbound/open
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:receive
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages-inbound-open
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/inbound/open',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_message(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageConversation:
        """Get message conversation

        GET /api/v2/conversations/messages/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_message(
        self,
        *,
        conversation_id: str,
        body: _schemas.Conversation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Update a conversation by disconnecting all of the participants

        PATCH /api/v2/conversations/messages/{conversationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect, conversation:message:park
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messages/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_communication_messages(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        body: _schemas.AdditionalMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageData | None:
        """Send message

        POST /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages
        OAuth Scopes: conversations
        Permissions (ANY): conversation:message:create, conversation:webmessaging:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--communications--communicationId--messages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_message_communication_messages_media(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageMediaListing:
        """Get message media list by status

        GET /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:messageMedia:view
        Query params: status, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--communications--communicationId--messages-media
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_communication_messages_media_uploads(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        body: _schemas.UploadMediaRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageMediaUploadData:
        """Create a URL to upload a message media file

        POST /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media/uploads
        OAuth Scopes: conversations
        Permissions (ANY): conversation:message:create, conversation:socialmedia:create, conversation:webmessaging:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--communications--communicationId--messages-media-uploads
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media/uploads',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_message_communication_messages_media_media_id(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        media_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageMediaData:
        """Get media

        GET /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media/{mediaId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:message:view, conversation:webmessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--communications--communicationId--messages-media--mediaId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/messages/media/{mediaId}',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'mediaId': media_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_communication_socialmedia_messages(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        body: _schemas.AdditionalSocialMediaMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialMediaMessageData:
        """Send a social media message

        POST /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/socialmedia/messages
        OAuth Scopes: conversations
        Permissions (ANY): conversation:socialmedia:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--communications--communicationId--socialmedia-messages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/socialmedia/messages',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_communication_typing(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        body: _schemas.MessageTypingEventRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Send message typing event

        POST /api/v2/conversations/messages/{conversationId}/communications/{communicationId}/typing
        OAuth Scopes: conversations
        Permissions (ANY): conversation:message:create, conversation:webmessaging:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--communications--communicationId--typing
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/communications/{communicationId}/typing',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_messages_bulk(
        self,
        *,
        conversation_id: str,
        body: list[str] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TextMessageListing:
        """Get messages in batch

        POST /api/v2/conversations/messages/{conversationId}/messages/bulk
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:message:view, conversation:webmessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--messages-bulk
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/messages/bulk',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_message_message(
        self,
        *,
        conversation_id: str,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageData:
        """Get conversation message

        GET /api/v2/conversations/messages/{conversationId}/messages/{messageId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:message:view, conversation:webmessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--messages--messageId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}/messages/{messageId}',
            path_params={'conversationId': conversation_id, 'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_message_participant(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation participant

        PATCH /api/v2/conversations/messages/{conversationId}/participants/{participantId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId--participants--participantId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_message_participant_attributes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParticipantAttributes | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ParticipantAttributes:
        """Update the attributes on a conversation participant.

        PATCH /api/v2/conversations/messages/{conversationId}/participants/{participantId}/attributes
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId--participants--participantId--attributes
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/attributes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_message_participant_communication(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Update conversation participant's communication by disconnecting it. This endpoint does not update wrapup.

        PATCH /api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId--participants--participantId--communications--communicationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_participant_communication_summaries(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.OnDemandConversationSummaryRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OnDemandSummaryAcceptedResponse:
        """Request an on-demand summary for a message communication.

        POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/summaries
        OAuth Scopes: conversations
        Permissions (ALL): conversation:summary:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--communications--communicationId--summaries
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/summaries',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_message_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_participant_monitor(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Listen in on the conversation from the point of view of a given participant.

        POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/monitor
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:message:monitor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--monitor
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/monitor',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_message_participant_parkingstate(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParkingStateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update conversation by setting its parking state

        PATCH /api/v2/conversations/messages/{conversationId}/participants/{participantId}/parkingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:message:park
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messages--conversationId--participants--participantId--parkingstate
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/parkingstate',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_participant_replace(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified user and/or address

        POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/replace
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--replace
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/replace',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_participant_takeover(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """The User performing this action will takeover the conversation from the participant specified.

        POST /api/v2/conversations/messages/{conversationId}/participants/{participantId}/takeover
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:message:takeover
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--conversationId--participants--participantId--takeover
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/takeover',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_message_participant_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation participant.

        GET /api/v2/conversations/messages/{conversationId}/participants/{participantId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--participants--participantId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_message_participant_wrapupcodes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Get list of wrapup codes for this conversation participant

        GET /api/v2/conversations/messages/{conversationId}/participants/{participantId}/wrapupcodes
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--conversationId--participants--participantId--wrapupcodes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{conversationId}/participants/{participantId}/wrapupcodes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_message_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/messages/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messages--conversationId--recordingstate
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/messages/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_inbound_open_event(
        self,
        *,
        integration_id: str,
        body: _schemas.OpenInboundNormalizedEvent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenEventNormalizedMessage:
        """Send an inbound Open Event Message

        POST /api/v2/conversations/messages/{integrationId}/inbound/open/event
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:receive
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--integrationId--inbound-open-event
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{integrationId}/inbound/open/event',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_inbound_open_message(
        self,
        *,
        integration_id: str,
        body: _schemas.OpenInboundNormalizedMessage | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenMessageNormalizedMessage:
        """Send inbound Open Message

        POST /api/v2/conversations/messages/{integrationId}/inbound/open/message
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:receive
        Query params: prefetchConversationId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--integrationId--inbound-open-message
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{integrationId}/inbound/open/message',
            path_params={'integrationId': integration_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_inbound_open_receipt(
        self,
        *,
        integration_id: str,
        body: _schemas.OpenInboundNormalizedReceipt | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenReceiptNormalizedMessage:
        """Send an inbound Open Receipt Message

        POST /api/v2/conversations/messages/{integrationId}/inbound/open/receipt
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:receive
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--integrationId--inbound-open-receipt
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{integrationId}/inbound/open/receipt',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_message_inbound_open_structured_response(
        self,
        *,
        integration_id: str,
        body: _schemas.OpenInboundStructuredResponseMessage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenStructuredResponseNormalizedMessage:
        """Send inbound Open Response

        POST /api/v2/conversations/messages/{integrationId}/inbound/open/structured/response
        OAuth Scopes: conversations
        Permissions (ALL): conversation:message:receive
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messages--integrationId--inbound-open-structured-response
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messages/{integrationId}/inbound/open/structured/response',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_message_details(
        self,
        *,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessageData:
        """Get message

        GET /api/v2/conversations/messages/{messageId}/details
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:message:view, conversation:webmessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messages--messageId--details
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messages/{messageId}/details',
            path_params={'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_facebook_app(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookAppCredentials:
        """Get Genesys Facebook App Id

        GET /api/v2/conversations/messaging/facebook/app
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-facebook-app
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/facebook/app',
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_facebook_permissions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookPermissionEntityListing:
        """Get a list of Facebook Permissions

        GET /api/v2/conversations/messaging/facebook/permissions
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ANY): messaging:conversationInstagramIntegration:add, messaging:integration:add, messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-facebook-permissions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/facebook/permissions',
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_identityresolution_integrations_apple_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppleIdentityResolutionConfig:
        """Get Apple messaging integration identity resolution settings

        GET /api/v2/conversations/messaging/identityresolution/integrations/apple/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:identityResolutionApple:view, messaging:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-apple--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/identityresolution/integrations/apple/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_messaging_identityresolution_integrations_apple_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.AppleIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppleIdentityResolutionConfig:
        """Create an identity resolution settings for a Apple messaging integration

        PUT /api/v2/conversations/messaging/identityresolution/integrations/apple/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:identityResolutionApple:edit, messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-apple--integrationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/identityresolution/integrations/apple/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_identityresolution_integrations_facebook_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookIdentityResolutionConfig:
        """Get Facebook messaging integration identity resolution settings

        GET /api/v2/conversations/messaging/identityresolution/integrations/facebook/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:identityResolutionFacebook:view, messaging:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-facebook--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/identityresolution/integrations/facebook/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_messaging_identityresolution_integrations_facebook_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.FacebookIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookIdentityResolutionConfig:
        """Create an identity resolution settings for a Facebook messaging integration

        PUT /api/v2/conversations/messaging/identityresolution/integrations/facebook/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:identityResolutionFacebook:edit, messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-facebook--integrationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/identityresolution/integrations/facebook/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_identityresolution_integrations_instagram_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramIdentityResolutionConfig:
        """Get an Instagram integration identity resolution settings

        GET /api/v2/conversations/messaging/identityresolution/integrations/instagram/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:identityResolutionInstagram:view, messaging:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-instagram--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/identityresolution/integrations/instagram/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_messaging_identityresolution_integrations_instagram_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.InstagramIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramIdentityResolutionConfig:
        """Create identity resolution settings for an Instagram messaging integration

        PUT /api/v2/conversations/messaging/identityresolution/integrations/instagram/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:identityResolutionInstagram:edit, messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-instagram--integrationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/identityresolution/integrations/instagram/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_identityresolution_integrations_open_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenMessagingIdentityResolutionConfig:
        """Get an open messaging integration Identity Resolution settings

        GET /api/v2/conversations/messaging/identityresolution/integrations/open/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:identityResolutionOpen:view, messaging:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-open--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/identityresolution/integrations/open/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_messaging_identityresolution_integrations_open_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.OpenMessagingIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenMessagingIdentityResolutionConfig:
        """Update an open messaging integration Identity Resolution settings

        PUT /api/v2/conversations/messaging/identityresolution/integrations/open/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:identityResolutionOpen:edit, messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-open--integrationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/identityresolution/integrations/open/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_identityresolution_integrations_twitter_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterIdentityResolutionConfig:
        """Get X (Formally Twitter) messaging integration identity resolution settings

        GET /api/v2/conversations/messaging/identityresolution/integrations/twitter/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:identityResolutionX:view, messaging:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-twitter--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/identityresolution/integrations/twitter/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_messaging_identityresolution_integrations_twitter_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.TwitterIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterIdentityResolutionConfig:
        """Create an identity resolution settings for an X (Formally Twitter) messaging integration

        PUT /api/v2/conversations/messaging/identityresolution/integrations/twitter/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:XIntegration:edit, messaging:identityResolutionX:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-twitter--integrationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/identityresolution/integrations/twitter/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_identityresolution_integrations_whatsapp_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIdentityResolutionConfig:
        """Get a whatsApp integration Identity Resolution settings

        GET /api/v2/conversations/messaging/identityresolution/integrations/whatsapp/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:identityResolutionWhatsApp:view, messaging:integration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-identityresolution-integrations-whatsapp--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/identityresolution/integrations/whatsapp/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_messaging_identityresolution_integrations_whatsapp_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.WhatsAppIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIdentityResolutionConfig:
        """Update a whatsApp integration Identity Resolution settings

        PUT /api/v2/conversations/messaging/identityresolution/integrations/whatsapp/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:identityResolutionWhatsApp:edit, messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-identityresolution-integrations-whatsapp--integrationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/identityresolution/integrations/whatsapp/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingIntegrationEntityListing:
        """Get a list of Integrations

        GET /api/v2/conversations/messaging/integrations
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_apple(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppleIntegrationEntityListing:
        """Get a list of Apple Integrations

        GET /api/v2/conversations/messaging/integrations/apple
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-apple
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/apple',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_messaging_integrations_apple(
        self,
        *,
        body: _schemas.AppleIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppleIntegration:
        """Create Apple Integration

        POST /api/v2/conversations/messaging/integrations/apple
        OAuth Scopes: messaging
        Permissions (ALL): messaging:appleIntegration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-apple
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/apple',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_apple_integration_id(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppleIntegration:
        """Get an Apple messaging integration

        GET /api/v2/conversations/messaging/integrations/apple/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-apple--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/apple/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_messaging_integrations_apple_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.AppleIntegrationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppleIntegration:
        """Update an Apple messaging integration

        PATCH /api/v2/conversations/messaging/integrations/apple/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:appleIntegration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-apple--integrationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/apple/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_messaging_integrations_apple_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an Apple messaging integration

        DELETE /api/v2/conversations/messaging/integrations/apple/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-apple--integrationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/integrations/apple/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_facebook(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookIntegrationEntityListing:
        """Get a list of Facebook Integrations

        GET /api/v2/conversations/messaging/integrations/facebook
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-facebook
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/facebook',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_messaging_integrations_facebook(
        self,
        *,
        body: _schemas.FacebookIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookIntegration:
        """Create a Facebook Integration

        POST /api/v2/conversations/messaging/integrations/facebook
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-facebook
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/facebook',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_facebook_integration_id(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookIntegration:
        """Get a Facebook messaging integration

        GET /api/v2/conversations/messaging/integrations/facebook/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-facebook--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/facebook/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_messaging_integrations_facebook_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.FacebookIntegrationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookIntegration:
        """Update Facebook messaging integration

        PATCH /api/v2/conversations/messaging/integrations/facebook/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-facebook--integrationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/facebook/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_messaging_integrations_facebook_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Facebook messaging integration

        DELETE /api/v2/conversations/messaging/integrations/facebook/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-facebook--integrationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/integrations/facebook/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_instagram(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramIntegrationEntityListing:
        """Get a list of Instagram Integrations

        GET /api/v2/conversations/messaging/integrations/instagram
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-instagram
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/instagram',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_messaging_integrations_instagram(
        self,
        *,
        body: _schemas.InstagramIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramIntegration:
        """Create Instagram Integration

        POST /api/v2/conversations/messaging/integrations/instagram
        OAuth Scopes: messaging
        Permissions (ALL): messaging:conversationInstagramIntegration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-instagram
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/instagram',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_instagram_integration_id(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramIntegration:
        """Get Instagram messaging integration

        GET /api/v2/conversations/messaging/integrations/instagram/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-instagram--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/instagram/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_messaging_integrations_instagram_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.InstagramIntegrationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramIntegration:
        """Update Instagram messaging integration

        PATCH /api/v2/conversations/messaging/integrations/instagram/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-instagram--integrationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/instagram/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_messaging_integrations_instagram_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Instagram messaging integration

        DELETE /api/v2/conversations/messaging/integrations/instagram/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-instagram--integrationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/integrations/instagram/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_open(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenIntegrationEntityListing:
        """Get a list of Open messaging integrations

        GET /api/v2/conversations/messaging/integrations/open
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-open
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/open',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_messaging_integrations_open(
        self,
        *,
        body: _schemas.OpenIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenIntegration:
        """Create an Open messaging integration

        POST /api/v2/conversations/messaging/integrations/open
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-open
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/open',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_open_integration_id(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenIntegration:
        """Get an Open messaging integration

        GET /api/v2/conversations/messaging/integrations/open/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-open--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/open/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_messaging_integrations_open_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.OpenIntegrationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenIntegration:
        """Update an Open messaging integration

        PATCH /api/v2/conversations/messaging/integrations/open/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-open--integrationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/open/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_messaging_integrations_open_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an Open messaging integration

        DELETE /api/v2/conversations/messaging/integrations/open/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-open--integrationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/integrations/open/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_twitter(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterIntegrationEntityListing:
        """Get a list of Twitter Integrations

        GET /api/v2/conversations/messaging/integrations/twitter
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-twitter
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/twitter',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_messaging_integrations_twitter(
        self,
        *,
        body: _schemas.TwitterIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterIntegration:
        """Create Twitter Integration

        POST /api/v2/conversations/messaging/integrations/twitter
        OAuth Scopes: messaging
        Permissions (ALL): messaging:XIntegration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-twitter
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/twitter',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_twitter_oauth_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterSignupOAuthSettings:
        """Get twitter oauth settings

        GET /api/v2/conversations/messaging/integrations/twitter/oauth/settings
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:XIntegration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-twitter-oauth-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/twitter/oauth/settings',
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_twitter_integration_id(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterIntegration:
        """Get Twitter messaging integration

        GET /api/v2/conversations/messaging/integrations/twitter/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-twitter--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/twitter/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_messaging_integrations_twitter_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.TwitterIntegrationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterIntegration:
        """Update a Twitter messaging integration

        PATCH /api/v2/conversations/messaging/integrations/twitter/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:XIntegration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-twitter--integrationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/twitter/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_messaging_integrations_twitter_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Twitter messaging integration

        DELETE /api/v2/conversations/messaging/integrations/twitter/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-twitter--integrationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/integrations/twitter/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_whatsapp(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegrationEntityListing:
        """Get a list of WhatsApp Integrations

        GET /api/v2/conversations/messaging/integrations/whatsapp
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: pageSize, pageNumber, expand, supportedContent.id, messagingSetting.id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-whatsapp
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/whatsapp',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_messaging_integrations_whatsapp(
        self,
        *,
        body: _schemas.WhatsAppIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegration:
        """[This API is deprecated. Use POST /api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup instead] Create a WhatsApp Integration

        POST /api/v2/conversations/messaging/integrations/whatsapp
        OAuth Scopes: messaging
        Permissions (ALL): messaging:whatsappIntegration:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-whatsapp
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/whatsapp',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_messaging_integrations_whatsapp_embeddedsignup(
        self,
        *,
        body: _schemas.WhatsAppEmbeddedSignupIntegrationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegration:
        """Create a WhatsApp Integration using the WhatsApp embedded signup flow

        POST /api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup
        OAuth Scopes: messaging
        Permissions (ALL): messaging:whatsappIntegration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-integrations-whatsapp-embeddedsignup
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_messaging_integrations_whatsapp_embeddedsignup_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.WhatsAppEmbeddedSignupIntegrationActivationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegration:
        """Activate a WhatsApp messaging integration created using the WhatsApp embedded signup flow

        PATCH /api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-whatsapp-embeddedsignup--integrationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/whatsapp/embeddedsignup/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integrations_whatsapp_integration_id(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegration:
        """Get a WhatsApp messaging integration

        GET /api/v2/conversations/messaging/integrations/whatsapp/{integrationId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:integration:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations-whatsapp--integrationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/whatsapp/{integrationId}',
            path_params={'integrationId': integration_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_messaging_integrations_whatsapp_integration_id(
        self,
        *,
        integration_id: str,
        body: _schemas.WhatsAppIntegrationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegration:
        """Update a WhatsApp messaging integration

        PATCH /api/v2/conversations/messaging/integrations/whatsapp/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-integrations-whatsapp--integrationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/integrations/whatsapp/{integrationId}',
            path_params={'integrationId': integration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_messaging_integrations_whatsapp_integration_id(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppIntegration | None:
        """Delete a WhatsApp messaging integration

        DELETE /api/v2/conversations/messaging/integrations/whatsapp/{integrationId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:integration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-integrations-whatsapp--integrationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/integrations/whatsapp/{integrationId}',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_integration_twitter_oauth_settings(
        self,
        *,
        integration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterOAuthSettings:
        """Get twitter oauth settings to patch an integration

        GET /api/v2/conversations/messaging/integrations/{integrationId}/twitter/oauth/settings
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:XIntegration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-integrations--integrationId--twitter-oauth-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/integrations/{integrationId}/twitter/oauth/settings',
            path_params={'integrationId': integration_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_oauth_apple_callback(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OAuthAppleAuthorizationResponse:
        """Call Authentication provider callback to validate state and code

        GET /api/v2/conversations/messaging/oauth/apple/callback
        Query params: code, state, error
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-oauth-apple-callback
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/oauth/apple/callback',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingConfigListing:
        """Get a list of messaging settings

        GET /api/v2/conversations/messaging/settings
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:setting:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_messaging_settings(
        self,
        *,
        body: _schemas.MessagingSettingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Create a messaging setting

        POST /api/v2/conversations/messaging/settings
        OAuth Scopes: messaging
        Permissions (ALL): messaging:setting:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-settings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_settings_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Get the organization's default settings that will be used as the default when creating an integration.

        GET /api/v2/conversations/messaging/settings/default
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:setting:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-settings-default
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/settings/default',
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_messaging_settings_default(
        self,
        *,
        body: _schemas.MessagingSettingDefaultRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Set the organization's default setting that may be applied to to integrations without settings

        PUT /api/v2/conversations/messaging/settings/default
        OAuth Scopes: messaging
        Permissions (ALL): messaging:setting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-settings-default
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/settings/default',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_messaging_settings_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the organization's default setting, a global default will be applied to integrations without settings

        DELETE /api/v2/conversations/messaging/settings/default
        OAuth Scopes: messaging
        Permissions (ALL): messaging:setting:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-settings-default
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/settings/default',
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_setting(
        self,
        *,
        message_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Get a messaging setting

        GET /api/v2/conversations/messaging/settings/{messageSettingId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:setting:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-settings--messageSettingId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/settings/{messageSettingId}',
            path_params={'messageSettingId': message_setting_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_messaging_setting(
        self,
        *,
        message_setting_id: str,
        body: _schemas.MessagingSettingPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingSetting:
        """Update a messaging setting

        PATCH /api/v2/conversations/messaging/settings/{messageSettingId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:setting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-settings--messageSettingId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/settings/{messageSettingId}',
            path_params={'messageSettingId': message_setting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_messaging_setting(
        self,
        *,
        message_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a messaging setting

        DELETE /api/v2/conversations/messaging/settings/{messageSettingId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:setting:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-settings--messageSettingId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/settings/{messageSettingId}',
            path_params={'messageSettingId': message_setting_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_supportedcontent(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContentListing:
        """Get a list of Supported Content profiles

        GET /api/v2/conversations/messaging/supportedcontent
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:supportedContent:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-supportedcontent
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/supportedcontent',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_messaging_supportedcontent(
        self,
        *,
        body: _schemas.SupportedContent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Create a Supported Content profile

        POST /api/v2/conversations/messaging/supportedcontent
        OAuth Scopes: messaging
        Permissions (ANY): messaging:supportedContent:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-messaging-supportedcontent
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/messaging/supportedcontent',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_supportedcontent_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Get the organization's default supported content profile that will be used as the default when creating an integration.

        GET /api/v2/conversations/messaging/supportedcontent/default
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:supportedContent:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-supportedcontent-default
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/supportedcontent/default',
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_messaging_supportedcontent_default(
        self,
        *,
        body: _schemas.SupportedContentReference | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Set the organization's default supported content profile that may be assigned to an integration when it is created.

        PUT /api/v2/conversations/messaging/supportedcontent/default
        OAuth Scopes: messaging
        Permissions (ALL): messaging:supportedContent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-supportedcontent-default
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/supportedcontent/default',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_supportedcontent_supported_content_id(
        self,
        *,
        supported_content_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Get a supported content profile

        GET /api/v2/conversations/messaging/supportedcontent/{supportedContentId}
        OAuth Scopes: messaging, messaging:readonly
        Permissions (ALL): messaging:supportedContent:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-supportedcontent--supportedContentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/supportedcontent/{supportedContentId}',
            path_params={'supportedContentId': supported_content_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_messaging_supportedcontent_supported_content_id(
        self,
        *,
        supported_content_id: str,
        body: _schemas.SupportedContent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedContent:
        """Update a supported content profile

        PATCH /api/v2/conversations/messaging/supportedcontent/{supportedContentId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:supportedContent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-messaging-supportedcontent--supportedContentId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/messaging/supportedcontent/{supportedContentId}',
            path_params={'supportedContentId': supported_content_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_messaging_supportedcontent_supported_content_id(
        self,
        *,
        supported_content_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a supported content profile

        DELETE /api/v2/conversations/messaging/supportedcontent/{supportedContentId}
        OAuth Scopes: messaging
        Permissions (ALL): messaging:supportedContent:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-messaging-supportedcontent--supportedContentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/messaging/supportedcontent/{supportedContentId}',
            path_params={'supportedContentId': supported_content_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_messaging_threadingtimeline(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationThreadingWindow:
        """Get conversation threading window timeline for each messaging type

        GET /api/v2/conversations/messaging/threadingtimeline
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:threadingTimeline:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-messaging-threadingtimeline
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/messaging/threadingtimeline',
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_messaging_threadingtimeline(
        self,
        *,
        body: _schemas.ConversationThreadingWindow | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationThreadingWindow:
        """Update conversation threading window timeline for each messaging type

        PUT /api/v2/conversations/messaging/threadingtimeline
        OAuth Scopes: conversations
        Permissions (ALL): conversation:threadingTimeline:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-messaging-threadingtimeline
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/messaging/threadingtimeline',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_participants_attributes_search(
        self,
        *,
        body: _schemas.ConversationParticipantSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonCursorSearchResponse:
        """Search conversations

        POST /api/v2/conversations/participants/attributes/search
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:participant:attributesview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-participants-attributes-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/participants/attributes/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_screenmonitors(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringConversationEntityListing:
        """Get active screen monitoring conversations for the logged in user

        GET /api/v2/conversations/screenmonitors
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:screenMonitor:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-screenmonitors
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/screenmonitors',
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_screenmonitor(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenMonitoringConversation:
        """Get screen monitoring conversation

        GET /api/v2/conversations/screenmonitors/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:screenMonitor:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-screenmonitors--conversationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/screenmonitors/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_screenshare_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/screenshares/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-screenshares--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/screenshares/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_screenshare_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/screenshares/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-screenshares--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/screenshares/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_screenshare_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/screenshares/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-screenshares--conversationId--recordingstate
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/screenshares/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Settings:
        """Get Settings

        GET /api/v2/conversations/settings
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/settings',
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversations_settings(
        self,
        *,
        body: _schemas.Settings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update Settings

        PATCH /api/v2/conversations/settings
        OAuth Scopes: conversations
        Permissions (ANY): conversation:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_social_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/socials/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-socials--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/socials/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_social_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/socials/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-socials--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/socials/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_social_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/socials/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-socials--conversationId--recordingstate
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/socials/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_videos_meetings(
        self,
        *,
        body: _schemas.GenerateMeetingIdRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MeetingIdRecord:
        """Generate a meetingId for a given conferenceId

        POST /api/v2/conversations/videos/meetings
        OAuth Scopes: conversations
        Permissions (ANY): video:video:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-videos-meetings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/videos/meetings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_videos_meeting(
        self,
        *,
        meeting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MeetingIdRecord:
        """Gets a record for a given meetingId

        GET /api/v2/conversations/videos/meetings/{meetingId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): video:video:access
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-videos-meetings--meetingId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/videos/meetings/{meetingId}',
            path_params={'meetingId': meeting_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_video_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation communication.

        GET /api/v2/conversations/videos/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-videos--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/videos/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_video_participant_communication_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        communication_id: str,
        body: _schemas.WrapupInput | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Apply wrap-up for this conversation communication

        POST /api/v2/conversations/videos/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-videos--conversationId--participants--participantId--communications--communicationId--wrapup
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/videos/{conversationId}/participants/{participantId}/communications/{communicationId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_video_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['ACTIVE', 'PAUSED', 'NONE']:
        """Update a conversation by setting its recording state

        PUT /api/v2/conversations/videos/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-videos--conversationId--recordingstate
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/videos/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Conversation:
        """Get conversation

        GET /api/v2/conversations/{conversationId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:communication:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversation(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update a conversation by disconnecting all of the participants

        DELETE /api/v2/conversations/{conversationId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_accessattributes(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationAccessAttributesResponse:
        """Get the access attributes on a conversation.

        GET /api/v2/conversations/{conversationId}/accessattributes
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:accessAttributes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--accessattributes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/accessattributes',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversation_accessattributes(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationAccessAttributesUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Set the access attributes on a conversation.

        PUT /api/v2/conversations/{conversationId}/accessattributes
        OAuth Scopes: conversations
        Permissions (ANY): conversation:accessAttributes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--accessattributes
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/accessattributes',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_assign(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationUser | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Attempts to manually assign a specified conversation to a specified user.  Ignores bullseye ring, PAR score, skills, and languages.

        POST /api/v2/conversations/{conversationId}/assign
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:assign, conversation:call:pull, conversation:callback:assign, conversation:callback:pull, conversation:email:assign, conversation:email:pull, conversation:message:assign, conversation:message:pull, conversation:webchat:assign, conversation:webchat:pull
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--assign
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/assign',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_barge(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Barge a conversation creating a barged in conference of connected participants.

        POST /api/v2/conversations/{conversationId}/barge
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:call:barge
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--barge
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/barge',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_cobrowse(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CobrowseWebMessagingSession:
        """Creates a cobrowse session. Requires "conversation:cobrowse:add" (for web messaging) or "conversation:cobrowsevoice:add" permission.

        POST /api/v2/conversations/{conversationId}/cobrowse
        OAuth Scopes: conversations
        Permissions (ANY): conversation:cobrowse:add, conversation:cobrowseVoice:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--cobrowse
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/cobrowse',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_communication_agentchecklists(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklistResponseList:
        """Get information of all checklists associated with a conversation.

        GET /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:agentchecklist:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--agentchecklists
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_communication_agentchecklists_finalize(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        body: _schemas.ChecklistFinalizePayload | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklistResponseList:
        """API invoked to finalize agent checklist evaluation.

        POST /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/finalize
        OAuth Scopes: conversations
        Permissions (ALL): conversation:agentchecklist:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--agentchecklists-finalize
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/finalize',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_communication_agentchecklist(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        agent_checklist_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklistResponse:
        """Get checklist info for a single checklist.

        GET /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:agentchecklist:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'agentChecklistId': agent_checklist_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_communication_agentchecklist(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        agent_checklist_id: str,
        body: _schemas.ChecklistActivationPayload | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklistResponse:
        """Agent Checklist activation API

        POST /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}
        OAuth Scopes: conversations
        Permissions (ALL): conversation:agentchecklist:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'agentChecklistId': agent_checklist_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_communication_agentchecklist_agentaction(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        agent_checklist_id: str,
        body: _schemas.AgentActionPayload | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentChecklistResponse:
        """API invoked to capture an agent action.

        POST /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/agentaction
        OAuth Scopes: conversations
        Permissions (ALL): conversation:agentchecklist:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId--agentaction
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/agentaction',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'agentChecklistId': agent_checklist_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_communication_agentchecklist_jobs(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        agent_checklist_id: str,
        body: _schemas.ChecklistInferenceJobPayload | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChecklistInferenceJobCreationResponse:
        """Create inference job

        POST /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/jobs
        OAuth Scopes: conversations
        Permissions (ALL): conversation:agentchecklist:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId--jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/jobs',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'agentChecklistId': agent_checklist_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_communication_agentchecklist_job(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        agent_checklist_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ChecklistInferenceJobResponse:
        """Get inference job status

        GET /api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/jobs/{jobId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:agentchecklist:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--agentchecklists--agentChecklistId--jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/agentchecklists/{agentChecklistId}/jobs/{jobId}',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'agentChecklistId': agent_checklist_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_communication_internalmessages(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InternalMessageDataEntityListing:
        """Get messages for communication

        GET /api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:internalMessaging:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--internalmessages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_communication_internalmessages(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        body: _schemas.InternalMessageRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InternalMessageData:
        """Send internal message

        POST /api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages
        OAuth Scopes: conversations
        Permissions (ANY): conversation:internalMessaging:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--communications--communicationId--internalmessages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_communication_internalmessage(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        message_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InternalMessageData:
        """Get message

        GET /api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages/{messageId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:internalMessaging:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--communications--communicationId--internalmessages--messageId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/communications/{communicationId}/internalmessages/{messageId}',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id, 'messageId': message_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_customattributes(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomAttributesListing:
        """Get a list of custom attributes for a conversation.

        GET /api/v2/conversations/{conversationId}/customattributes
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--customattributes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/customattributes',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversation_customattributes(
        self,
        *,
        conversation_id: str,
        body: _schemas.CustomAttributesUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomAttributesIdResponse:
        """Create or update a single custom attributes record. Updating replaces all data with the provided fields.

        PUT /api/v2/conversations/{conversationId}/customattributes
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--customattributes
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/customattributes',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversation_customattributes(
        self,
        *,
        conversation_id: str,
        body: _schemas.CustomAttributesPatchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update a single custom attributes record by amending the data with only the provided fields.

        PATCH /api/v2/conversations/{conversationId}/customattributes
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--customattributes
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/customattributes',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_conversation_customattributes_bulk(
        self,
        *,
        conversation_id: str,
        body: list[_schemas.CustomAttributesUpdateRequest] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomAttributesBulkUpdateResponseMap:
        """Create or update a list of custom attributes records. Updating replaces all data with the provided fields.

        PUT /api/v2/conversations/{conversationId}/customattributes/bulk
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--customattributes-bulk
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/customattributes/bulk',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversation_customattributes_bulk(
        self,
        *,
        conversation_id: str,
        body: list[_schemas.CustomAttributesPatchRequest] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomAttributesBulkUpdateResponseMap:
        """Update a list of custom attributes record by amending the data with only the provided fields.

        PATCH /api/v2/conversations/{conversationId}/customattributes/bulk
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--customattributes-bulk
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/customattributes/bulk',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_customattribute(
        self,
        *,
        conversation_id: str,
        attributes_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomAttributes:
        """Get custom attributes by id

        GET /api/v2/conversations/{conversationId}/customattributes/{attributesId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:customAttributes:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--customattributes--attributesId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/customattributes/{attributesId}',
            path_params={'conversationId': conversation_id, 'attributesId': attributes_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversation_customattribute(
        self,
        *,
        conversation_id: str,
        attributes_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a custom attributes record.

        DELETE /api/v2/conversations/{conversationId}/customattributes/{attributesId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:customAttributes:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--customattributes--attributesId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/{conversationId}/customattributes/{attributesId}',
            path_params={'conversationId': conversation_id, 'attributesId': attributes_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_disconnect(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Performs a full conversation teardown. Issues disconnect requests for any connected media. Applies a system wrap-up code to any participants that are pending wrap-up. This is not intended to be the normal way of ending interactions but is available in the event of problems with the application to allow a resynchronization of state across all components. It is recommended that users submit a support case if they are relying on this endpoint systematically as there is likely something that needs investigation.

        POST /api/v2/conversations/{conversationId}/disconnect
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:disconnect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--disconnect
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/disconnect',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversation_participant(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MediaParticipantRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update a participant.

        PATCH /api/v2/conversations/{conversationId}/participants/{participantId}
        OAuth Scopes: conversations
        Permissions (ANY): conversation:call:record, conversation:communication:disconnect, conversation:participant:wrapup
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--participants--participantId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversation_participant_attributes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.ParticipantAttributes | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the attributes on a conversation participant.

        PATCH /api/v2/conversations/{conversationId}/participants/{participantId}/attributes
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--participants--participantId--attributes
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/attributes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_participant_callbacks(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.CreateCallbackOnConversationCommand | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Create a new callback for the specified participant on the conversation.

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/callbacks
        OAuth Scopes: conversations
        Permissions (ALL): conversation:callback:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--callbacks
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/callbacks',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversation_participant_code(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        add_communication_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete a code used to add a communication to this participant

        DELETE /api/v2/conversations/{conversationId}/participants/{participantId}/codes/{addCommunicationCode}
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--participants--participantId--codes--addCommunicationCode-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/codes/{addCommunicationCode}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'addCommunicationCode': add_communication_code},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_participant_digits(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.Digits | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Sends DTMF to the participant

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/digits
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--digits
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/digits',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_conversation_participant_flaggedreason(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Set flagged reason on conversation participant to indicate bad conversation quality.

        PUT /api/v2/conversations/{conversationId}/participants/{participantId}/flaggedreason
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--participants--participantId--flaggedreason
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/flaggedreason',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversation_participant_flaggedreason(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove flagged reason from conversation participant.

        DELETE /api/v2/conversations/{conversationId}/participants/{participantId}/flaggedreason
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--participants--participantId--flaggedreason
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/flaggedreason',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_participant_internalmessages_users_communications(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.MessagingConferWithUserRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingConferResponse:
        """Setup internal message communication with user

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/internalmessages/users/communications
        OAuth Scopes: conversations
        Permissions (ANY): conversation:internalMessaging:setupWithUser
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--internalmessages-users-communications
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/internalmessages/users/communications',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_participant_replace(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant (Deprecated)

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/replace',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_participant_replace_agent(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferToAgentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified agent

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace/agent
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer, conversation:communication:blindTransferAgent
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace-agent
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/replace/agent',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_participant_replace_contact_external(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferToExternalContactRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the an external contact

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace/contact/external
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer, conversation:communication:blindTransferExternalContact
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace-contact-external
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/replace/contact/external',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_participant_replace_external(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferToExternalRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the an external contact (Deprecated)

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace/external
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer, conversation:communication:blindTransferExternal
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace-external
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/replace/external',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_participant_replace_queue(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferToQueueRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant with the specified queue

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/replace/queue
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer, conversation:communication:blindTransferQueue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--replace-queue
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/replace/queue',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_participant_secureivrsessions(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SecureSessionEntityListing:
        """Get a list of secure sessions for this participant.

        GET /api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--secureivrsessions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_participant_secureivrsessions(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.CreateSecureSession | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SecureSession:
        """Create secure IVR session. Only a participant in the conversation can invoke a secure IVR.

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--secureivrsessions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_participant_secureivrsession(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        secure_session_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SecureSession:
        """Fetch info on a secure session

        GET /api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions/{secureSessionId}
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--secureivrsessions--secureSessionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/secureivrsessions/{secureSessionId}',
            path_params={'conversationId': conversation_id, 'participantId': participant_id, 'secureSessionId': secure_session_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_participant_transfer(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        body: _schemas.TransferToAddressRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Replace this participant by another one using the address of the destination.

        POST /api/v2/conversations/{conversationId}/participants/{participantId}/transfer
        OAuth Scopes: conversations
        Permissions (ANY): conversation:communication:blindTransfer
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--participants--participantId--transfer
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/transfer',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_participant_wrapup(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AssignedWrapupCode:
        """Get the wrap-up for this conversation participant.

        GET /api/v2/conversations/{conversationId}/participants/{participantId}/wrapup
        OAuth Scopes: conversations, conversations:readonly
        Query params: provisional
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--wrapup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/wrapup',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_participant_wrapupcodes(
        self,
        *,
        conversation_id: str,
        participant_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.WrapupCode]:
        """Get list of wrapup codes for this conversation participant

        GET /api/v2/conversations/{conversationId}/participants/{participantId}/wrapupcodes
        OAuth Scopes: conversations, conversations:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--participants--participantId--wrapupcodes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/participants/{participantId}/wrapupcodes',
            path_params={'conversationId': conversation_id, 'participantId': participant_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversation_recordingstate(
        self,
        *,
        conversation_id: str,
        body: _schemas.SetRecordingState | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update a conversation by setting its recording state

        PATCH /api/v2/conversations/{conversationId}/recordingstate
        OAuth Scopes: conversations
        Permissions (ANY): conversation:recording:pauseOthers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--recordingstate
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/recordingstate',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_secureattributes(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationSecureAttributes:
        """Get the secure attributes on a conversation.

        GET /api/v2/conversations/{conversationId}/secureattributes
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:participant:attributesview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--secureattributes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/secureattributes',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversation_secureattributes(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationSecureAttributes | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Set the secure attributes on a conversation.

        PUT /api/v2/conversations/{conversationId}/secureattributes
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:attributesedit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--secureattributes
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/secureattributes',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversation_secureattributes(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationSecureAttributes | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Update the secure attributes on a conversation.

        PATCH /api/v2/conversations/{conversationId}/secureattributes
        OAuth Scopes: conversations
        Permissions (ANY): conversation:participant:attributesedit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--secureattributes
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/secureattributes',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_suggestions(
        self,
        *,
        conversation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SuggestionListing:
        """Get all suggestions for a conversation.

        GET /api/v2/conversations/{conversationId}/suggestions
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:suggestion:view
        Query params: before, after, pageSize, type, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--suggestions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/suggestions',
            path_params={'conversationId': conversation_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_suggestions_feedback(
        self,
        *,
        conversation_id: str,
        body: _schemas.Feedback | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Suggestion feedback.

        POST /api/v2/conversations/{conversationId}/suggestions/feedback
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ANY): conversation:suggestionFeedback:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--suggestions-feedback
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/suggestions/feedback',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_suggestion(
        self,
        *,
        conversation_id: str,
        suggestion_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Suggestion:
        """Get Suggestion.

        GET /api/v2/conversations/{conversationId}/suggestions/{suggestionId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:suggestion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--suggestions--suggestionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/suggestions/{suggestionId}',
            path_params={'conversationId': conversation_id, 'suggestionId': suggestion_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversation_suggestion(
        self,
        *,
        conversation_id: str,
        suggestion_id: str,
        body: _schemas.SuggestionPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Suggestion:
        """Update a suggestion.

        PATCH /api/v2/conversations/{conversationId}/suggestions/{suggestionId}
        OAuth Scopes: conversations
        Permissions (ALL): conversation:suggestion:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--suggestions--suggestionId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/suggestions/{suggestionId}',
            path_params={'conversationId': conversation_id, 'suggestionId': suggestion_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_suggestion_engagement(
        self,
        *,
        conversation_id: str,
        suggestion_id: str,
        body: _schemas.SuggestionEngagement | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SuggestionEngagement:
        """Save an engagement on the suggestion.

        POST /api/v2/conversations/{conversationId}/suggestions/{suggestionId}/engagement
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:suggestionEngagement:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--suggestions--suggestionId--engagement
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/suggestions/{suggestionId}/engagement',
            path_params={'conversationId': conversation_id, 'suggestionId': suggestion_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_summaries(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationSummariesGetResponse:
        """Get the summaries of the conversation.

        GET /api/v2/conversations/{conversationId}/summaries
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:summary:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--summaries
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/summaries',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_summary(
        self,
        *,
        conversation_id: str,
        summary_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationSummary:
        """Get a single conversation summary by ID.

        GET /api/v2/conversations/{conversationId}/summaries/{summaryId}
        OAuth Scopes: conversations, conversations:readonly
        Permissions (ALL): conversation:summary:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--summaries--summaryId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/summaries/{summaryId}',
            path_params={'conversationId': conversation_id, 'summaryId': summary_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversation_summary_engagements(
        self,
        *,
        conversation_id: str,
        summary_id: str,
        body: _schemas.EngagementRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update agent's engagement for the summary.

        PATCH /api/v2/conversations/{conversationId}/summaries/{summaryId}/engagements
        OAuth Scopes: conversations
        Permissions (ALL): conversation:summaryEngagement:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--summaries--summaryId--engagements
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/summaries/{summaryId}/engagements',
            path_params={'conversationId': conversation_id, 'summaryId': summary_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_summary_feedback(
        self,
        *,
        conversation_id: str,
        summary_id: str,
        body: _schemas.FeedbackAddRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Submit feedback for the summary.

        POST /api/v2/conversations/{conversationId}/summaries/{summaryId}/feedback
        OAuth Scopes: conversations
        Permissions (ALL): conversation:summaryFeedback:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--summaries--summaryId--feedback
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/summaries/{summaryId}/feedback',
            path_params={'conversationId': conversation_id, 'summaryId': summary_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversation_summary_feedback(
        self,
        *,
        conversation_id: str,
        summary_id: str,
        body: _schemas.FeedbackUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the feedback for the summary.

        PATCH /api/v2/conversations/{conversationId}/summaries/{summaryId}/feedback
        OAuth Scopes: conversations
        Permissions (ALL): conversation:summaryFeedback:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--summaries--summaryId--feedback
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/summaries/{summaryId}/feedback',
            path_params={'conversationId': conversation_id, 'summaryId': summary_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_conversation_tags(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationTagsUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Update the tags on a conversation.

        PUT /api/v2/conversations/{conversationId}/tags
        OAuth Scopes: conversations
        Permissions (ANY): conversation:externalTag:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--tags
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/tags',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_conversation_utilizationlabel(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationUtilizationLabelUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Update the utilization label on a conversation. When there is no value provided, the system default label is applied

        PATCH /api/v2/conversations/{conversationId}/utilizationlabel
        OAuth Scopes: conversations
        Permissions (ANY): conversation:utilizationLabel:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-conversations--conversationId--utilizationlabel
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/conversations/{conversationId}/utilizationlabel',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['ConversationsApi', 'AsyncConversationsApi']
