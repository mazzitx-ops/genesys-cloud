"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: AI Studio (ai-studio) — 43 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class AiStudioApi:
    """Synchronous AI Studio API (43 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_agentic_virtualagents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentEntityListing:
        """Get all virtual agents.

        GET /api/v2/agentic/virtualagents
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgent:view
        Query params: name, nameContains, status, sortBy, sortOrder, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_agentic_virtualagents(
        self,
        *,
        body: _schemas.CreateAgenticVirtualAgent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgent:
        """Create a virtual agent.

        POST /api/v2/agentic/virtualagents
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgent:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents
        """
        return self._http.request(
            method='POST',
            path='/api/v2/agentic/virtualagents',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_agentic_virtualagent(
        self,
        *,
        virtual_agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgent:
        """Get virtual agent.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgent:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}',
            path_params={'virtualAgentId': virtual_agent_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_agentic_virtualagent(
        self,
        *,
        virtual_agent_id: str,
        body: _schemas.UpdateAgenticVirtualAgent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgent:
        """Update a virtual agent.

        PATCH /api/v2/agentic/virtualagents/{virtualAgentId}
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-agentic-virtualagents--virtualAgentId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}',
            path_params={'virtualAgentId': virtual_agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_agentic_virtualagent_jobs(
        self,
        *,
        virtual_agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentJob:
        """Start the deletion of a virtualAgent.

        DELETE /api/v2/agentic/virtualagents/{virtualAgentId}/jobs
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-agentic-virtualagents--virtualAgentId--jobs
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/jobs',
            path_params={'virtualAgentId': virtual_agent_id},
            headers=headers,
            timeout=timeout,
        )

    def get_agentic_virtualagent_job(
        self,
        *,
        virtual_agent_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentJob:
        """Get a virtualAgent job.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}/jobs/{jobId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgentJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/jobs/{jobId}',
            path_params={'virtualAgentId': virtual_agent_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_agentic_virtualagent_versions(
        self,
        *,
        virtual_agent_id: str,
        body: _schemas.CreateAgenticVirtualAgentVersion | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersion:
        """Create a virtual agent version.

        POST /api/v2/agentic/virtualagents/{virtualAgentId}/versions
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentVersion:add
        Query params: validateOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents--virtualAgentId--versions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions',
            path_params={'virtualAgentId': virtual_agent_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_agentic_virtualagent_version(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersion:
        """Get a virtual agent version.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgentVersion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_agentic_virtualagent_version(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        body: _schemas.UpdateAgenticVirtualAgentVersion | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersion:
        """Update a virtual agent version.

        PATCH /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentVersion:edit
        Query params: validateOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_agentic_virtualagent_version_jobs(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        body: _schemas.AgenticVirtualAgentVersionPublishJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersionPublishJob:
        """Start the publishing of a virtual agent version.

        POST /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentVersionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId--jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_agentic_virtualagent_version_job(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersionJob:
        """Get the status of the publishing job for this virtual agent version.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs/{jobId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgentVersionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId--jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs/{jobId}',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_all_summaries_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummarySettingsList:
        """Get all email and live summary settings.

        GET /api/v2/conversations/all/summaries/settings
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:summaryConfig:view
        Query params: pageNumber, pageSize, name, sortOrder, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-all-summaries-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/all/summaries/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_emails_summaries_preview(
        self,
        *,
        body: _schemas.EmailSummarySettingWithTranscript | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Trigger summary preview event generation.

        POST /api/v2/conversations/emails/summaries/preview
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryPreview:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails-summaries-preview
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/summaries/preview',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_emails_summaries_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSummarySettingEntityListing:
        """Get all email summary settings.

        GET /api/v2/conversations/emails/summaries/settings
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:summaryConfig:view
        Query params: pageNumber, pageSize, name, sortOrder, language, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails-summaries-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/summaries/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_emails_summaries_settings(
        self,
        *,
        body: _schemas.EmailSummarySetting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSummarySetting:
        """Create an email summary setting.

        POST /api/v2/conversations/emails/summaries/settings
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryConfig:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails-summaries-settings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/summaries/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_emails_summaries_setting(
        self,
        *,
        summary_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSummarySetting:
        """Retrieve an email summary setting.

        GET /api/v2/conversations/emails/summaries/settings/{summarySettingId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:summaryConfig:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails-summaries-settings--summarySettingId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/summaries/settings/{summarySettingId}',
            path_params={'summarySettingId': summary_setting_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_emails_summaries_setting(
        self,
        *,
        summary_setting_id: str,
        body: _schemas.EmailSummarySetting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSummarySetting:
        """Update an email summary setting.

        PUT /api/v2/conversations/emails/summaries/settings/{summarySettingId}
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryConfig:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-emails-summaries-settings--summarySettingId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/emails/summaries/settings/{summarySettingId}',
            path_params={'summarySettingId': summary_setting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_emails_summaries_setting(
        self,
        *,
        summary_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an email summary setting.

        DELETE /api/v2/conversations/emails/summaries/settings/{summarySettingId}
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryConfig:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-emails-summaries-settings--summarySettingId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/emails/summaries/settings/{summarySettingId}',
            path_params={'summarySettingId': summary_setting_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_summaries_preview(
        self,
        *,
        body: _schemas.SummarySettingWithTranscript | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Trigger summary preview event generation.

        POST /api/v2/conversations/summaries/preview
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryPreview:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-summaries-preview
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/summaries/preview',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_summaries_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummarySettingEntityListing:
        """Get all summary settings.

        GET /api/v2/conversations/summaries/settings
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:summaryConfig:view
        Query params: pageNumber, pageSize, name, sortOrder, language, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-summaries-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/summaries/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_conversations_summaries_settings(
        self,
        *,
        body: _schemas.SummarySetting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummarySetting:
        """Create a summary setting.

        POST /api/v2/conversations/summaries/settings
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryConfig:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-summaries-settings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/summaries/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversations_summaries_setting(
        self,
        *,
        summary_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummarySetting:
        """Receive a summary setting.

        GET /api/v2/conversations/summaries/settings/{summarySettingId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:summaryConfig:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-summaries-settings--summarySettingId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/summaries/settings/{summarySettingId}',
            path_params={'summarySettingId': summary_setting_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversations_summaries_setting(
        self,
        *,
        summary_setting_id: str,
        body: _schemas.SummarySetting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummarySetting:
        """Update a summary setting.

        PUT /api/v2/conversations/summaries/settings/{summarySettingId}
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryConfig:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-summaries-settings--summarySettingId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/summaries/settings/{summarySettingId}',
            path_params={'summarySettingId': summary_setting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversations_summaries_setting(
        self,
        *,
        summary_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a summary setting.

        DELETE /api/v2/conversations/summaries/settings/{summarySettingId}
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryConfig:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-summaries-settings--summarySettingId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/summaries/settings/{summarySettingId}',
            path_params={'summarySettingId': summary_setting_id},
            headers=headers,
            timeout=timeout,
        )

    def get_guides(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideEntityListing:
        """Get all guides.

        GET /api/v2/guides
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guide:view
        Query params: name, nameContains, status, sortBy, sortOrder, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides
        """
        return self._http.request(
            method='GET',
            path='/api/v2/guides',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_guides(
        self,
        *,
        body: _schemas.CreateGuide | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Guide:
        """Create a guide.

        POST /api/v2/guides
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guide:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides
        """
        return self._http.request(
            method='POST',
            path='/api/v2/guides',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_guides_jobs(
        self,
        *,
        body: _schemas.GenerateGuideContentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideContentGenerationJob:
        """Start a guide content generation job.

        POST /api/v2/guides/jobs
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/guides/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_guides_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideContentGenerationJob:
        """Get the status of the guide content generation job.

        GET /api/v2/guides/jobs/{jobId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guideJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/guides/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_guides_transcripts_discovery(
        self,
        *,
        body: _schemas.DiscoveryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DiscoveryResponse:
        """Create a discovery job.

        POST /api/v2/guides/transcripts/discovery
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides-transcripts-discovery
        """
        return self._http.request(
            method='POST',
            path='/api/v2/guides/transcripts/discovery',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_guides_transcripts_discovery_snapshot_id(
        self,
        *,
        snapshot_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetDiscoveryResponse:
        """Get the status of a discovery snapshot.

        GET /api/v2/guides/transcripts/discovery/{snapshotId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guideJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides-transcripts-discovery--snapshotId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/guides/transcripts/discovery/{snapshotId}',
            path_params={'snapshotId': snapshot_id},
            headers=headers,
            timeout=timeout,
        )

    def get_guides_transcripts_snapshot_generate(
        self,
        *,
        snapshot_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetGenerationResponse:
        """Get the status of a guide generation job.

        GET /api/v2/guides/transcripts/snapshots/{snapshotId}/generate
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guideJob:view
        Query params: rfcName
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides-transcripts-snapshots--snapshotId--generate
        """
        return self._http.request(
            method='GET',
            path='/api/v2/guides/transcripts/snapshots/{snapshotId}/generate',
            path_params={'snapshotId': snapshot_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_guides_transcripts_snapshot_generate(
        self,
        *,
        snapshot_id: str,
        body: _schemas.GenerateEntryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GenerateEntryResponse:
        """Create a guide generation job.

        POST /api/v2/guides/transcripts/snapshots/{snapshotId}/generate
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides-transcripts-snapshots--snapshotId--generate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/guides/transcripts/snapshots/{snapshotId}/generate',
            path_params={'snapshotId': snapshot_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_guides_uploads(
        self,
        *,
        body: _schemas.UploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Generate presigned URL for uploading a file content to generate guide

        POST /api/v2/guides/uploads
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guide:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides-uploads
        """
        return self._http.request(
            method='POST',
            path='/api/v2/guides/uploads',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_guide(
        self,
        *,
        guide_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Guide:
        """Get guide.

        GET /api/v2/guides/{guideId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guide:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides--guideId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/guides/{guideId}',
            path_params={'guideId': guide_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_guide(
        self,
        *,
        guide_id: str,
        body: _schemas.UpdateGuide | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Guide:
        """Update a guide.

        PATCH /api/v2/guides/{guideId}
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guide:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-guides--guideId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/guides/{guideId}',
            path_params={'guideId': guide_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_guide_jobs(
        self,
        *,
        guide_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideJob:
        """Start the deletion of a guide.

        DELETE /api/v2/guides/{guideId}/jobs
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-guides--guideId--jobs
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/guides/{guideId}/jobs',
            path_params={'guideId': guide_id},
            headers=headers,
            timeout=timeout,
        )

    def get_guide_job(
        self,
        *,
        guide_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideJob:
        """Get the specified guide deletion job.

        GET /api/v2/guides/{guideId}/jobs/{jobId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guideJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides--guideId--jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/guides/{guideId}/jobs/{jobId}',
            path_params={'guideId': guide_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_guide_session_turns(
        self,
        *,
        guide_id: str,
        guide_session_id: str,
        body: _schemas.GuideSessionTurnRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideSessionTurnResponse:
        """Add a turn to a guide session.

        POST /api/v2/guides/{guideId}/sessions/{guideSessionId}/turns
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideSessionTurn:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides--guideId--sessions--guideSessionId--turns
        """
        return self._http.request(
            method='POST',
            path='/api/v2/guides/{guideId}/sessions/{guideSessionId}/turns',
            path_params={'guideId': guide_id, 'guideSessionId': guide_session_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_guide_versions(
        self,
        *,
        guide_id: str,
        body: _schemas.CreateGuideVersion | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideVersion:
        """Create a guide version.

        POST /api/v2/guides/{guideId}/versions
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideVersion:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides--guideId--versions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/guides/{guideId}/versions',
            path_params={'guideId': guide_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_guide_version(
        self,
        *,
        guide_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideVersion:
        """Get a guide version.

        GET /api/v2/guides/{guideId}/versions/{versionId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guideVersion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides--guideId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/guides/{guideId}/versions/{versionId}',
            path_params={'guideId': guide_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_guide_version(
        self,
        *,
        guide_id: str,
        version_id: str,
        body: _schemas.UpdateGuideVersion | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideVersion:
        """Update a guide version.

        PATCH /api/v2/guides/{guideId}/versions/{versionId}
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideVersion:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-guides--guideId--versions--versionId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/guides/{guideId}/versions/{versionId}',
            path_params={'guideId': guide_id, 'versionId': version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_guide_version_jobs(
        self,
        *,
        guide_id: str,
        version_id: str,
        body: _schemas.GuideVersionPublishJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideVersionPublishJob:
        """Start the publishing of a guide version.

        POST /api/v2/guides/{guideId}/versions/{versionId}/jobs
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideVersionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides--guideId--versions--versionId--jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/guides/{guideId}/versions/{versionId}/jobs',
            path_params={'guideId': guide_id, 'versionId': version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_guide_version_job(
        self,
        *,
        guide_id: str,
        version_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideVersionPublishJob:
        """Get the status of the publishing job for this guide version.

        GET /api/v2/guides/{guideId}/versions/{versionId}/jobs/{jobId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guideVersionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides--guideId--versions--versionId--jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/guides/{guideId}/versions/{versionId}/jobs/{jobId}',
            path_params={'guideId': guide_id, 'versionId': version_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncAiStudioApi:
    """Asynchronous AI Studio API (43 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_agentic_virtualagents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentEntityListing:
        """Get all virtual agents.

        GET /api/v2/agentic/virtualagents
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgent:view
        Query params: name, nameContains, status, sortBy, sortOrder, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_agentic_virtualagents(
        self,
        *,
        body: _schemas.CreateAgenticVirtualAgent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgent:
        """Create a virtual agent.

        POST /api/v2/agentic/virtualagents
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgent:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/agentic/virtualagents',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_agentic_virtualagent(
        self,
        *,
        virtual_agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgent:
        """Get virtual agent.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgent:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}',
            path_params={'virtualAgentId': virtual_agent_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_agentic_virtualagent(
        self,
        *,
        virtual_agent_id: str,
        body: _schemas.UpdateAgenticVirtualAgent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgent:
        """Update a virtual agent.

        PATCH /api/v2/agentic/virtualagents/{virtualAgentId}
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgent:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-agentic-virtualagents--virtualAgentId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}',
            path_params={'virtualAgentId': virtual_agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_agentic_virtualagent_jobs(
        self,
        *,
        virtual_agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentJob:
        """Start the deletion of a virtualAgent.

        DELETE /api/v2/agentic/virtualagents/{virtualAgentId}/jobs
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-agentic-virtualagents--virtualAgentId--jobs
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/jobs',
            path_params={'virtualAgentId': virtual_agent_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_agentic_virtualagent_job(
        self,
        *,
        virtual_agent_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentJob:
        """Get a virtualAgent job.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}/jobs/{jobId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgentJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/jobs/{jobId}',
            path_params={'virtualAgentId': virtual_agent_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_agentic_virtualagent_versions(
        self,
        *,
        virtual_agent_id: str,
        body: _schemas.CreateAgenticVirtualAgentVersion | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersion:
        """Create a virtual agent version.

        POST /api/v2/agentic/virtualagents/{virtualAgentId}/versions
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentVersion:add
        Query params: validateOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents--virtualAgentId--versions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions',
            path_params={'virtualAgentId': virtual_agent_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_agentic_virtualagent_version(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersion:
        """Get a virtual agent version.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgentVersion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_agentic_virtualagent_version(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        body: _schemas.UpdateAgenticVirtualAgentVersion | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersion:
        """Update a virtual agent version.

        PATCH /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentVersion:edit
        Query params: validateOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_agentic_virtualagent_version_jobs(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        body: _schemas.AgenticVirtualAgentVersionPublishJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersionPublishJob:
        """Start the publishing of a virtual agent version.

        POST /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs
        OAuth Scopes: agentic-virtualagents
        Permissions (ALL): agentic:virtualAgentVersionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId--jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_agentic_virtualagent_version_job(
        self,
        *,
        virtual_agent_id: str,
        version_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgenticVirtualAgentVersionJob:
        """Get the status of the publishing job for this virtual agent version.

        GET /api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs/{jobId}
        OAuth Scopes: agentic-virtualagents, agentic-virtualagents:readonly
        Permissions (ALL): agentic:virtualAgentVersionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-agentic-virtualagents--virtualAgentId--versions--versionId--jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/agentic/virtualagents/{virtualAgentId}/versions/{versionId}/jobs/{jobId}',
            path_params={'virtualAgentId': virtual_agent_id, 'versionId': version_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_all_summaries_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummarySettingsList:
        """Get all email and live summary settings.

        GET /api/v2/conversations/all/summaries/settings
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:summaryConfig:view
        Query params: pageNumber, pageSize, name, sortOrder, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-all-summaries-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/all/summaries/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_emails_summaries_preview(
        self,
        *,
        body: _schemas.EmailSummarySettingWithTranscript | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Trigger summary preview event generation.

        POST /api/v2/conversations/emails/summaries/preview
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryPreview:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails-summaries-preview
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/summaries/preview',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_emails_summaries_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSummarySettingEntityListing:
        """Get all email summary settings.

        GET /api/v2/conversations/emails/summaries/settings
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:summaryConfig:view
        Query params: pageNumber, pageSize, name, sortOrder, language, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails-summaries-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/summaries/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_emails_summaries_settings(
        self,
        *,
        body: _schemas.EmailSummarySetting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSummarySetting:
        """Create an email summary setting.

        POST /api/v2/conversations/emails/summaries/settings
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryConfig:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-emails-summaries-settings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/emails/summaries/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_emails_summaries_setting(
        self,
        *,
        summary_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSummarySetting:
        """Retrieve an email summary setting.

        GET /api/v2/conversations/emails/summaries/settings/{summarySettingId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:summaryConfig:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-emails-summaries-settings--summarySettingId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/emails/summaries/settings/{summarySettingId}',
            path_params={'summarySettingId': summary_setting_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_emails_summaries_setting(
        self,
        *,
        summary_setting_id: str,
        body: _schemas.EmailSummarySetting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailSummarySetting:
        """Update an email summary setting.

        PUT /api/v2/conversations/emails/summaries/settings/{summarySettingId}
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryConfig:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-emails-summaries-settings--summarySettingId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/emails/summaries/settings/{summarySettingId}',
            path_params={'summarySettingId': summary_setting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_emails_summaries_setting(
        self,
        *,
        summary_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an email summary setting.

        DELETE /api/v2/conversations/emails/summaries/settings/{summarySettingId}
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryConfig:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-emails-summaries-settings--summarySettingId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/emails/summaries/settings/{summarySettingId}',
            path_params={'summarySettingId': summary_setting_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_summaries_preview(
        self,
        *,
        body: _schemas.SummarySettingWithTranscript | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Trigger summary preview event generation.

        POST /api/v2/conversations/summaries/preview
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryPreview:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-summaries-preview
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/summaries/preview',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_summaries_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummarySettingEntityListing:
        """Get all summary settings.

        GET /api/v2/conversations/summaries/settings
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:summaryConfig:view
        Query params: pageNumber, pageSize, name, sortOrder, language, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-summaries-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/summaries/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_conversations_summaries_settings(
        self,
        *,
        body: _schemas.SummarySetting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummarySetting:
        """Create a summary setting.

        POST /api/v2/conversations/summaries/settings
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryConfig:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations-summaries-settings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/summaries/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversations_summaries_setting(
        self,
        *,
        summary_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummarySetting:
        """Receive a summary setting.

        GET /api/v2/conversations/summaries/settings/{summarySettingId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:summaryConfig:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations-summaries-settings--summarySettingId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/summaries/settings/{summarySettingId}',
            path_params={'summarySettingId': summary_setting_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversations_summaries_setting(
        self,
        *,
        summary_setting_id: str,
        body: _schemas.SummarySetting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SummarySetting:
        """Update a summary setting.

        PUT /api/v2/conversations/summaries/settings/{summarySettingId}
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryConfig:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations-summaries-settings--summarySettingId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/summaries/settings/{summarySettingId}',
            path_params={'summarySettingId': summary_setting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversations_summaries_setting(
        self,
        *,
        summary_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a summary setting.

        DELETE /api/v2/conversations/summaries/settings/{summarySettingId}
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:summaryConfig:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations-summaries-settings--summarySettingId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/summaries/settings/{summarySettingId}',
            path_params={'summarySettingId': summary_setting_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_guides(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideEntityListing:
        """Get all guides.

        GET /api/v2/guides
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guide:view
        Query params: name, nameContains, status, sortBy, sortOrder, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/guides',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_guides(
        self,
        *,
        body: _schemas.CreateGuide | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Guide:
        """Create a guide.

        POST /api/v2/guides
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guide:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/guides',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_guides_jobs(
        self,
        *,
        body: _schemas.GenerateGuideContentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideContentGenerationJob:
        """Start a guide content generation job.

        POST /api/v2/guides/jobs
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/guides/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_guides_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideContentGenerationJob:
        """Get the status of the guide content generation job.

        GET /api/v2/guides/jobs/{jobId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guideJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/guides/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_guides_transcripts_discovery(
        self,
        *,
        body: _schemas.DiscoveryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DiscoveryResponse:
        """Create a discovery job.

        POST /api/v2/guides/transcripts/discovery
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides-transcripts-discovery
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/guides/transcripts/discovery',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_guides_transcripts_discovery_snapshot_id(
        self,
        *,
        snapshot_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetDiscoveryResponse:
        """Get the status of a discovery snapshot.

        GET /api/v2/guides/transcripts/discovery/{snapshotId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guideJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides-transcripts-discovery--snapshotId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/guides/transcripts/discovery/{snapshotId}',
            path_params={'snapshotId': snapshot_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_guides_transcripts_snapshot_generate(
        self,
        *,
        snapshot_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetGenerationResponse:
        """Get the status of a guide generation job.

        GET /api/v2/guides/transcripts/snapshots/{snapshotId}/generate
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guideJob:view
        Query params: rfcName
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides-transcripts-snapshots--snapshotId--generate
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/guides/transcripts/snapshots/{snapshotId}/generate',
            path_params={'snapshotId': snapshot_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_guides_transcripts_snapshot_generate(
        self,
        *,
        snapshot_id: str,
        body: _schemas.GenerateEntryRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GenerateEntryResponse:
        """Create a guide generation job.

        POST /api/v2/guides/transcripts/snapshots/{snapshotId}/generate
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides-transcripts-snapshots--snapshotId--generate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/guides/transcripts/snapshots/{snapshotId}/generate',
            path_params={'snapshotId': snapshot_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_guides_uploads(
        self,
        *,
        body: _schemas.UploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Generate presigned URL for uploading a file content to generate guide

        POST /api/v2/guides/uploads
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guide:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides-uploads
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/guides/uploads',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_guide(
        self,
        *,
        guide_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Guide:
        """Get guide.

        GET /api/v2/guides/{guideId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guide:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides--guideId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/guides/{guideId}',
            path_params={'guideId': guide_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_guide(
        self,
        *,
        guide_id: str,
        body: _schemas.UpdateGuide | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Guide:
        """Update a guide.

        PATCH /api/v2/guides/{guideId}
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guide:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-guides--guideId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/guides/{guideId}',
            path_params={'guideId': guide_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_guide_jobs(
        self,
        *,
        guide_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideJob:
        """Start the deletion of a guide.

        DELETE /api/v2/guides/{guideId}/jobs
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-guides--guideId--jobs
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/guides/{guideId}/jobs',
            path_params={'guideId': guide_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_guide_job(
        self,
        *,
        guide_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideJob:
        """Get the specified guide deletion job.

        GET /api/v2/guides/{guideId}/jobs/{jobId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guideJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides--guideId--jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/guides/{guideId}/jobs/{jobId}',
            path_params={'guideId': guide_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_guide_session_turns(
        self,
        *,
        guide_id: str,
        guide_session_id: str,
        body: _schemas.GuideSessionTurnRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideSessionTurnResponse:
        """Add a turn to a guide session.

        POST /api/v2/guides/{guideId}/sessions/{guideSessionId}/turns
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideSessionTurn:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides--guideId--sessions--guideSessionId--turns
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/guides/{guideId}/sessions/{guideSessionId}/turns',
            path_params={'guideId': guide_id, 'guideSessionId': guide_session_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_guide_versions(
        self,
        *,
        guide_id: str,
        body: _schemas.CreateGuideVersion | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideVersion:
        """Create a guide version.

        POST /api/v2/guides/{guideId}/versions
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideVersion:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides--guideId--versions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/guides/{guideId}/versions',
            path_params={'guideId': guide_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_guide_version(
        self,
        *,
        guide_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideVersion:
        """Get a guide version.

        GET /api/v2/guides/{guideId}/versions/{versionId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guideVersion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides--guideId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/guides/{guideId}/versions/{versionId}',
            path_params={'guideId': guide_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_guide_version(
        self,
        *,
        guide_id: str,
        version_id: str,
        body: _schemas.UpdateGuideVersion | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideVersion:
        """Update a guide version.

        PATCH /api/v2/guides/{guideId}/versions/{versionId}
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideVersion:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-guides--guideId--versions--versionId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/guides/{guideId}/versions/{versionId}',
            path_params={'guideId': guide_id, 'versionId': version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_guide_version_jobs(
        self,
        *,
        guide_id: str,
        version_id: str,
        body: _schemas.GuideVersionPublishJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideVersionPublishJob:
        """Start the publishing of a guide version.

        POST /api/v2/guides/{guideId}/versions/{versionId}/jobs
        OAuth Scopes: ai-studio
        Permissions (ALL): aiStudio:guideVersionJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-guides--guideId--versions--versionId--jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/guides/{guideId}/versions/{versionId}/jobs',
            path_params={'guideId': guide_id, 'versionId': version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_guide_version_job(
        self,
        *,
        guide_id: str,
        version_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuideVersionPublishJob:
        """Get the status of the publishing job for this guide version.

        GET /api/v2/guides/{guideId}/versions/{versionId}/jobs/{jobId}
        OAuth Scopes: ai-studio, ai-studio:readonly
        Permissions (ALL): aiStudio:guideVersionJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-guides--guideId--versions--versionId--jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/guides/{guideId}/versions/{versionId}/jobs/{jobId}',
            path_params={'guideId': guide_id, 'versionId': version_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['AiStudioApi', 'AsyncAiStudioApi']
