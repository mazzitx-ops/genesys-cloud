"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Speech & Text Analytics (speech-text-analytics) — 70 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class SpeechTextAnalyticsApi:
    """Synchronous Speech & Text Analytics API (70 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_speechandtextanalytics_categories(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoriesEntityListing:
        """Get the list of Speech and Text Analytics categories

        GET /api/v2/speechandtextanalytics/categories
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:category:view
        Query params: pageSize, pageNumber, name, sortOrder, sortBy, ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-categories
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/categories',
            query=query,
            query_collection_formats={'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_categories(
        self,
        *,
        body: _schemas.CategoryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaCategory | _schemas.CategoryRequest:
        """Create new Speech & Text Analytics category

        POST /api/v2/speechandtextanalytics/categories
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:category:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-categories
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/categories',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_category(
        self,
        *,
        category_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaCategory:
        """Get a Speech & Text Analytics Category by ID

        GET /api/v2/speechandtextanalytics/categories/{categoryId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:category:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-categories--categoryId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/categories/{categoryId}',
            path_params={'categoryId': category_id},
            headers=headers,
            timeout=timeout,
        )

    def put_speechandtextanalytics_category(
        self,
        *,
        category_id: str,
        body: _schemas.CategoryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaCategory:
        """Update a Speech & Text Analytics category by ID

        PUT /api/v2/speechandtextanalytics/categories/{categoryId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:category:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-categories--categoryId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/categories/{categoryId}',
            path_params={'categoryId': category_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_speechandtextanalytics_category(
        self,
        *,
        category_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Speech & Text Analytics category by ID

        DELETE /api/v2/speechandtextanalytics/categories/{categoryId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:category:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-categories--categoryId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/categories/{categoryId}',
            path_params={'categoryId': category_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_conversation(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationMetrics:
        """Get Speech and Text Analytics for a specific conversation

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): recording:recording:view, speechAndTextAnalytics:data:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_conversation_categories(
        self,
        *,
        conversation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationCategoriesEntityListing:
        """Get the list of detected Speech and Text Analytics categories of conversation

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}/categories
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:data:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--categories
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}/categories',
            path_params={'conversationId': conversation_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_conversation_communication_transcriptoutline(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptOutlineResponse:
        """Get the transcript outline for a specific conversation and communication.

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcriptoutline
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:aiOutline:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--communications--communicationId--transcriptoutline
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcriptoutline',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_conversation_communication_transcripturl(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptUrl:
        """Get the pre-signed S3 URL for the transcript of a specific communication of a conversation

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcripturl
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): recording:recording:view, speechAndTextAnalytics:data:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--communications--communicationId--transcripturl
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcripturl',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_conversation_communication_transcripturls(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptUrls:
        """Get the list of pre-signed S3 URL for the transcripts of a specific communication of a conversation

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcripturls
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ANY): recording:recording:view, recording:recordingSegment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--communications--communicationId--transcripturls
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcripturls',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_conversation_sentiments(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SentimentData:
        """Get sentiment data

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}/sentiments
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:sentimentData:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--sentiments
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}/sentiments',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_conversation_summaries(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SpeechTextAnalyticsConversationSummaryListing:
        """Get conversation summaries by conversation id.

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}/summaries
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:aiSummary:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--summaries
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}/summaries',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_dictionaryfeedback(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DictionaryFeedbackEntityListing:
        """Get the list of Speech & Text Analytics dictionary feedbacks

        GET /api/v2/speechandtextanalytics/dictionaryfeedback
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:dictionaryterm:view
        Query params: dialect, transcriptionEngine, nextPage, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-dictionaryfeedback
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/dictionaryfeedback',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_dictionaryfeedback(
        self,
        *,
        body: _schemas.DictionaryFeedback | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DictionaryFeedback:
        """Create a Speech & Text Analytics DictionaryFeedback

        POST /api/v2/speechandtextanalytics/dictionaryfeedback
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:dictionaryterm:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-dictionaryfeedback
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/dictionaryfeedback',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_dictionaryfeedback_dictionary_feedback_id(
        self,
        *,
        dictionary_feedback_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DictionaryFeedback:
        """Get a Speech & Text Analytics dictionary feedback by id

        GET /api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:dictionaryterm:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-dictionaryfeedback--dictionaryFeedbackId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}',
            path_params={'dictionaryFeedbackId': dictionary_feedback_id},
            headers=headers,
            timeout=timeout,
        )

    def put_speechandtextanalytics_dictionaryfeedback_dictionary_feedback_id(
        self,
        *,
        dictionary_feedback_id: str,
        body: _schemas.DictionaryFeedback | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DictionaryFeedback:
        """Update existing Speech & Text Analytics dictionary feedback by id

        PUT /api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:dictionaryterm:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-dictionaryfeedback--dictionaryFeedbackId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}',
            path_params={'dictionaryFeedbackId': dictionary_feedback_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_speechandtextanalytics_dictionaryfeedback_dictionary_feedback_id(
        self,
        *,
        dictionary_feedback_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Speech & Text Analytics DictionaryFeedback by Id

        DELETE /api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:dictionaryterm:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-dictionaryfeedback--dictionaryFeedbackId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}',
            path_params={'dictionaryFeedbackId': dictionary_feedback_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_programs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramsEntityListing:
        """Get the list of Speech & Text Analytics programs

        GET /api/v2/speechandtextanalytics/programs
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Query params: nextPage, pageSize, state, name, ids, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs',
            query=query,
            query_collection_formats={'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_programs(
        self,
        *,
        body: _schemas.ProgramRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Program:
        """Create new Speech & Text Analytics program

        POST /api/v2/speechandtextanalytics/programs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-programs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/programs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_programs_general_jobs(
        self,
        *,
        body: _schemas.GeneralProgramJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GeneralProgramJob:
        """Create new Speech & Text Analytics general program job

        POST /api/v2/speechandtextanalytics/programs/general/jobs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:add, speechAndTextAnalytics:program:edit, speechAndTextAnalytics:topic:add, speechAndTextAnalytics:topic:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-programs-general-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/programs/general/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_programs_general_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GeneralProgramJob:
        """Get a Speech & Text Analytics general program job by id

        GET /api/v2/speechandtextanalytics/programs/general/jobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:add, speechAndTextAnalytics:program:edit, speechAndTextAnalytics:topic:add, speechAndTextAnalytics:topic:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-general-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/general/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_programs_mappings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicsDefinitionsProgramsMappingsEntityListing:
        """Get the list of Speech & Text Analytics programs mappings to queues and flows

        GET /api/v2/speechandtextanalytics/programs/mappings
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Query params: nextPage, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-mappings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/mappings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_programs_publishjobs(
        self,
        *,
        body: _schemas.ProgramJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramJob:
        """Create new Speech & Text Analytics publish programs job

        POST /api/v2/speechandtextanalytics/programs/publishjobs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-programs-publishjobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/programs/publishjobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_programs_publishjob(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramJob:
        """Get a Speech & Text Analytics publish programs job by id

        GET /api/v2/speechandtextanalytics/programs/publishjobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-publishjobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/publishjobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_programs_settings_insights(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramInsightsSettingsEntityListing:
        """Get the list of program AI Insights settings for the organization

        GET /api/v2/speechandtextanalytics/programs/settings/insights
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:insightsSettings:view, speechAndTextAnalytics:program:view
        Query params: pageSize, pageNumber, programIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-settings-insights
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/settings/insights',
            query=query,
            query_collection_formats={'programIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_programs_settings_processing(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramProcessingSettingsEntityListing:
        """Get the list of program processing settings for the organization

        GET /api/v2/speechandtextanalytics/programs/settings/processing
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:processingSettings:view, speechAndTextAnalytics:program:view
        Query params: pageSize, pageNumber, programIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-settings-processing
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/settings/processing',
            query=query,
            query_collection_formats={'programIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_programs_topiclinks_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramTopicLinksJob:
        """Get a Speech & Text Analytics program-topic links job by id

        GET /api/v2/speechandtextanalytics/programs/topiclinks/jobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-topiclinks-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/topiclinks/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_programs_transcriptionengines_dialects(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedDialectsEntityListing:
        """Get supported dialects for each transcription engine

        GET /api/v2/speechandtextanalytics/programs/transcriptionengines/dialects
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-transcriptionengines-dialects
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/transcriptionengines/dialects',
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_programs_unpublished(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnpublishedProgramsEntityListing:
        """Get the list of Speech & Text Analytics unpublished programs

        GET /api/v2/speechandtextanalytics/programs/unpublished
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Query params: nextPage, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-unpublished
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/unpublished',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_program(
        self,
        *,
        program_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Program:
        """Get a Speech & Text Analytics program by id

        GET /api/v2/speechandtextanalytics/programs/{programId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/{programId}',
            path_params={'programId': program_id},
            headers=headers,
            timeout=timeout,
        )

    def put_speechandtextanalytics_program(
        self,
        *,
        program_id: str,
        body: _schemas.ProgramRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Program:
        """Update existing Speech & Text Analytics program

        PUT /api/v2/speechandtextanalytics/programs/{programId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-programs--programId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/programs/{programId}',
            path_params={'programId': program_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_speechandtextanalytics_program(
        self,
        *,
        program_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DeleteProgramResponse | None:
        """Delete a Speech & Text Analytics program by id

        DELETE /api/v2/speechandtextanalytics/programs/{programId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:delete
        Query params: forceDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-programs--programId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/programs/{programId}',
            path_params={'programId': program_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_program_mappings(
        self,
        *,
        program_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicsDefinitionsProgramMappings:
        """Get Speech & Text Analytics program mappings to queues and flows by id

        GET /api/v2/speechandtextanalytics/programs/{programId}/mappings
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId--mappings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/{programId}/mappings',
            path_params={'programId': program_id},
            headers=headers,
            timeout=timeout,
        )

    def put_speechandtextanalytics_program_mappings(
        self,
        *,
        program_id: str,
        body: _schemas.ProgramMappingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicsDefinitionsProgramMappings:
        """Set Speech & Text Analytics program mappings to queues and flows

        PUT /api/v2/speechandtextanalytics/programs/{programId}/mappings
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-programs--programId--mappings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/programs/{programId}/mappings',
            path_params={'programId': program_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_program_settings_insights(
        self,
        *,
        program_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramInsightsSettings:
        """Get AI Insights settings of a program

        GET /api/v2/speechandtextanalytics/programs/{programId}/settings/insights
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:insightsSettings:view, speechAndTextAnalytics:program:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId--settings-insights
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/{programId}/settings/insights',
            path_params={'programId': program_id},
            headers=headers,
            timeout=timeout,
        )

    def put_speechandtextanalytics_program_settings_insights(
        self,
        *,
        program_id: str,
        body: _schemas.InsightsSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramInsightsSettings:
        """Update AI Insights settings of a program

        PUT /api/v2/speechandtextanalytics/programs/{programId}/settings/insights
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:insightsSettings:edit, speechAndTextAnalytics:program:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-programs--programId--settings-insights
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/programs/{programId}/settings/insights',
            path_params={'programId': program_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_program_settings_processing(
        self,
        *,
        program_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramProcessingSettings:
        """Get program processing settings

        GET /api/v2/speechandtextanalytics/programs/{programId}/settings/processing
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:processingSettings:view, speechAndTextAnalytics:program:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId--settings-processing
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/{programId}/settings/processing',
            path_params={'programId': program_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_speechandtextanalytics_program_settings_processing(
        self,
        *,
        program_id: str,
        body: _schemas.ProcessingSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramProcessingSettingsPatchResponse:
        """Update program processing settings

        PATCH /api/v2/speechandtextanalytics/programs/{programId}/settings/processing
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:processingSettings:edit, speechAndTextAnalytics:program:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-speechandtextanalytics-programs--programId--settings-processing
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/speechandtextanalytics/programs/{programId}/settings/processing',
            path_params={'programId': program_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_program_transcriptionengines(
        self,
        *,
        program_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramTranscriptionEngines:
        """Get transcription engine settings of a program

        GET /api/v2/speechandtextanalytics/programs/{programId}/transcriptionengines
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId--transcriptionengines
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/{programId}/transcriptionengines',
            path_params={'programId': program_id},
            headers=headers,
            timeout=timeout,
        )

    def put_speechandtextanalytics_program_transcriptionengines(
        self,
        *,
        program_id: str,
        body: _schemas.TranscriptionEnginesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramTranscriptionEngines:
        """Update transcription engine settings of a program

        PUT /api/v2/speechandtextanalytics/programs/{programId}/transcriptionengines
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-programs--programId--transcriptionengines
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/programs/{programId}/transcriptionengines',
            path_params={'programId': program_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_reprocessing_jobs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReprocessJobEntityListingResponse:
        """Get the list of Speech & Text Analytics reprocess jobs

        GET /api/v2/speechandtextanalytics/reprocessing/jobs
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:view
        Query params: pageSize, pageNumber, sortOrder, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-reprocessing-jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/reprocessing/jobs',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_reprocessing_jobs(
        self,
        *,
        body: _schemas.CreateReprocessJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReprocessJobResponse:
        """Create a Speech & Text Analytics reprocess job.

        POST /api/v2/speechandtextanalytics/reprocessing/jobs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-reprocessing-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/reprocessing/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_reprocessing_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReprocessJobResponse:
        """Get a Speech & Text Analytics reprocess job by id

        GET /api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-reprocessing-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_speechandtextanalytics_reprocessing_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Speech & Text Analytics Reprocessing job by Id

        DELETE /api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-reprocessing-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_reprocessing_job_interactions(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReprocessInteractionsByJobIdResponse:
        """Get a Speech & Text Analytics Reprocessing interactions statuses by job id

        GET /api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}/interactions
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-reprocessing-jobs--jobId--interactions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}/interactions',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_sentiment_dialects(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EntityListing:
        """Get the list of Speech & Text Analytics sentiment supported dialects

        GET /api/v2/speechandtextanalytics/sentiment/dialects
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-sentiment-dialects
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/sentiment/dialects',
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_sentimentfeedback(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SentimentFeedbackEntityListing:
        """Get the list of Speech & Text Analytics SentimentFeedback

        GET /api/v2/speechandtextanalytics/sentimentfeedback
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:feedback:view
        Query params: dialect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-sentimentfeedback
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/sentimentfeedback',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_sentimentfeedback(
        self,
        *,
        body: _schemas.SentimentFeedback | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SentimentFeedback:
        """Create a Speech & Text Analytics SentimentFeedback

        POST /api/v2/speechandtextanalytics/sentimentfeedback
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:feedback:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-sentimentfeedback
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/sentimentfeedback',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_speechandtextanalytics_sentimentfeedback(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete All Speech & Text Analytics SentimentFeedback

        DELETE /api/v2/speechandtextanalytics/sentimentfeedback
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:feedback:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-sentimentfeedback
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/sentimentfeedback',
            headers=headers,
            timeout=timeout,
        )

    def delete_speechandtextanalytics_sentimentfeedback_sentiment_feedback_id(
        self,
        *,
        sentiment_feedback_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Speech & Text Analytics SentimentFeedback by Id

        DELETE /api/v2/speechandtextanalytics/sentimentfeedback/{sentimentFeedbackId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:feedback:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-sentimentfeedback--sentimentFeedbackId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/sentimentfeedback/{sentimentFeedbackId}',
            path_params={'sentimentFeedbackId': sentiment_feedback_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SpeechTextAnalyticsSettingsResponse:
        """Get Speech And Text Analytics Settings

        GET /api/v2/speechandtextanalytics/settings
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_speechandtextanalytics_settings(
        self,
        *,
        body: _schemas.SpeechTextAnalyticsSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SpeechTextAnalyticsSettingsResponse:
        """Update Speech And Text Analytics Settings

        PUT /api/v2/speechandtextanalytics/settings
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_speechandtextanalytics_settings(
        self,
        *,
        body: _schemas.SpeechTextAnalyticsSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SpeechTextAnalyticsSettingsResponse:
        """Patch Speech And Text Analytics Settings

        PATCH /api/v2/speechandtextanalytics/settings
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-speechandtextanalytics-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/speechandtextanalytics/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_topics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicsEntityListing:
        """Get the list of Speech & Text Analytics topics

        GET /api/v2/speechandtextanalytics/topics
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:view
        Query params: nextPage, pageSize, pageNumber, state, name, ids, dialects, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics',
            query=query,
            query_collection_formats={'ids': 'multi', 'dialects': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_topics(
        self,
        *,
        body: _schemas.TopicRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Topic:
        """Create new Speech & Text Analytics topic

        POST /api/v2/speechandtextanalytics/topics
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:topic:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-topics
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/topics',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_topics_dialects(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EntityListing:
        """Get list of supported Speech & Text Analytics topics dialects

        GET /api/v2/speechandtextanalytics/topics/dialects
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-dialects
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/dialects',
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_topics_general(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GeneralTopicsEntityListing:
        """Get the Speech & Text Analytics general topics for a given dialect

        GET /api/v2/speechandtextanalytics/topics/general
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:view
        Query params: dialect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-general
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/general',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_topics_general_status(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnifiedGeneralTopicEntityListing:
        """Get the list of general topics from the org and the system with their current status

        GET /api/v2/speechandtextanalytics/topics/general/status
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:view
        Query params: dialect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-general-status
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/general/status',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_topics_generatedphrases_jobs(
        self,
        *,
        body: _schemas.GenAIPhrasesJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GenAIPhrasesJobs:
        """Create new Speech & Text Analytics GenAI topic phrases generation job

        POST /api/v2/speechandtextanalytics/topics/generatedphrases/jobs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:topic:addAIPhrases
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-topics-generatedphrases-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/topics/generatedphrases/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_topics_generatedphrases_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GenAIPhrasesJob:
        """Get a Speech & Text Analytics GenAI phrases job by id

        GET /api/v2/speechandtextanalytics/topics/generatedphrases/jobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:addAIPhrases
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-generatedphrases-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/generatedphrases/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_topics_publishjobs(
        self,
        *,
        body: _schemas.TopicJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicJob:
        """Create new Speech & Text Analytics publish topics job

        POST /api/v2/speechandtextanalytics/topics/publishjobs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:topic:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-topics-publishjobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/topics/publishjobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_topics_publishjob(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicJob:
        """Get a Speech & Text Analytics publish topics job by id

        GET /api/v2/speechandtextanalytics/topics/publishjobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-publishjobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/publishjobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_topics_testphrase_jobs(
        self,
        *,
        body: _schemas.TestTopicPhraseJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestTopicPhraseJobs:
        """Create new Speech & Text Analytics test topic phrase job

        POST /api/v2/speechandtextanalytics/topics/testphrase/jobs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:topic:testPhrase
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-topics-testphrase-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/topics/testphrase/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_topics_testphrase_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestTopicPhraseJob:
        """Get a Speech & Text Analytics test topics phrase job by id

        GET /api/v2/speechandtextanalytics/topics/testphrase/jobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:testPhrase
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-testphrase-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/testphrase/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_topic(
        self,
        *,
        topic_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Topic:
        """Get a Speech & Text Analytics topic by id

        GET /api/v2/speechandtextanalytics/topics/{topicId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics--topicId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/{topicId}',
            path_params={'topicId': topic_id},
            headers=headers,
            timeout=timeout,
        )

    def put_speechandtextanalytics_topic(
        self,
        *,
        topic_id: str,
        body: _schemas.TopicRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Topic:
        """Update existing Speech & Text Analytics topic

        PUT /api/v2/speechandtextanalytics/topics/{topicId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:topic:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-topics--topicId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/topics/{topicId}',
            path_params={'topicId': topic_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_speechandtextanalytics_topic(
        self,
        *,
        topic_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Speech & Text Analytics topic by id

        DELETE /api/v2/speechandtextanalytics/topics/{topicId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:topic:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-topics--topicId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/topics/{topicId}',
            path_params={'topicId': topic_id},
            headers=headers,
            timeout=timeout,
        )

    def post_speechandtextanalytics_transcripts_search(
        self,
        *,
        body: _schemas.TranscriptSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSearchResponse:
        """Search resources.

        POST /api/v2/speechandtextanalytics/transcripts/search
        OAuth Scopes: analytics, analytics:readonly, speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ANY): analytics:conversationDetail:view, analytics:transcriptcontent:search, recording:recording:view, recording:recordingSegment:view, speechAndTextAnalytics:data:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-transcripts-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/transcripts/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_translations_languages(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranslateSupportedLanguageList:
        """Get supported translation languages

        GET /api/v2/speechandtextanalytics/translations/languages
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:translation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-translations-languages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/translations/languages',
            headers=headers,
            timeout=timeout,
        )

    def get_speechandtextanalytics_translations_language_conversation(
        self,
        *,
        language_id: str,
        conversation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommunicationTranslationList:
        """Translate a single interaction recording (or an email conversation)

        GET /api/v2/speechandtextanalytics/translations/languages/{languageId}/conversations/{conversationId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:translation:view
        Query params: communicationId, recordingId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-translations-languages--languageId--conversations--conversationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/translations/languages/{languageId}/conversations/{conversationId}',
            path_params={'languageId': language_id, 'conversationId': conversation_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncSpeechTextAnalyticsApi:
    """Asynchronous Speech & Text Analytics API (70 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_speechandtextanalytics_categories(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoriesEntityListing:
        """Get the list of Speech and Text Analytics categories

        GET /api/v2/speechandtextanalytics/categories
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:category:view
        Query params: pageSize, pageNumber, name, sortOrder, sortBy, ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-categories
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/categories',
            query=query,
            query_collection_formats={'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_categories(
        self,
        *,
        body: _schemas.CategoryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaCategory | _schemas.CategoryRequest:
        """Create new Speech & Text Analytics category

        POST /api/v2/speechandtextanalytics/categories
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:category:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-categories
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/categories',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_category(
        self,
        *,
        category_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaCategory:
        """Get a Speech & Text Analytics Category by ID

        GET /api/v2/speechandtextanalytics/categories/{categoryId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:category:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-categories--categoryId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/categories/{categoryId}',
            path_params={'categoryId': category_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_speechandtextanalytics_category(
        self,
        *,
        category_id: str,
        body: _schemas.CategoryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.StaCategory:
        """Update a Speech & Text Analytics category by ID

        PUT /api/v2/speechandtextanalytics/categories/{categoryId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:category:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-categories--categoryId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/categories/{categoryId}',
            path_params={'categoryId': category_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_speechandtextanalytics_category(
        self,
        *,
        category_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Speech & Text Analytics category by ID

        DELETE /api/v2/speechandtextanalytics/categories/{categoryId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:category:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-categories--categoryId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/categories/{categoryId}',
            path_params={'categoryId': category_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_conversation(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationMetrics:
        """Get Speech and Text Analytics for a specific conversation

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): recording:recording:view, speechAndTextAnalytics:data:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_conversation_categories(
        self,
        *,
        conversation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConversationCategoriesEntityListing:
        """Get the list of detected Speech and Text Analytics categories of conversation

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}/categories
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:data:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--categories
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}/categories',
            path_params={'conversationId': conversation_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_conversation_communication_transcriptoutline(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptOutlineResponse:
        """Get the transcript outline for a specific conversation and communication.

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcriptoutline
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:aiOutline:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--communications--communicationId--transcriptoutline
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcriptoutline',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_conversation_communication_transcripturl(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptUrl:
        """Get the pre-signed S3 URL for the transcript of a specific communication of a conversation

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcripturl
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): recording:recording:view, speechAndTextAnalytics:data:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--communications--communicationId--transcripturl
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcripturl',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_conversation_communication_transcripturls(
        self,
        *,
        conversation_id: str,
        communication_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranscriptUrls:
        """Get the list of pre-signed S3 URL for the transcripts of a specific communication of a conversation

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcripturls
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ANY): recording:recording:view, recording:recordingSegment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--communications--communicationId--transcripturls
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}/communications/{communicationId}/transcripturls',
            path_params={'conversationId': conversation_id, 'communicationId': communication_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_conversation_sentiments(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SentimentData:
        """Get sentiment data

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}/sentiments
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:sentimentData:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--sentiments
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}/sentiments',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_conversation_summaries(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SpeechTextAnalyticsConversationSummaryListing:
        """Get conversation summaries by conversation id.

        GET /api/v2/speechandtextanalytics/conversations/{conversationId}/summaries
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:aiSummary:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-conversations--conversationId--summaries
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/conversations/{conversationId}/summaries',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_dictionaryfeedback(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DictionaryFeedbackEntityListing:
        """Get the list of Speech & Text Analytics dictionary feedbacks

        GET /api/v2/speechandtextanalytics/dictionaryfeedback
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:dictionaryterm:view
        Query params: dialect, transcriptionEngine, nextPage, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-dictionaryfeedback
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/dictionaryfeedback',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_dictionaryfeedback(
        self,
        *,
        body: _schemas.DictionaryFeedback | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DictionaryFeedback:
        """Create a Speech & Text Analytics DictionaryFeedback

        POST /api/v2/speechandtextanalytics/dictionaryfeedback
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:dictionaryterm:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-dictionaryfeedback
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/dictionaryfeedback',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_dictionaryfeedback_dictionary_feedback_id(
        self,
        *,
        dictionary_feedback_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DictionaryFeedback:
        """Get a Speech & Text Analytics dictionary feedback by id

        GET /api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:dictionaryterm:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-dictionaryfeedback--dictionaryFeedbackId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}',
            path_params={'dictionaryFeedbackId': dictionary_feedback_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_speechandtextanalytics_dictionaryfeedback_dictionary_feedback_id(
        self,
        *,
        dictionary_feedback_id: str,
        body: _schemas.DictionaryFeedback | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DictionaryFeedback:
        """Update existing Speech & Text Analytics dictionary feedback by id

        PUT /api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:dictionaryterm:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-dictionaryfeedback--dictionaryFeedbackId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}',
            path_params={'dictionaryFeedbackId': dictionary_feedback_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_speechandtextanalytics_dictionaryfeedback_dictionary_feedback_id(
        self,
        *,
        dictionary_feedback_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Speech & Text Analytics DictionaryFeedback by Id

        DELETE /api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:dictionaryterm:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-dictionaryfeedback--dictionaryFeedbackId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/dictionaryfeedback/{dictionaryFeedbackId}',
            path_params={'dictionaryFeedbackId': dictionary_feedback_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_programs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramsEntityListing:
        """Get the list of Speech & Text Analytics programs

        GET /api/v2/speechandtextanalytics/programs
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Query params: nextPage, pageSize, state, name, ids, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs',
            query=query,
            query_collection_formats={'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_programs(
        self,
        *,
        body: _schemas.ProgramRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Program:
        """Create new Speech & Text Analytics program

        POST /api/v2/speechandtextanalytics/programs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-programs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/programs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_programs_general_jobs(
        self,
        *,
        body: _schemas.GeneralProgramJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GeneralProgramJob:
        """Create new Speech & Text Analytics general program job

        POST /api/v2/speechandtextanalytics/programs/general/jobs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:add, speechAndTextAnalytics:program:edit, speechAndTextAnalytics:topic:add, speechAndTextAnalytics:topic:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-programs-general-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/programs/general/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_programs_general_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GeneralProgramJob:
        """Get a Speech & Text Analytics general program job by id

        GET /api/v2/speechandtextanalytics/programs/general/jobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:add, speechAndTextAnalytics:program:edit, speechAndTextAnalytics:topic:add, speechAndTextAnalytics:topic:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-general-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/general/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_programs_mappings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicsDefinitionsProgramsMappingsEntityListing:
        """Get the list of Speech & Text Analytics programs mappings to queues and flows

        GET /api/v2/speechandtextanalytics/programs/mappings
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Query params: nextPage, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-mappings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/mappings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_programs_publishjobs(
        self,
        *,
        body: _schemas.ProgramJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramJob:
        """Create new Speech & Text Analytics publish programs job

        POST /api/v2/speechandtextanalytics/programs/publishjobs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-programs-publishjobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/programs/publishjobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_programs_publishjob(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramJob:
        """Get a Speech & Text Analytics publish programs job by id

        GET /api/v2/speechandtextanalytics/programs/publishjobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-publishjobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/publishjobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_programs_settings_insights(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramInsightsSettingsEntityListing:
        """Get the list of program AI Insights settings for the organization

        GET /api/v2/speechandtextanalytics/programs/settings/insights
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:insightsSettings:view, speechAndTextAnalytics:program:view
        Query params: pageSize, pageNumber, programIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-settings-insights
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/settings/insights',
            query=query,
            query_collection_formats={'programIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_programs_settings_processing(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramProcessingSettingsEntityListing:
        """Get the list of program processing settings for the organization

        GET /api/v2/speechandtextanalytics/programs/settings/processing
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:processingSettings:view, speechAndTextAnalytics:program:view
        Query params: pageSize, pageNumber, programIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-settings-processing
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/settings/processing',
            query=query,
            query_collection_formats={'programIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_programs_topiclinks_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramTopicLinksJob:
        """Get a Speech & Text Analytics program-topic links job by id

        GET /api/v2/speechandtextanalytics/programs/topiclinks/jobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-topiclinks-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/topiclinks/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_programs_transcriptionengines_dialects(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SupportedDialectsEntityListing:
        """Get supported dialects for each transcription engine

        GET /api/v2/speechandtextanalytics/programs/transcriptionengines/dialects
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-transcriptionengines-dialects
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/transcriptionengines/dialects',
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_programs_unpublished(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnpublishedProgramsEntityListing:
        """Get the list of Speech & Text Analytics unpublished programs

        GET /api/v2/speechandtextanalytics/programs/unpublished
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Query params: nextPage, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs-unpublished
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/unpublished',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_program(
        self,
        *,
        program_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Program:
        """Get a Speech & Text Analytics program by id

        GET /api/v2/speechandtextanalytics/programs/{programId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/{programId}',
            path_params={'programId': program_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_speechandtextanalytics_program(
        self,
        *,
        program_id: str,
        body: _schemas.ProgramRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Program:
        """Update existing Speech & Text Analytics program

        PUT /api/v2/speechandtextanalytics/programs/{programId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-programs--programId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/programs/{programId}',
            path_params={'programId': program_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_speechandtextanalytics_program(
        self,
        *,
        program_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DeleteProgramResponse | None:
        """Delete a Speech & Text Analytics program by id

        DELETE /api/v2/speechandtextanalytics/programs/{programId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:delete
        Query params: forceDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-programs--programId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/programs/{programId}',
            path_params={'programId': program_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_program_mappings(
        self,
        *,
        program_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicsDefinitionsProgramMappings:
        """Get Speech & Text Analytics program mappings to queues and flows by id

        GET /api/v2/speechandtextanalytics/programs/{programId}/mappings
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId--mappings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/{programId}/mappings',
            path_params={'programId': program_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_speechandtextanalytics_program_mappings(
        self,
        *,
        program_id: str,
        body: _schemas.ProgramMappingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicsDefinitionsProgramMappings:
        """Set Speech & Text Analytics program mappings to queues and flows

        PUT /api/v2/speechandtextanalytics/programs/{programId}/mappings
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-programs--programId--mappings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/programs/{programId}/mappings',
            path_params={'programId': program_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_program_settings_insights(
        self,
        *,
        program_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramInsightsSettings:
        """Get AI Insights settings of a program

        GET /api/v2/speechandtextanalytics/programs/{programId}/settings/insights
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:insightsSettings:view, speechAndTextAnalytics:program:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId--settings-insights
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/{programId}/settings/insights',
            path_params={'programId': program_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_speechandtextanalytics_program_settings_insights(
        self,
        *,
        program_id: str,
        body: _schemas.InsightsSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramInsightsSettings:
        """Update AI Insights settings of a program

        PUT /api/v2/speechandtextanalytics/programs/{programId}/settings/insights
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:insightsSettings:edit, speechAndTextAnalytics:program:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-programs--programId--settings-insights
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/programs/{programId}/settings/insights',
            path_params={'programId': program_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_program_settings_processing(
        self,
        *,
        program_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramProcessingSettings:
        """Get program processing settings

        GET /api/v2/speechandtextanalytics/programs/{programId}/settings/processing
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:processingSettings:view, speechAndTextAnalytics:program:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId--settings-processing
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/{programId}/settings/processing',
            path_params={'programId': program_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_speechandtextanalytics_program_settings_processing(
        self,
        *,
        program_id: str,
        body: _schemas.ProcessingSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramProcessingSettingsPatchResponse:
        """Update program processing settings

        PATCH /api/v2/speechandtextanalytics/programs/{programId}/settings/processing
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:processingSettings:edit, speechAndTextAnalytics:program:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-speechandtextanalytics-programs--programId--settings-processing
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/speechandtextanalytics/programs/{programId}/settings/processing',
            path_params={'programId': program_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_program_transcriptionengines(
        self,
        *,
        program_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramTranscriptionEngines:
        """Get transcription engine settings of a program

        GET /api/v2/speechandtextanalytics/programs/{programId}/transcriptionengines
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:program:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-programs--programId--transcriptionengines
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/programs/{programId}/transcriptionengines',
            path_params={'programId': program_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_speechandtextanalytics_program_transcriptionengines(
        self,
        *,
        program_id: str,
        body: _schemas.TranscriptionEnginesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ProgramTranscriptionEngines:
        """Update transcription engine settings of a program

        PUT /api/v2/speechandtextanalytics/programs/{programId}/transcriptionengines
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:program:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-programs--programId--transcriptionengines
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/programs/{programId}/transcriptionengines',
            path_params={'programId': program_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_reprocessing_jobs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReprocessJobEntityListingResponse:
        """Get the list of Speech & Text Analytics reprocess jobs

        GET /api/v2/speechandtextanalytics/reprocessing/jobs
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:view
        Query params: pageSize, pageNumber, sortOrder, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-reprocessing-jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/reprocessing/jobs',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_reprocessing_jobs(
        self,
        *,
        body: _schemas.CreateReprocessJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReprocessJobResponse:
        """Create a Speech & Text Analytics reprocess job.

        POST /api/v2/speechandtextanalytics/reprocessing/jobs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-reprocessing-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/reprocessing/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_reprocessing_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReprocessJobResponse:
        """Get a Speech & Text Analytics reprocess job by id

        GET /api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-reprocessing-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_speechandtextanalytics_reprocessing_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Speech & Text Analytics Reprocessing job by Id

        DELETE /api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-reprocessing-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_reprocessing_job_interactions(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReprocessInteractionsByJobIdResponse:
        """Get a Speech & Text Analytics Reprocessing interactions statuses by job id

        GET /api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}/interactions
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:reprocessInteractions:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-reprocessing-jobs--jobId--interactions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/reprocessing/jobs/{jobId}/interactions',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_sentiment_dialects(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EntityListing:
        """Get the list of Speech & Text Analytics sentiment supported dialects

        GET /api/v2/speechandtextanalytics/sentiment/dialects
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-sentiment-dialects
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/sentiment/dialects',
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_sentimentfeedback(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SentimentFeedbackEntityListing:
        """Get the list of Speech & Text Analytics SentimentFeedback

        GET /api/v2/speechandtextanalytics/sentimentfeedback
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:feedback:view
        Query params: dialect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-sentimentfeedback
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/sentimentfeedback',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_sentimentfeedback(
        self,
        *,
        body: _schemas.SentimentFeedback | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SentimentFeedback:
        """Create a Speech & Text Analytics SentimentFeedback

        POST /api/v2/speechandtextanalytics/sentimentfeedback
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:feedback:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-sentimentfeedback
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/sentimentfeedback',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_speechandtextanalytics_sentimentfeedback(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete All Speech & Text Analytics SentimentFeedback

        DELETE /api/v2/speechandtextanalytics/sentimentfeedback
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:feedback:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-sentimentfeedback
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/sentimentfeedback',
            headers=headers,
            timeout=timeout,
        )

    async def delete_speechandtextanalytics_sentimentfeedback_sentiment_feedback_id(
        self,
        *,
        sentiment_feedback_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Speech & Text Analytics SentimentFeedback by Id

        DELETE /api/v2/speechandtextanalytics/sentimentfeedback/{sentimentFeedbackId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:feedback:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-sentimentfeedback--sentimentFeedbackId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/sentimentfeedback/{sentimentFeedbackId}',
            path_params={'sentimentFeedbackId': sentiment_feedback_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SpeechTextAnalyticsSettingsResponse:
        """Get Speech And Text Analytics Settings

        GET /api/v2/speechandtextanalytics/settings
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_speechandtextanalytics_settings(
        self,
        *,
        body: _schemas.SpeechTextAnalyticsSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SpeechTextAnalyticsSettingsResponse:
        """Update Speech And Text Analytics Settings

        PUT /api/v2/speechandtextanalytics/settings
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_speechandtextanalytics_settings(
        self,
        *,
        body: _schemas.SpeechTextAnalyticsSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SpeechTextAnalyticsSettingsResponse:
        """Patch Speech And Text Analytics Settings

        PATCH /api/v2/speechandtextanalytics/settings
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-speechandtextanalytics-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/speechandtextanalytics/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_topics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicsEntityListing:
        """Get the list of Speech & Text Analytics topics

        GET /api/v2/speechandtextanalytics/topics
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:view
        Query params: nextPage, pageSize, pageNumber, state, name, ids, dialects, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics',
            query=query,
            query_collection_formats={'ids': 'multi', 'dialects': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_topics(
        self,
        *,
        body: _schemas.TopicRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Topic:
        """Create new Speech & Text Analytics topic

        POST /api/v2/speechandtextanalytics/topics
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:topic:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-topics
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/topics',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_topics_dialects(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EntityListing:
        """Get list of supported Speech & Text Analytics topics dialects

        GET /api/v2/speechandtextanalytics/topics/dialects
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-dialects
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/dialects',
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_topics_general(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GeneralTopicsEntityListing:
        """Get the Speech & Text Analytics general topics for a given dialect

        GET /api/v2/speechandtextanalytics/topics/general
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:view
        Query params: dialect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-general
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/general',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_topics_general_status(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnifiedGeneralTopicEntityListing:
        """Get the list of general topics from the org and the system with their current status

        GET /api/v2/speechandtextanalytics/topics/general/status
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:view
        Query params: dialect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-general-status
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/general/status',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_topics_generatedphrases_jobs(
        self,
        *,
        body: _schemas.GenAIPhrasesJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GenAIPhrasesJobs:
        """Create new Speech & Text Analytics GenAI topic phrases generation job

        POST /api/v2/speechandtextanalytics/topics/generatedphrases/jobs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:topic:addAIPhrases
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-topics-generatedphrases-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/topics/generatedphrases/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_topics_generatedphrases_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GenAIPhrasesJob:
        """Get a Speech & Text Analytics GenAI phrases job by id

        GET /api/v2/speechandtextanalytics/topics/generatedphrases/jobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:addAIPhrases
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-generatedphrases-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/generatedphrases/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_topics_publishjobs(
        self,
        *,
        body: _schemas.TopicJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicJob:
        """Create new Speech & Text Analytics publish topics job

        POST /api/v2/speechandtextanalytics/topics/publishjobs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:topic:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-topics-publishjobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/topics/publishjobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_topics_publishjob(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TopicJob:
        """Get a Speech & Text Analytics publish topics job by id

        GET /api/v2/speechandtextanalytics/topics/publishjobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:publish
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-publishjobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/publishjobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_topics_testphrase_jobs(
        self,
        *,
        body: _schemas.TestTopicPhraseJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestTopicPhraseJobs:
        """Create new Speech & Text Analytics test topic phrase job

        POST /api/v2/speechandtextanalytics/topics/testphrase/jobs
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:topic:testPhrase
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-topics-testphrase-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/topics/testphrase/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_topics_testphrase_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TestTopicPhraseJob:
        """Get a Speech & Text Analytics test topics phrase job by id

        GET /api/v2/speechandtextanalytics/topics/testphrase/jobs/{jobId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:testPhrase
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics-testphrase-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/testphrase/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_topic(
        self,
        *,
        topic_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Topic:
        """Get a Speech & Text Analytics topic by id

        GET /api/v2/speechandtextanalytics/topics/{topicId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:topic:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-topics--topicId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/topics/{topicId}',
            path_params={'topicId': topic_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_speechandtextanalytics_topic(
        self,
        *,
        topic_id: str,
        body: _schemas.TopicRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Topic:
        """Update existing Speech & Text Analytics topic

        PUT /api/v2/speechandtextanalytics/topics/{topicId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:topic:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-speechandtextanalytics-topics--topicId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/speechandtextanalytics/topics/{topicId}',
            path_params={'topicId': topic_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_speechandtextanalytics_topic(
        self,
        *,
        topic_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Speech & Text Analytics topic by id

        DELETE /api/v2/speechandtextanalytics/topics/{topicId}
        OAuth Scopes: speech-and-text-analytics
        Permissions (ALL): speechAndTextAnalytics:topic:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-speechandtextanalytics-topics--topicId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/speechandtextanalytics/topics/{topicId}',
            path_params={'topicId': topic_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_speechandtextanalytics_transcripts_search(
        self,
        *,
        body: _schemas.TranscriptSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JsonSearchResponse:
        """Search resources.

        POST /api/v2/speechandtextanalytics/transcripts/search
        OAuth Scopes: analytics, analytics:readonly, speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ANY): analytics:conversationDetail:view, analytics:transcriptcontent:search, recording:recording:view, recording:recordingSegment:view, speechAndTextAnalytics:data:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-speechandtextanalytics-transcripts-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/speechandtextanalytics/transcripts/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_translations_languages(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TranslateSupportedLanguageList:
        """Get supported translation languages

        GET /api/v2/speechandtextanalytics/translations/languages
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:translation:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-translations-languages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/translations/languages',
            headers=headers,
            timeout=timeout,
        )

    async def get_speechandtextanalytics_translations_language_conversation(
        self,
        *,
        language_id: str,
        conversation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommunicationTranslationList:
        """Translate a single interaction recording (or an email conversation)

        GET /api/v2/speechandtextanalytics/translations/languages/{languageId}/conversations/{conversationId}
        OAuth Scopes: speech-and-text-analytics, speech-and-text-analytics:readonly
        Permissions (ALL): speechAndTextAnalytics:translation:view
        Query params: communicationId, recordingId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-speechandtextanalytics-translations-languages--languageId--conversations--conversationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/speechandtextanalytics/translations/languages/{languageId}/conversations/{conversationId}',
            path_params={'languageId': language_id, 'conversationId': conversation_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['SpeechTextAnalyticsApi', 'AsyncSpeechTextAnalyticsApi']
