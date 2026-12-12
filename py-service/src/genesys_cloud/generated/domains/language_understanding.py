"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Language Understanding (language-understanding) — 40 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class LanguageUnderstandingApi:
    """Synchronous Language Understanding API (40 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_languageunderstanding_domains(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainListing:
        """Get all NLU Domains.

        GET /api/v2/languageunderstanding/domains
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:bot:view, languageUnderstanding:nluDomain:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_domains(
        self,
        *,
        body: _schemas.NluDomain | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomain:
        """Create an NLU Domain.

        POST /api/v2/languageunderstanding/domains
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:bot:add, languageUnderstanding:nluDomain:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/domains',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_domain(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomain:
        """Find an NLU Domain.

        GET /api/v2/languageunderstanding/domains/{domainId}
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:bot:view, languageUnderstanding:nluDomain:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains/{domainId}',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_languageunderstanding_domain(
        self,
        *,
        domain_id: str,
        body: _schemas.NluDomain | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomain:
        """Update an NLU Domain.

        PATCH /api/v2/languageunderstanding/domains/{domainId}
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:bot:edit, languageUnderstanding:nluDomain:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-languageunderstanding-domains--domainId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/languageunderstanding/domains/{domainId}',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_languageunderstanding_domain(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an NLU Domain.

        DELETE /api/v2/languageunderstanding/domains/{domainId}
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:bot:delete, languageUnderstanding:nluDomain:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-domains--domainId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/languageunderstanding/domains/{domainId}',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_domain_feedback(
        self,
        *,
        domain_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluFeedbackListing:
        """Get all feedback in the given NLU Domain Version.

        GET /api/v2/languageunderstanding/domains/{domainId}/feedback
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:bot:view, languageUnderstanding:feedback:view
        Query params: intentName, assessment, dateStart, dateEnd, includeDeleted, language, pageNumber, pageSize, enableCursorPagination, includeTrainingUtterances, after, fields
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--feedback
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains/{domainId}/feedback',
            path_params={'domainId': domain_id},
            query=query,
            query_collection_formats={'fields': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_domain_feedback(
        self,
        *,
        domain_id: str,
        body: _schemas.NluFeedbackRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluFeedbackResponse:
        """Create feedback for the NLU Domain Version.

        POST /api/v2/languageunderstanding/domains/{domainId}/feedback
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:bot:add, languageUnderstanding:feedback:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--feedback
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/domains/{domainId}/feedback',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_domain_feedback_feedback_id(
        self,
        *,
        domain_id: str,
        feedback_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluFeedbackResponse:
        """Find a Feedback

        GET /api/v2/languageunderstanding/domains/{domainId}/feedback/{feedbackId}
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:bot:view, languageUnderstanding:feedback:view
        Query params: fields
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--feedback--feedbackId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains/{domainId}/feedback/{feedbackId}',
            path_params={'domainId': domain_id, 'feedbackId': feedback_id},
            query=query,
            query_collection_formats={'fields': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def delete_languageunderstanding_domain_feedback_feedback_id(
        self,
        *,
        domain_id: str,
        feedback_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the feedback on the NLU Domain Version.

        DELETE /api/v2/languageunderstanding/domains/{domainId}/feedback/{feedbackId}
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:bot:delete, languageUnderstanding:feedback:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-domains--domainId--feedback--feedbackId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/languageunderstanding/domains/{domainId}/feedback/{feedbackId}',
            path_params={'domainId': domain_id, 'feedbackId': feedback_id},
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_domain_versions(
        self,
        *,
        domain_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersionListing:
        """Get all NLU Domain Versions for a given Domain.

        GET /api/v2/languageunderstanding/domains/{domainId}/versions
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:botVersion:view, languageUnderstanding:nluDomainVersion:view
        Query params: includeUtterances, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions',
            path_params={'domainId': domain_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_domain_versions(
        self,
        *,
        domain_id: str,
        body: _schemas.NluDomainVersion | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersion:
        """Create an NLU Domain Version.

        POST /api/v2/languageunderstanding/domains/{domainId}/versions
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:botVersion:add, languageUnderstanding:nluDomainVersion:add
        Query params: includeUtterances
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--versions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions',
            path_params={'domainId': domain_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_domain_version(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersion:
        """Find an NLU Domain Version.

        GET /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:botVersion:view, languageUnderstanding:nluDomainVersion:view
        Query params: includeUtterances
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_languageunderstanding_domain_version(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        body: _schemas.NluDomainVersion | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersion:
        """Update an NLU Domain Version.

        PUT /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:botVersion:edit, languageUnderstanding:nluDomainVersion:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_languageunderstanding_domain_version(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an NLU Domain Version

        DELETE /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:botVersion:delete, languageUnderstanding:nluDomainVersion:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_domain_version_detect(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        body: _schemas.NluDetectionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDetectionResponse:
        """Detect intent, entities, etc. in the submitted text using the specified NLU domain version.

        POST /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/detect
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:botVersion:view, languageUnderstanding:nluDomainVersion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId--detect
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/detect',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_domain_version_publish(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersion:
        """Publish the draft NLU Domain Version.

        POST /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/publish
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:botVersion:add, languageUnderstanding:nluDomainVersion:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId--publish
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/publish',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_domain_version_report(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersionQualityReport:
        """Retrieved quality report for the specified NLU Domain Version

        GET /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/report
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:botVersion:view, languageUnderstanding:nluDomainVersion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId--report
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/report',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_domain_version_train(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersionTrainingResponse:
        """Train the draft NLU Domain Version.

        POST /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/train
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:botVersion:edit, languageUnderstanding:nluDomainVersion:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId--train
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/train',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_ignorephrase(
        self,
        *,
        language_code: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IgnoredMinedPhraseListing:
        """Get list of all ignored phrases of the specified language code

        GET /api/v2/languageunderstanding/ignorephrases/{languageCode}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:ignoredPhrase:view
        Query params: pageSize, pageNumber, text, sortOrder, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-ignorephrases--languageCode-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/ignorephrases/{languageCode}',
            path_params={'languageCode': language_code},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_ignorephrase(
        self,
        *,
        language_code: str,
        body: _schemas.IgnorePhrasesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IgnorePhrasesResponse:
        """Add phrases to the ignored phrases list

        POST /api/v2/languageunderstanding/ignorephrases/{languageCode}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:ignoredPhrase:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-ignorephrases--languageCode-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/ignorephrases/{languageCode}',
            path_params={'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_ignorephrase_remove(
        self,
        *,
        language_code: str,
        body: _schemas.RemoveEntitiesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete ignored phrases

        POST /api/v2/languageunderstanding/ignorephrases/{languageCode}/remove
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:ignoredPhrase:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-ignorephrases--languageCode--remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/ignorephrases/{languageCode}/remove',
            path_params={'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_ignoretopic(
        self,
        *,
        language_code: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IgnoredMinedTopicListing:
        """Get list of all ignored topics of the specified language code

        GET /api/v2/languageunderstanding/ignoretopics/{languageCode}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:ignoredTopic:view
        Query params: pageSize, pageNumber, text, sortOrder, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-ignoretopics--languageCode-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/ignoretopics/{languageCode}',
            path_params={'languageCode': language_code},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_ignoretopic(
        self,
        *,
        language_code: str,
        body: _schemas.IgnoreTopicsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IgnoreTopicsResponse:
        """Add topics to the ignored topics list

        POST /api/v2/languageunderstanding/ignoretopics/{languageCode}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:ignoredTopic:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-ignoretopics--languageCode-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/ignoretopics/{languageCode}',
            path_params={'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_ignoretopic_remove(
        self,
        *,
        language_code: str,
        body: _schemas.RemoveEntitiesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete ignored topics

        POST /api/v2/languageunderstanding/ignoretopics/{languageCode}/remove
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:ignoredTopic:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-ignoretopics--languageCode--remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/ignoretopics/{languageCode}/remove',
            path_params={'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_miners(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinerListing:
        """Retrieve the list of miners created.

        GET /api/v2/languageunderstanding/miners
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:miner:view
        Query params: minerType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_miners(
        self,
        *,
        body: _schemas.Miner | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Miner:
        """Create a unique miner.

        POST /api/v2/languageunderstanding/miners
        OAuth Scopes: language-understanding
        Permissions (ALL): languageUnderstanding:miner:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-miners
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/miners',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_miner(
        self,
        *,
        miner_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Miner:
        """Get information about a miner.

        GET /api/v2/languageunderstanding/miners/{minerId}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:miner:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}',
            path_params={'minerId': miner_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_languageunderstanding_miner(
        self,
        *,
        miner_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a miner.

        DELETE /api/v2/languageunderstanding/miners/{minerId}
        OAuth Scopes: language-understanding
        Permissions (ALL): languageUnderstanding:miner:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-miners--minerId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/languageunderstanding/miners/{minerId}',
            path_params={'minerId': miner_id},
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_miner_drafts(
        self,
        *,
        miner_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DraftListing:
        """Retrieve the list of drafts created.

        GET /api/v2/languageunderstanding/miners/{minerId}/drafts
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:draft:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--drafts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/drafts',
            path_params={'minerId': miner_id},
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_miner_drafts(
        self,
        *,
        miner_id: str,
        body: _schemas.Draft | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Draft:
        """Create a new draft resource.

        POST /api/v2/languageunderstanding/miners/{minerId}/drafts
        OAuth Scopes: language-understanding
        Permissions (ALL): languageUnderstanding:draft:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-miners--minerId--drafts
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/miners/{minerId}/drafts',
            path_params={'minerId': miner_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_miner_draft(
        self,
        *,
        miner_id: str,
        draft_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Draft:
        """Get information about a draft.

        GET /api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:draft:view
        Query params: draftIntentId, draftTopicId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--drafts--draftId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}',
            path_params={'minerId': miner_id, 'draftId': draft_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_languageunderstanding_miner_draft(
        self,
        *,
        miner_id: str,
        draft_id: str,
        body: _schemas.DraftRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Draft:
        """Save information for the draft. Either topic draft or intent draft should be sent.

        PATCH /api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}
        OAuth Scopes: language-understanding
        Permissions (ALL): languageUnderstanding:draft:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-languageunderstanding-miners--minerId--drafts--draftId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}',
            path_params={'minerId': miner_id, 'draftId': draft_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_languageunderstanding_miner_draft(
        self,
        *,
        miner_id: str,
        draft_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a draft

        DELETE /api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}
        OAuth Scopes: language-understanding
        Permissions (ALL): languageUnderstanding:draft:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-miners--minerId--drafts--draftId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}',
            path_params={'minerId': miner_id, 'draftId': draft_id},
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_miner_execute(
        self,
        *,
        miner_id: str,
        body: _schemas.MinerExecuteRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Miner:
        """Start the mining process. Specify date range pair with mediaType, queueIds, participantType for mining data from Genesys Cloud. Specify only uploadKey for mining through an external file.

        POST /api/v2/languageunderstanding/miners/{minerId}/execute
        OAuth Scopes: language-understanding
        Permissions (ALL): languageUnderstanding:miner:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-miners--minerId--execute
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/miners/{minerId}/execute',
            path_params={'minerId': miner_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_miner_intents(
        self,
        *,
        miner_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinedIntentsListing:
        """Retrieve a list of mined intents.

        GET /api/v2/languageunderstanding/miners/{minerId}/intents
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:minerIntent:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--intents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/intents',
            path_params={'minerId': miner_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_miner_intent(
        self,
        *,
        miner_id: str,
        intent_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinerIntent:
        """Get information about a mined intent

        GET /api/v2/languageunderstanding/miners/{minerId}/intents/{intentId}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:minerIntent:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--intents--intentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/intents/{intentId}',
            path_params={'minerId': miner_id, 'intentId': intent_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_miner_topics(
        self,
        *,
        miner_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinerTopicsListing:
        """Retrieve a list of mined topics.

        GET /api/v2/languageunderstanding/miners/{minerId}/topics
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:miner:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--topics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/topics',
            path_params={'minerId': miner_id},
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_miner_topic(
        self,
        *,
        miner_id: str,
        topic_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinerTopic:
        """Retrieves details of a particular topic.

        GET /api/v2/languageunderstanding/miners/{minerId}/topics/{topicId}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:miner:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--topics--topicId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/topics/{topicId}',
            path_params={'minerId': miner_id, 'topicId': topic_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_miner_topic_phrase(
        self,
        *,
        miner_id: str,
        topic_id: str,
        phrase_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinerTopicPhrase:
        """Retrieves utterances related to a phrase in a topic.

        GET /api/v2/languageunderstanding/miners/{minerId}/topics/{topicId}/phrases/{phraseId}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:miner:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--topics--topicId--phrases--phraseId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/topics/{topicId}/phrases/{phraseId}',
            path_params={'minerId': miner_id, 'topicId': topic_id, 'phraseId': phrase_id},
            headers=headers,
            timeout=timeout,
        )

    def get_languageunderstanding_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluOrganization:
        """Get Organization Configuration

        GET /api/v2/languageunderstanding/settings
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ANY): languageUnderstanding:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/settings',
            headers=headers,
            timeout=timeout,
        )

class AsyncLanguageUnderstandingApi:
    """Asynchronous Language Understanding API (40 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_languageunderstanding_domains(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainListing:
        """Get all NLU Domains.

        GET /api/v2/languageunderstanding/domains
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:bot:view, languageUnderstanding:nluDomain:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_domains(
        self,
        *,
        body: _schemas.NluDomain | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomain:
        """Create an NLU Domain.

        POST /api/v2/languageunderstanding/domains
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:bot:add, languageUnderstanding:nluDomain:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/domains',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_domain(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomain:
        """Find an NLU Domain.

        GET /api/v2/languageunderstanding/domains/{domainId}
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:bot:view, languageUnderstanding:nluDomain:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains/{domainId}',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_languageunderstanding_domain(
        self,
        *,
        domain_id: str,
        body: _schemas.NluDomain | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomain:
        """Update an NLU Domain.

        PATCH /api/v2/languageunderstanding/domains/{domainId}
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:bot:edit, languageUnderstanding:nluDomain:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-languageunderstanding-domains--domainId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/languageunderstanding/domains/{domainId}',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_languageunderstanding_domain(
        self,
        *,
        domain_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an NLU Domain.

        DELETE /api/v2/languageunderstanding/domains/{domainId}
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:bot:delete, languageUnderstanding:nluDomain:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-domains--domainId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/languageunderstanding/domains/{domainId}',
            path_params={'domainId': domain_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_domain_feedback(
        self,
        *,
        domain_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluFeedbackListing:
        """Get all feedback in the given NLU Domain Version.

        GET /api/v2/languageunderstanding/domains/{domainId}/feedback
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:bot:view, languageUnderstanding:feedback:view
        Query params: intentName, assessment, dateStart, dateEnd, includeDeleted, language, pageNumber, pageSize, enableCursorPagination, includeTrainingUtterances, after, fields
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--feedback
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains/{domainId}/feedback',
            path_params={'domainId': domain_id},
            query=query,
            query_collection_formats={'fields': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_domain_feedback(
        self,
        *,
        domain_id: str,
        body: _schemas.NluFeedbackRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluFeedbackResponse:
        """Create feedback for the NLU Domain Version.

        POST /api/v2/languageunderstanding/domains/{domainId}/feedback
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:bot:add, languageUnderstanding:feedback:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--feedback
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/domains/{domainId}/feedback',
            path_params={'domainId': domain_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_domain_feedback_feedback_id(
        self,
        *,
        domain_id: str,
        feedback_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluFeedbackResponse:
        """Find a Feedback

        GET /api/v2/languageunderstanding/domains/{domainId}/feedback/{feedbackId}
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:bot:view, languageUnderstanding:feedback:view
        Query params: fields
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--feedback--feedbackId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains/{domainId}/feedback/{feedbackId}',
            path_params={'domainId': domain_id, 'feedbackId': feedback_id},
            query=query,
            query_collection_formats={'fields': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def delete_languageunderstanding_domain_feedback_feedback_id(
        self,
        *,
        domain_id: str,
        feedback_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the feedback on the NLU Domain Version.

        DELETE /api/v2/languageunderstanding/domains/{domainId}/feedback/{feedbackId}
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:bot:delete, languageUnderstanding:feedback:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-domains--domainId--feedback--feedbackId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/languageunderstanding/domains/{domainId}/feedback/{feedbackId}',
            path_params={'domainId': domain_id, 'feedbackId': feedback_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_domain_versions(
        self,
        *,
        domain_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersionListing:
        """Get all NLU Domain Versions for a given Domain.

        GET /api/v2/languageunderstanding/domains/{domainId}/versions
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:botVersion:view, languageUnderstanding:nluDomainVersion:view
        Query params: includeUtterances, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions',
            path_params={'domainId': domain_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_domain_versions(
        self,
        *,
        domain_id: str,
        body: _schemas.NluDomainVersion | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersion:
        """Create an NLU Domain Version.

        POST /api/v2/languageunderstanding/domains/{domainId}/versions
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:botVersion:add, languageUnderstanding:nluDomainVersion:add
        Query params: includeUtterances
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--versions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions',
            path_params={'domainId': domain_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_domain_version(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersion:
        """Find an NLU Domain Version.

        GET /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:botVersion:view, languageUnderstanding:nluDomainVersion:view
        Query params: includeUtterances
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_languageunderstanding_domain_version(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        body: _schemas.NluDomainVersion | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersion:
        """Update an NLU Domain Version.

        PUT /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:botVersion:edit, languageUnderstanding:nluDomainVersion:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_languageunderstanding_domain_version(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an NLU Domain Version

        DELETE /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:botVersion:delete, languageUnderstanding:nluDomainVersion:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_domain_version_detect(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        body: _schemas.NluDetectionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDetectionResponse:
        """Detect intent, entities, etc. in the submitted text using the specified NLU domain version.

        POST /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/detect
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:botVersion:view, languageUnderstanding:nluDomainVersion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId--detect
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/detect',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_domain_version_publish(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersion:
        """Publish the draft NLU Domain Version.

        POST /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/publish
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:botVersion:add, languageUnderstanding:nluDomainVersion:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId--publish
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/publish',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_domain_version_report(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersionQualityReport:
        """Retrieved quality report for the specified NLU Domain Version

        GET /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/report
        OAuth Scopes: dialog, dialog:readonly, language-understanding, language-understanding:readonly
        Permissions (ANY): dialog:botVersion:view, languageUnderstanding:nluDomainVersion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId--report
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/report',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_domain_version_train(
        self,
        *,
        domain_id: str,
        domain_version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluDomainVersionTrainingResponse:
        """Train the draft NLU Domain Version.

        POST /api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/train
        OAuth Scopes: dialog, language-understanding
        Permissions (ANY): dialog:botVersion:edit, languageUnderstanding:nluDomainVersion:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-domains--domainId--versions--domainVersionId--train
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/domains/{domainId}/versions/{domainVersionId}/train',
            path_params={'domainId': domain_id, 'domainVersionId': domain_version_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_ignorephrase(
        self,
        *,
        language_code: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IgnoredMinedPhraseListing:
        """Get list of all ignored phrases of the specified language code

        GET /api/v2/languageunderstanding/ignorephrases/{languageCode}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:ignoredPhrase:view
        Query params: pageSize, pageNumber, text, sortOrder, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-ignorephrases--languageCode-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/ignorephrases/{languageCode}',
            path_params={'languageCode': language_code},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_ignorephrase(
        self,
        *,
        language_code: str,
        body: _schemas.IgnorePhrasesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IgnorePhrasesResponse:
        """Add phrases to the ignored phrases list

        POST /api/v2/languageunderstanding/ignorephrases/{languageCode}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:ignoredPhrase:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-ignorephrases--languageCode-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/ignorephrases/{languageCode}',
            path_params={'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_ignorephrase_remove(
        self,
        *,
        language_code: str,
        body: _schemas.RemoveEntitiesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete ignored phrases

        POST /api/v2/languageunderstanding/ignorephrases/{languageCode}/remove
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:ignoredPhrase:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-ignorephrases--languageCode--remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/ignorephrases/{languageCode}/remove',
            path_params={'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_ignoretopic(
        self,
        *,
        language_code: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IgnoredMinedTopicListing:
        """Get list of all ignored topics of the specified language code

        GET /api/v2/languageunderstanding/ignoretopics/{languageCode}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:ignoredTopic:view
        Query params: pageSize, pageNumber, text, sortOrder, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-ignoretopics--languageCode-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/ignoretopics/{languageCode}',
            path_params={'languageCode': language_code},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_ignoretopic(
        self,
        *,
        language_code: str,
        body: _schemas.IgnoreTopicsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IgnoreTopicsResponse:
        """Add topics to the ignored topics list

        POST /api/v2/languageunderstanding/ignoretopics/{languageCode}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:ignoredTopic:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-ignoretopics--languageCode-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/ignoretopics/{languageCode}',
            path_params={'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_ignoretopic_remove(
        self,
        *,
        language_code: str,
        body: _schemas.RemoveEntitiesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete ignored topics

        POST /api/v2/languageunderstanding/ignoretopics/{languageCode}/remove
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:ignoredTopic:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-ignoretopics--languageCode--remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/ignoretopics/{languageCode}/remove',
            path_params={'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_miners(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinerListing:
        """Retrieve the list of miners created.

        GET /api/v2/languageunderstanding/miners
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:miner:view
        Query params: minerType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_miners(
        self,
        *,
        body: _schemas.Miner | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Miner:
        """Create a unique miner.

        POST /api/v2/languageunderstanding/miners
        OAuth Scopes: language-understanding
        Permissions (ALL): languageUnderstanding:miner:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-miners
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/miners',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_miner(
        self,
        *,
        miner_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Miner:
        """Get information about a miner.

        GET /api/v2/languageunderstanding/miners/{minerId}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:miner:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}',
            path_params={'minerId': miner_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_languageunderstanding_miner(
        self,
        *,
        miner_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a miner.

        DELETE /api/v2/languageunderstanding/miners/{minerId}
        OAuth Scopes: language-understanding
        Permissions (ALL): languageUnderstanding:miner:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-miners--minerId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/languageunderstanding/miners/{minerId}',
            path_params={'minerId': miner_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_miner_drafts(
        self,
        *,
        miner_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DraftListing:
        """Retrieve the list of drafts created.

        GET /api/v2/languageunderstanding/miners/{minerId}/drafts
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:draft:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--drafts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/drafts',
            path_params={'minerId': miner_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_miner_drafts(
        self,
        *,
        miner_id: str,
        body: _schemas.Draft | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Draft:
        """Create a new draft resource.

        POST /api/v2/languageunderstanding/miners/{minerId}/drafts
        OAuth Scopes: language-understanding
        Permissions (ALL): languageUnderstanding:draft:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-miners--minerId--drafts
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/miners/{minerId}/drafts',
            path_params={'minerId': miner_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_miner_draft(
        self,
        *,
        miner_id: str,
        draft_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Draft:
        """Get information about a draft.

        GET /api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:draft:view
        Query params: draftIntentId, draftTopicId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--drafts--draftId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}',
            path_params={'minerId': miner_id, 'draftId': draft_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_languageunderstanding_miner_draft(
        self,
        *,
        miner_id: str,
        draft_id: str,
        body: _schemas.DraftRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Draft:
        """Save information for the draft. Either topic draft or intent draft should be sent.

        PATCH /api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}
        OAuth Scopes: language-understanding
        Permissions (ALL): languageUnderstanding:draft:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-languageunderstanding-miners--minerId--drafts--draftId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}',
            path_params={'minerId': miner_id, 'draftId': draft_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_languageunderstanding_miner_draft(
        self,
        *,
        miner_id: str,
        draft_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a draft

        DELETE /api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}
        OAuth Scopes: language-understanding
        Permissions (ALL): languageUnderstanding:draft:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languageunderstanding-miners--minerId--drafts--draftId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/languageunderstanding/miners/{minerId}/drafts/{draftId}',
            path_params={'minerId': miner_id, 'draftId': draft_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_miner_execute(
        self,
        *,
        miner_id: str,
        body: _schemas.MinerExecuteRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Miner:
        """Start the mining process. Specify date range pair with mediaType, queueIds, participantType for mining data from Genesys Cloud. Specify only uploadKey for mining through an external file.

        POST /api/v2/languageunderstanding/miners/{minerId}/execute
        OAuth Scopes: language-understanding
        Permissions (ALL): languageUnderstanding:miner:execute
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-miners--minerId--execute
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/miners/{minerId}/execute',
            path_params={'minerId': miner_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_miner_intents(
        self,
        *,
        miner_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinedIntentsListing:
        """Retrieve a list of mined intents.

        GET /api/v2/languageunderstanding/miners/{minerId}/intents
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:minerIntent:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--intents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/intents',
            path_params={'minerId': miner_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_miner_intent(
        self,
        *,
        miner_id: str,
        intent_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinerIntent:
        """Get information about a mined intent

        GET /api/v2/languageunderstanding/miners/{minerId}/intents/{intentId}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:minerIntent:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--intents--intentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/intents/{intentId}',
            path_params={'minerId': miner_id, 'intentId': intent_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_miner_topics(
        self,
        *,
        miner_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinerTopicsListing:
        """Retrieve a list of mined topics.

        GET /api/v2/languageunderstanding/miners/{minerId}/topics
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:miner:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--topics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/topics',
            path_params={'minerId': miner_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_miner_topic(
        self,
        *,
        miner_id: str,
        topic_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinerTopic:
        """Retrieves details of a particular topic.

        GET /api/v2/languageunderstanding/miners/{minerId}/topics/{topicId}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:miner:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--topics--topicId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/topics/{topicId}',
            path_params={'minerId': miner_id, 'topicId': topic_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_miner_topic_phrase(
        self,
        *,
        miner_id: str,
        topic_id: str,
        phrase_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MinerTopicPhrase:
        """Retrieves utterances related to a phrase in a topic.

        GET /api/v2/languageunderstanding/miners/{minerId}/topics/{topicId}/phrases/{phraseId}
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ALL): languageUnderstanding:miner:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-miners--minerId--topics--topicId--phrases--phraseId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/miners/{minerId}/topics/{topicId}/phrases/{phraseId}',
            path_params={'minerId': miner_id, 'topicId': topic_id, 'phraseId': phrase_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_languageunderstanding_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NluOrganization:
        """Get Organization Configuration

        GET /api/v2/languageunderstanding/settings
        OAuth Scopes: language-understanding, language-understanding:readonly
        Permissions (ANY): languageUnderstanding:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languageunderstanding-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languageunderstanding/settings',
            headers=headers,
            timeout=timeout,
        )

__all__ = ['LanguageUnderstandingApi', 'AsyncLanguageUnderstandingApi']
