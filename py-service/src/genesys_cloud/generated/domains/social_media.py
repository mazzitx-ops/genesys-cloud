"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Social Media (social-media) — 49 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class SocialMediaApi:
    """Synchronous Social Media API (49 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_socialmedia_analytics_aggregates_jobs(
        self,
        *,
        body: _schemas.SocialMediaAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for social media aggregates asynchronously

        POST /api/v2/socialmedia/analytics/aggregates/jobs
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:postAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-analytics-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/socialmedia/analytics/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_analytics_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for social media aggregates

        GET /api/v2/socialmedia/analytics/aggregates/jobs/{jobId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:postAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-analytics-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/analytics/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_analytics_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialMediaAsyncAggregateQueryResponse:
        """Fetch a page of results for an async social media query

        GET /api/v2/socialmedia/analytics/aggregates/jobs/{jobId}/results
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:postAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-analytics-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/analytics/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_socialmedia_analytics_messages_jobs(
        self,
        *,
        body: _schemas.SocialMediaAsyncDetailQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for social media messages asynchronously

        POST /api/v2/socialmedia/analytics/messages/jobs
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:postDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-analytics-messages-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/socialmedia/analytics/messages/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_analytics_messages_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for social media messages job

        GET /api/v2/socialmedia/analytics/messages/jobs/{jobId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:postDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-analytics-messages-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/analytics/messages/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_analytics_messages_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialMediaAsyncDetailQueryResponse:
        """Fetch a page of results for an async social media messages query

        GET /api/v2/socialmedia/analytics/messages/jobs/{jobId}/results
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:postDetail:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-analytics-messages-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/analytics/messages/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_escalationrules(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialEscalationResponseEntityListing:
        """Retrieve all escalation rules for a division.

        GET /api/v2/socialmedia/escalationrules
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:escalationRules:view
        Query params: pageNumber, pageSize, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-escalationrules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/escalationrules',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_socialmedia_escalationrules(
        self,
        *,
        body: _schemas.EscalationRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EscalationRuleResponse:
        """Create an escalation rule.

        POST /api/v2/socialmedia/escalationrules
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:escalationRules:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-escalationrules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/socialmedia/escalationrules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_escalationrule(
        self,
        *,
        escalation_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EscalationRuleResponse:
        """Get a single escalation rule.

        GET /api/v2/socialmedia/escalationrules/{escalationRuleId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:escalationRules:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-escalationrules--escalationRuleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/escalationrules/{escalationRuleId}',
            path_params={'escalationRuleId': escalation_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_socialmedia_escalationrule(
        self,
        *,
        escalation_rule_id: str,
        body: _schemas.EscalationRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EscalationRuleResponse:
        """Update the escalation rule.

        PUT /api/v2/socialmedia/escalationrules/{escalationRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:escalationRules:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-escalationrules--escalationRuleId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/socialmedia/escalationrules/{escalationRuleId}',
            path_params={'escalationRuleId': escalation_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_socialmedia_escalationrule(
        self,
        *,
        escalation_rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an escalation rule.

        DELETE /api/v2/socialmedia/escalationrules/{escalationRuleId}
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:escalationRules:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-escalationrules--escalationRuleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/socialmedia/escalationrules/{escalationRuleId}',
            path_params={'escalationRuleId': escalation_rule_id},
            headers=headers,
            timeout=timeout,
        )

    def post_socialmedia_escalations_messages(
        self,
        *,
        body: _schemas.ManualEscalationRequest | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManualEscalationResponse:
        """Escalate message to a conversation manually

        POST /api/v2/socialmedia/escalations/messages
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:message:escalate
        Query params: divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-escalations-messages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/socialmedia/escalations/messages',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialTopicWithDataIngestionRuleMetadataResponseEntityListing:
        """Retrieve all social topics.

        GET /api/v2/socialmedia/topics
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:topic:view
        Query params: pageNumber, pageSize, divisionIds, includeDeleted, name, ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics',
            query=query,
            query_collection_formats={'divisionIds': 'multi', 'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_socialmedia_topics(
        self,
        *,
        body: _schemas.SocialTopicRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialTopicResponse:
        """Create a social topic.

        POST /api/v2/socialmedia/topics
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:topic:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics
        """
        return self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic(
        self,
        *,
        topic_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialTopicWithDataIngestionRuleMetadataResponse:
        """Get a single social topic.

        GET /api/v2/socialmedia/topics/{topicId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:topic:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}',
            path_params={'topicId': topic_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_socialmedia_topic(
        self,
        *,
        topic_id: str,
        body: _schemas.SocialTopicPatchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialTopicResponse:
        """Update a social topic.

        PATCH /api/v2/socialmedia/topics/{topicId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:topic:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/socialmedia/topics/{topicId}',
            path_params={'topicId': topic_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_socialmedia_topic(
        self,
        *,
        topic_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a social topic.

        DELETE /api/v2/socialmedia/topics/{topicId}
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:topic:delete
        Query params: hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/socialmedia/topics/{topicId}',
            path_params={'topicId': topic_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules(
        self,
        *,
        topic_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GenericDataIngestionRuleResponseEntityListing:
        """Retrieve all social topic data ingestion rules with pagination.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:topic:view
        Query params: pageNumber, pageSize, includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules',
            path_params={'topicId': topic_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_socialmedia_topic_dataingestionrules_facebook(
        self,
        *,
        topic_id: str,
        body: _schemas.FacebookDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookDataIngestionRuleResponse:
        """Create an Facebook data ingestion rule.

        POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:facebookDataIngestionRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook
        """
        return self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook',
            path_params={'topicId': topic_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules_facebook_facebook_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        facebook_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookDataIngestionRuleResponse:
        """Get a single Facebook data ingestion rule.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:facebookDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}',
            path_params={'topicId': topic_id, 'facebookIngestionRuleId': facebook_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_socialmedia_topic_dataingestionrules_facebook_facebook_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        facebook_ingestion_rule_id: str,
        body: _schemas.FacebookDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookDataIngestionRuleResponse:
        """Update the Facebook data ingestion rule.

        PUT /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:facebookDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}',
            path_params={'topicId': topic_id, 'facebookIngestionRuleId': facebook_ingestion_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_socialmedia_topic_dataingestionrules_facebook_facebook_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        facebook_ingestion_rule_id: str,
        body: _schemas.DataIngestionRuleStatusPatchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookDataIngestionRuleResponse:
        """Update the status of a Facebook data ingestion rule.

        PATCH /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:facebookDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}',
            path_params={'topicId': topic_id, 'facebookIngestionRuleId': facebook_ingestion_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_socialmedia_topic_dataingestionrules_facebook_facebook_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        facebook_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Facebook data ingestion rule.

        DELETE /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:facebookDataIngestionRule:delete
        Query params: hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}',
            path_params={'topicId': topic_id, 'facebookIngestionRuleId': facebook_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules_facebook_facebook_ingestion_rule_id_versions(
        self,
        *,
        topic_id: str,
        facebook_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookDataIngestionRuleVersionResponseEntityListing:
        """Get the Facebook data ingestion rule versions.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}/versions
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:facebookDataIngestionRule:view
        Query params: pageNumber, pageSize, includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}/versions',
            path_params={'topicId': topic_id, 'facebookIngestionRuleId': facebook_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules_facebook_facebook_ingestion_rule_id_version(
        self,
        *,
        topic_id: str,
        facebook_ingestion_rule_id: str,
        data_ingestion_rule_version: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookDataIngestionRuleVersionResponse:
        """Get a single Facebook data ingestion rule version.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}/versions/{dataIngestionRuleVersion}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:facebookDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId--versions--dataIngestionRuleVersion-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}/versions/{dataIngestionRuleVersion}',
            path_params={'topicId': topic_id, 'facebookIngestionRuleId': facebook_ingestion_rule_id, 'dataIngestionRuleVersion': data_ingestion_rule_version},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_socialmedia_topic_dataingestionrules_instagram(
        self,
        *,
        topic_id: str,
        body: _schemas.InstagramDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramDataIngestionRuleResponse:
        """Create an Instagram data ingestion rule.

        POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:instagramDataIngestionRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram
        """
        return self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram',
            path_params={'topicId': topic_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules_instagram_instagram_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        instagram_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramDataIngestionRuleResponse:
        """Get a single Instagram data ingestion rule.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:instagramDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}',
            path_params={'topicId': topic_id, 'instagramIngestionRuleId': instagram_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_socialmedia_topic_dataingestionrules_instagram_instagram_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        instagram_ingestion_rule_id: str,
        body: _schemas.InstagramDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramDataIngestionRuleResponse:
        """Update the Instagram data ingestion rule.

        PUT /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:instagramDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}',
            path_params={'topicId': topic_id, 'instagramIngestionRuleId': instagram_ingestion_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_socialmedia_topic_dataingestionrules_instagram_instagram_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        instagram_ingestion_rule_id: str,
        body: _schemas.DataIngestionRuleStatusPatchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramDataIngestionRuleResponse:
        """Update the status of a Instagram data ingestion rule.

        PATCH /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:instagramDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}',
            path_params={'topicId': topic_id, 'instagramIngestionRuleId': instagram_ingestion_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_socialmedia_topic_dataingestionrules_instagram_instagram_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        instagram_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Instagram data ingestion rule.

        DELETE /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:instagramDataIngestionRule:delete
        Query params: hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}',
            path_params={'topicId': topic_id, 'instagramIngestionRuleId': instagram_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules_instagram_instagram_ingestion_rule_id_versions(
        self,
        *,
        topic_id: str,
        instagram_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramDataIngestionRuleVersionResponseEntityListing:
        """Get the Instagram data ingestion rule versions.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}/versions
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:instagramDataIngestionRule:view
        Query params: pageNumber, pageSize, includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}/versions',
            path_params={'topicId': topic_id, 'instagramIngestionRuleId': instagram_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules_instagram_instagram_ingestion_rule_id_version(
        self,
        *,
        topic_id: str,
        instagram_ingestion_rule_id: str,
        data_ingestion_rule_version: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramDataIngestionRuleVersionResponse:
        """Get a single Instagram data ingestion rule version.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}/versions/{dataIngestionRuleVersion}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:instagramDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId--versions--dataIngestionRuleVersion-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}/versions/{dataIngestionRuleVersion}',
            path_params={'topicId': topic_id, 'instagramIngestionRuleId': instagram_ingestion_rule_id, 'dataIngestionRuleVersion': data_ingestion_rule_version},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_socialmedia_topic_dataingestionrules_open(
        self,
        *,
        topic_id: str,
        body: _schemas.OpenDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenDataIngestionRuleResponse:
        """Create an open data ingestion rule.

        POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:openDataIngestionRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-open
        """
        return self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open',
            path_params={'topicId': topic_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules_open_open_id(
        self,
        *,
        topic_id: str,
        open_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenDataIngestionRuleResponse:
        """Get a single open data ingestion rule.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:openDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}',
            path_params={'topicId': topic_id, 'openId': open_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_socialmedia_topic_dataingestionrules_open_open_id(
        self,
        *,
        topic_id: str,
        open_id: str,
        body: _schemas.OpenDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenDataIngestionRuleResponse:
        """Update the open data ingestion rule.

        PUT /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:openDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}',
            path_params={'topicId': topic_id, 'openId': open_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_socialmedia_topic_dataingestionrules_open_open_id(
        self,
        *,
        topic_id: str,
        open_id: str,
        body: _schemas.DataIngestionRuleStatusPatchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenDataIngestionRuleResponse:
        """Update the status of a open data ingestion rule.

        PATCH /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:openDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}',
            path_params={'topicId': topic_id, 'openId': open_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_socialmedia_topic_dataingestionrules_open_open_id(
        self,
        *,
        topic_id: str,
        open_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a open data ingestion rule.

        DELETE /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:openDataIngestionRule:delete
        Query params: hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}',
            path_params={'topicId': topic_id, 'openId': open_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules_open_open_id_versions(
        self,
        *,
        topic_id: str,
        open_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenDataIngestionRuleVersionResponseEntityListing:
        """Get the Open data ingestion rule versions.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}/versions
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:openDataIngestionRule:view
        Query params: pageNumber, pageSize, includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}/versions',
            path_params={'topicId': topic_id, 'openId': open_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules_open_open_id_version(
        self,
        *,
        topic_id: str,
        open_id: str,
        data_ingestion_rule_version: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenDataIngestionRuleVersionResponse:
        """Get a single Open data ingestion rule version.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}/versions/{dataIngestionRuleVersion}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:openDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId--versions--dataIngestionRuleVersion-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}/versions/{dataIngestionRuleVersion}',
            path_params={'topicId': topic_id, 'openId': open_id, 'dataIngestionRuleVersion': data_ingestion_rule_version},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_socialmedia_topic_dataingestionrules_open_rule_id_messages_bulk(
        self,
        *,
        topic_id: str,
        rule_id: str,
        body: list[_schemas.OpenSocialMediaNormalizedMessage] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenSocialNormalizedMessageEntityListing:
        """Ingest a list of Open Social Messages

        POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{ruleId}/messages/bulk
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:message:receive
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-open--ruleId--messages-bulk
        """
        return self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{ruleId}/messages/bulk',
            path_params={'topicId': topic_id, 'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_socialmedia_topic_dataingestionrules_open_rule_id_reactions_bulk(
        self,
        *,
        topic_id: str,
        rule_id: str,
        body: _schemas.OpenSocialMediaReactionsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenSocialReactionsNormalizedEventEntityListing:
        """Ingest a list of Open Social Reactions

        POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{ruleId}/reactions/bulk
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:reaction:receive
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-open--ruleId--reactions-bulk
        """
        return self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{ruleId}/reactions/bulk',
            path_params={'topicId': topic_id, 'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_socialmedia_topic_dataingestionrules_twitter(
        self,
        *,
        topic_id: str,
        body: _schemas.TwitterDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataIngestionRuleResponse:
        """Create an twitter data ingestion rule.

        POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:twitterDataIngestionRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter
        """
        return self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter',
            path_params={'topicId': topic_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules_twitter_twitter_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        twitter_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataIngestionRuleResponse:
        """Get a single X (formally Twitter) data ingestion rule.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:twitterDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}',
            path_params={'topicId': topic_id, 'twitterIngestionRuleId': twitter_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_socialmedia_topic_dataingestionrules_twitter_twitter_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        twitter_ingestion_rule_id: str,
        body: _schemas.TwitterDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataIngestionRuleResponse:
        """Update the X (formally Twitter) data ingestion rule.

        PUT /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:twitterDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}',
            path_params={'topicId': topic_id, 'twitterIngestionRuleId': twitter_ingestion_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_socialmedia_topic_dataingestionrules_twitter_twitter_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        twitter_ingestion_rule_id: str,
        body: _schemas.DataIngestionRuleStatusPatchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataIngestionRuleResponse:
        """Update the status of a X (formally Twitter) data ingestion rule.

        PATCH /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:twitterDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}',
            path_params={'topicId': topic_id, 'twitterIngestionRuleId': twitter_ingestion_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_socialmedia_topic_dataingestionrules_twitter_twitter_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        twitter_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a X (formally Twitter) data ingestion rule.

        DELETE /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:twitterDataIngestionRule:delete
        Query params: hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}',
            path_params={'topicId': topic_id, 'twitterIngestionRuleId': twitter_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules_twitter_twitter_ingestion_rule_id_versions(
        self,
        *,
        topic_id: str,
        twitter_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataIngestionRuleVersionResponseEntityListing:
        """Get the Open data ingestion rule versions.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}/versions
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:twitterDataIngestionRule:view
        Query params: pageNumber, pageSize, includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}/versions',
            path_params={'topicId': topic_id, 'twitterIngestionRuleId': twitter_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_socialmedia_topic_dataingestionrules_twitter_twitter_ingestion_rule_id_version(
        self,
        *,
        topic_id: str,
        twitter_ingestion_rule_id: str,
        data_ingestion_rule_version: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataIngestionRuleVersionResponse:
        """Get a single X (formally Twitter) data ingestion rule version.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}/versions/{dataIngestionRuleVersion}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:twitterDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId--versions--dataIngestionRuleVersion-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}/versions/{dataIngestionRuleVersion}',
            path_params={'topicId': topic_id, 'twitterIngestionRuleId': twitter_ingestion_rule_id, 'dataIngestionRuleVersion': data_ingestion_rule_version},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_socialmedia_twitter_historical_tweets(
        self,
        *,
        body: _schemas.TwitterDataHistoricalTweetRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataHistoricalTweetResponse:
        """Retrieves historical tweet count for search terms, optional countries list and the current limit and usage for the organization.

        POST /api/v2/socialmedia/twitter/historical/tweets
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:twitterDataIngestionRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-twitter-historical-tweets
        """
        return self._http.request(
            method='POST',
            path='/api/v2/socialmedia/twitter/historical/tweets',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncSocialMediaApi:
    """Asynchronous Social Media API (49 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_socialmedia_analytics_aggregates_jobs(
        self,
        *,
        body: _schemas.SocialMediaAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for social media aggregates asynchronously

        POST /api/v2/socialmedia/analytics/aggregates/jobs
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:postAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-analytics-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/socialmedia/analytics/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_analytics_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for social media aggregates

        GET /api/v2/socialmedia/analytics/aggregates/jobs/{jobId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:postAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-analytics-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/analytics/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_analytics_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialMediaAsyncAggregateQueryResponse:
        """Fetch a page of results for an async social media query

        GET /api/v2/socialmedia/analytics/aggregates/jobs/{jobId}/results
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:postAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-analytics-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/analytics/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_socialmedia_analytics_messages_jobs(
        self,
        *,
        body: _schemas.SocialMediaAsyncDetailQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for social media messages asynchronously

        POST /api/v2/socialmedia/analytics/messages/jobs
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:postDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-analytics-messages-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/socialmedia/analytics/messages/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_analytics_messages_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for social media messages job

        GET /api/v2/socialmedia/analytics/messages/jobs/{jobId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:postDetail:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-analytics-messages-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/analytics/messages/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_analytics_messages_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialMediaAsyncDetailQueryResponse:
        """Fetch a page of results for an async social media messages query

        GET /api/v2/socialmedia/analytics/messages/jobs/{jobId}/results
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:postDetail:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-analytics-messages-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/analytics/messages/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_escalationrules(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialEscalationResponseEntityListing:
        """Retrieve all escalation rules for a division.

        GET /api/v2/socialmedia/escalationrules
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:escalationRules:view
        Query params: pageNumber, pageSize, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-escalationrules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/escalationrules',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_socialmedia_escalationrules(
        self,
        *,
        body: _schemas.EscalationRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EscalationRuleResponse:
        """Create an escalation rule.

        POST /api/v2/socialmedia/escalationrules
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:escalationRules:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-escalationrules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/socialmedia/escalationrules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_escalationrule(
        self,
        *,
        escalation_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EscalationRuleResponse:
        """Get a single escalation rule.

        GET /api/v2/socialmedia/escalationrules/{escalationRuleId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:escalationRules:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-escalationrules--escalationRuleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/escalationrules/{escalationRuleId}',
            path_params={'escalationRuleId': escalation_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_socialmedia_escalationrule(
        self,
        *,
        escalation_rule_id: str,
        body: _schemas.EscalationRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EscalationRuleResponse:
        """Update the escalation rule.

        PUT /api/v2/socialmedia/escalationrules/{escalationRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:escalationRules:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-escalationrules--escalationRuleId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/socialmedia/escalationrules/{escalationRuleId}',
            path_params={'escalationRuleId': escalation_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_socialmedia_escalationrule(
        self,
        *,
        escalation_rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an escalation rule.

        DELETE /api/v2/socialmedia/escalationrules/{escalationRuleId}
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:escalationRules:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-escalationrules--escalationRuleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/socialmedia/escalationrules/{escalationRuleId}',
            path_params={'escalationRuleId': escalation_rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_socialmedia_escalations_messages(
        self,
        *,
        body: _schemas.ManualEscalationRequest | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManualEscalationResponse:
        """Escalate message to a conversation manually

        POST /api/v2/socialmedia/escalations/messages
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:message:escalate
        Query params: divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-escalations-messages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/socialmedia/escalations/messages',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialTopicWithDataIngestionRuleMetadataResponseEntityListing:
        """Retrieve all social topics.

        GET /api/v2/socialmedia/topics
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:topic:view
        Query params: pageNumber, pageSize, divisionIds, includeDeleted, name, ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics',
            query=query,
            query_collection_formats={'divisionIds': 'multi', 'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_socialmedia_topics(
        self,
        *,
        body: _schemas.SocialTopicRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialTopicResponse:
        """Create a social topic.

        POST /api/v2/socialmedia/topics
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:topic:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic(
        self,
        *,
        topic_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialTopicWithDataIngestionRuleMetadataResponse:
        """Get a single social topic.

        GET /api/v2/socialmedia/topics/{topicId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:topic:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}',
            path_params={'topicId': topic_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_socialmedia_topic(
        self,
        *,
        topic_id: str,
        body: _schemas.SocialTopicPatchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SocialTopicResponse:
        """Update a social topic.

        PATCH /api/v2/socialmedia/topics/{topicId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:topic:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/socialmedia/topics/{topicId}',
            path_params={'topicId': topic_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_socialmedia_topic(
        self,
        *,
        topic_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a social topic.

        DELETE /api/v2/socialmedia/topics/{topicId}
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:topic:delete
        Query params: hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/socialmedia/topics/{topicId}',
            path_params={'topicId': topic_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules(
        self,
        *,
        topic_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GenericDataIngestionRuleResponseEntityListing:
        """Retrieve all social topic data ingestion rules with pagination.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ANY): socialmedia:topic:view
        Query params: pageNumber, pageSize, includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules',
            path_params={'topicId': topic_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_socialmedia_topic_dataingestionrules_facebook(
        self,
        *,
        topic_id: str,
        body: _schemas.FacebookDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookDataIngestionRuleResponse:
        """Create an Facebook data ingestion rule.

        POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:facebookDataIngestionRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook',
            path_params={'topicId': topic_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules_facebook_facebook_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        facebook_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookDataIngestionRuleResponse:
        """Get a single Facebook data ingestion rule.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:facebookDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}',
            path_params={'topicId': topic_id, 'facebookIngestionRuleId': facebook_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_socialmedia_topic_dataingestionrules_facebook_facebook_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        facebook_ingestion_rule_id: str,
        body: _schemas.FacebookDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookDataIngestionRuleResponse:
        """Update the Facebook data ingestion rule.

        PUT /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:facebookDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}',
            path_params={'topicId': topic_id, 'facebookIngestionRuleId': facebook_ingestion_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_socialmedia_topic_dataingestionrules_facebook_facebook_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        facebook_ingestion_rule_id: str,
        body: _schemas.DataIngestionRuleStatusPatchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookDataIngestionRuleResponse:
        """Update the status of a Facebook data ingestion rule.

        PATCH /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:facebookDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}',
            path_params={'topicId': topic_id, 'facebookIngestionRuleId': facebook_ingestion_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_socialmedia_topic_dataingestionrules_facebook_facebook_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        facebook_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Facebook data ingestion rule.

        DELETE /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:facebookDataIngestionRule:delete
        Query params: hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}',
            path_params={'topicId': topic_id, 'facebookIngestionRuleId': facebook_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules_facebook_facebook_ingestion_rule_id_versions(
        self,
        *,
        topic_id: str,
        facebook_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookDataIngestionRuleVersionResponseEntityListing:
        """Get the Facebook data ingestion rule versions.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}/versions
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:facebookDataIngestionRule:view
        Query params: pageNumber, pageSize, includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}/versions',
            path_params={'topicId': topic_id, 'facebookIngestionRuleId': facebook_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules_facebook_facebook_ingestion_rule_id_version(
        self,
        *,
        topic_id: str,
        facebook_ingestion_rule_id: str,
        data_ingestion_rule_version: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FacebookDataIngestionRuleVersionResponse:
        """Get a single Facebook data ingestion rule version.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}/versions/{dataIngestionRuleVersion}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:facebookDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-facebook--facebookIngestionRuleId--versions--dataIngestionRuleVersion-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/facebook/{facebookIngestionRuleId}/versions/{dataIngestionRuleVersion}',
            path_params={'topicId': topic_id, 'facebookIngestionRuleId': facebook_ingestion_rule_id, 'dataIngestionRuleVersion': data_ingestion_rule_version},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_socialmedia_topic_dataingestionrules_instagram(
        self,
        *,
        topic_id: str,
        body: _schemas.InstagramDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramDataIngestionRuleResponse:
        """Create an Instagram data ingestion rule.

        POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:instagramDataIngestionRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram',
            path_params={'topicId': topic_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules_instagram_instagram_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        instagram_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramDataIngestionRuleResponse:
        """Get a single Instagram data ingestion rule.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:instagramDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}',
            path_params={'topicId': topic_id, 'instagramIngestionRuleId': instagram_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_socialmedia_topic_dataingestionrules_instagram_instagram_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        instagram_ingestion_rule_id: str,
        body: _schemas.InstagramDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramDataIngestionRuleResponse:
        """Update the Instagram data ingestion rule.

        PUT /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:instagramDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}',
            path_params={'topicId': topic_id, 'instagramIngestionRuleId': instagram_ingestion_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_socialmedia_topic_dataingestionrules_instagram_instagram_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        instagram_ingestion_rule_id: str,
        body: _schemas.DataIngestionRuleStatusPatchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramDataIngestionRuleResponse:
        """Update the status of a Instagram data ingestion rule.

        PATCH /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:instagramDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}',
            path_params={'topicId': topic_id, 'instagramIngestionRuleId': instagram_ingestion_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_socialmedia_topic_dataingestionrules_instagram_instagram_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        instagram_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Instagram data ingestion rule.

        DELETE /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:instagramDataIngestionRule:delete
        Query params: hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}',
            path_params={'topicId': topic_id, 'instagramIngestionRuleId': instagram_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules_instagram_instagram_ingestion_rule_id_versions(
        self,
        *,
        topic_id: str,
        instagram_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramDataIngestionRuleVersionResponseEntityListing:
        """Get the Instagram data ingestion rule versions.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}/versions
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:instagramDataIngestionRule:view
        Query params: pageNumber, pageSize, includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}/versions',
            path_params={'topicId': topic_id, 'instagramIngestionRuleId': instagram_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules_instagram_instagram_ingestion_rule_id_version(
        self,
        *,
        topic_id: str,
        instagram_ingestion_rule_id: str,
        data_ingestion_rule_version: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.InstagramDataIngestionRuleVersionResponse:
        """Get a single Instagram data ingestion rule version.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}/versions/{dataIngestionRuleVersion}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:instagramDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-instagram--instagramIngestionRuleId--versions--dataIngestionRuleVersion-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/instagram/{instagramIngestionRuleId}/versions/{dataIngestionRuleVersion}',
            path_params={'topicId': topic_id, 'instagramIngestionRuleId': instagram_ingestion_rule_id, 'dataIngestionRuleVersion': data_ingestion_rule_version},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_socialmedia_topic_dataingestionrules_open(
        self,
        *,
        topic_id: str,
        body: _schemas.OpenDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenDataIngestionRuleResponse:
        """Create an open data ingestion rule.

        POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:openDataIngestionRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-open
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open',
            path_params={'topicId': topic_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules_open_open_id(
        self,
        *,
        topic_id: str,
        open_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenDataIngestionRuleResponse:
        """Get a single open data ingestion rule.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:openDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}',
            path_params={'topicId': topic_id, 'openId': open_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_socialmedia_topic_dataingestionrules_open_open_id(
        self,
        *,
        topic_id: str,
        open_id: str,
        body: _schemas.OpenDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenDataIngestionRuleResponse:
        """Update the open data ingestion rule.

        PUT /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:openDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}',
            path_params={'topicId': topic_id, 'openId': open_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_socialmedia_topic_dataingestionrules_open_open_id(
        self,
        *,
        topic_id: str,
        open_id: str,
        body: _schemas.DataIngestionRuleStatusPatchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenDataIngestionRuleResponse:
        """Update the status of a open data ingestion rule.

        PATCH /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:openDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}',
            path_params={'topicId': topic_id, 'openId': open_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_socialmedia_topic_dataingestionrules_open_open_id(
        self,
        *,
        topic_id: str,
        open_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a open data ingestion rule.

        DELETE /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:openDataIngestionRule:delete
        Query params: hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}',
            path_params={'topicId': topic_id, 'openId': open_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules_open_open_id_versions(
        self,
        *,
        topic_id: str,
        open_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenDataIngestionRuleVersionResponseEntityListing:
        """Get the Open data ingestion rule versions.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}/versions
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:openDataIngestionRule:view
        Query params: pageNumber, pageSize, includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}/versions',
            path_params={'topicId': topic_id, 'openId': open_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules_open_open_id_version(
        self,
        *,
        topic_id: str,
        open_id: str,
        data_ingestion_rule_version: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenDataIngestionRuleVersionResponse:
        """Get a single Open data ingestion rule version.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}/versions/{dataIngestionRuleVersion}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:openDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-open--openId--versions--dataIngestionRuleVersion-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{openId}/versions/{dataIngestionRuleVersion}',
            path_params={'topicId': topic_id, 'openId': open_id, 'dataIngestionRuleVersion': data_ingestion_rule_version},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_socialmedia_topic_dataingestionrules_open_rule_id_messages_bulk(
        self,
        *,
        topic_id: str,
        rule_id: str,
        body: list[_schemas.OpenSocialMediaNormalizedMessage] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenSocialNormalizedMessageEntityListing:
        """Ingest a list of Open Social Messages

        POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{ruleId}/messages/bulk
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:message:receive
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-open--ruleId--messages-bulk
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{ruleId}/messages/bulk',
            path_params={'topicId': topic_id, 'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_socialmedia_topic_dataingestionrules_open_rule_id_reactions_bulk(
        self,
        *,
        topic_id: str,
        rule_id: str,
        body: _schemas.OpenSocialMediaReactionsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OpenSocialReactionsNormalizedEventEntityListing:
        """Ingest a list of Open Social Reactions

        POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{ruleId}/reactions/bulk
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:reaction:receive
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-open--ruleId--reactions-bulk
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/open/{ruleId}/reactions/bulk',
            path_params={'topicId': topic_id, 'ruleId': rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_socialmedia_topic_dataingestionrules_twitter(
        self,
        *,
        topic_id: str,
        body: _schemas.TwitterDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataIngestionRuleResponse:
        """Create an twitter data ingestion rule.

        POST /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:twitterDataIngestionRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter',
            path_params={'topicId': topic_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules_twitter_twitter_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        twitter_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataIngestionRuleResponse:
        """Get a single X (formally Twitter) data ingestion rule.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:twitterDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}',
            path_params={'topicId': topic_id, 'twitterIngestionRuleId': twitter_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_socialmedia_topic_dataingestionrules_twitter_twitter_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        twitter_ingestion_rule_id: str,
        body: _schemas.TwitterDataIngestionRuleRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataIngestionRuleResponse:
        """Update the X (formally Twitter) data ingestion rule.

        PUT /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:twitterDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}',
            path_params={'topicId': topic_id, 'twitterIngestionRuleId': twitter_ingestion_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_socialmedia_topic_dataingestionrules_twitter_twitter_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        twitter_ingestion_rule_id: str,
        body: _schemas.DataIngestionRuleStatusPatchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataIngestionRuleResponse:
        """Update the status of a X (formally Twitter) data ingestion rule.

        PATCH /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ALL): socialmedia:twitterDataIngestionRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}',
            path_params={'topicId': topic_id, 'twitterIngestionRuleId': twitter_ingestion_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_socialmedia_topic_dataingestionrules_twitter_twitter_ingestion_rule_id(
        self,
        *,
        topic_id: str,
        twitter_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a X (formally Twitter) data ingestion rule.

        DELETE /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}
        OAuth Scopes: social-media
        Permissions (ANY): socialmedia:twitterDataIngestionRule:delete
        Query params: hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}',
            path_params={'topicId': topic_id, 'twitterIngestionRuleId': twitter_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules_twitter_twitter_ingestion_rule_id_versions(
        self,
        *,
        topic_id: str,
        twitter_ingestion_rule_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataIngestionRuleVersionResponseEntityListing:
        """Get the Open data ingestion rule versions.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}/versions
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:twitterDataIngestionRule:view
        Query params: pageNumber, pageSize, includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}/versions',
            path_params={'topicId': topic_id, 'twitterIngestionRuleId': twitter_ingestion_rule_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_socialmedia_topic_dataingestionrules_twitter_twitter_ingestion_rule_id_version(
        self,
        *,
        topic_id: str,
        twitter_ingestion_rule_id: str,
        data_ingestion_rule_version: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataIngestionRuleVersionResponse:
        """Get a single X (formally Twitter) data ingestion rule version.

        GET /api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}/versions/{dataIngestionRuleVersion}
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:twitterDataIngestionRule:view
        Query params: includeDeleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-socialmedia-topics--topicId--dataingestionrules-twitter--twitterIngestionRuleId--versions--dataIngestionRuleVersion-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/socialmedia/topics/{topicId}/dataingestionrules/twitter/{twitterIngestionRuleId}/versions/{dataIngestionRuleVersion}',
            path_params={'topicId': topic_id, 'twitterIngestionRuleId': twitter_ingestion_rule_id, 'dataIngestionRuleVersion': data_ingestion_rule_version},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_socialmedia_twitter_historical_tweets(
        self,
        *,
        body: _schemas.TwitterDataHistoricalTweetRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TwitterDataHistoricalTweetResponse:
        """Retrieves historical tweet count for search terms, optional countries list and the current limit and usage for the organization.

        POST /api/v2/socialmedia/twitter/historical/tweets
        OAuth Scopes: social-media, social-media:readonly
        Permissions (ALL): socialmedia:twitterDataIngestionRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-socialmedia-twitter-historical-tweets
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/socialmedia/twitter/historical/tweets',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['SocialMediaApi', 'AsyncSocialMediaApi']
