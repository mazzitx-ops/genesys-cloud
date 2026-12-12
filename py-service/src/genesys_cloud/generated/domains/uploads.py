"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Uploads (uploads) — 11 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class UploadsApi:
    """Synchronous Uploads API (11 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_gamification_contests_uploads_prizeimages(
        self,
        *,
        body: _schemas.GamificationContestPrizeImageUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Generates pre-signed URL to upload a prize image for gamification contests

        POST /api/v2/gamification/contests/uploads/prizeimages
        OAuth Scopes: gamification
        Permissions (ALL): gamification:contestPrizeImage:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-contests-uploads-prizeimages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/gamification/contests/uploads/prizeimages',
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

    def post_integrations_action_draft_function_upload(
        self,
        *,
        action_id: str,
        body: _schemas.FunctionUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FunctionUploadResponse:
        """Create upload presigned URL for draft function package file.

        POST /api/v2/integrations/actions/{actionId}/draft/function/upload
        OAuth Scopes: upload
        Permissions (ANY): integrations:actionFunction:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft-function-upload
        """
        return self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/draft/function/upload',
            path_params={'actionId': action_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_documentuploads(
        self,
        *,
        body: _schemas.UploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates a presigned URL for uploading a knowledge import file with a set of documents

        POST /api/v2/knowledge/documentuploads
        OAuth Scopes: upload
        Permissions (ALL): knowledge:document:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-documentuploads
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/documentuploads',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_uploads_urls_jobs(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.CreateUploadSourceUrlJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateUploadSourceUrlJobResponse:
        """Create content upload from URL job

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:uploadSourceUrlJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--uploads-urls-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_uploads_urls_job(
        self,
        *,
        knowledge_base_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetUploadSourceUrlJobStatusResponse:
        """Get content upload from URL job status

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs/{jobId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:uploadSourceUrlJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--uploads-urls-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs/{jobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_languageunderstanding_miner_uploads(
        self,
        *,
        miner_id: str,
        body: _schemas.Empty | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates a presigned URL for uploading a chat corpus which will be used for mining by intent miner

        POST /api/v2/languageunderstanding/miners/{minerId}/uploads
        OAuth Scopes: upload
        Permissions (ALL): languageUnderstanding:miner:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-miners--minerId--uploads
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/miners/{minerId}/uploads',
            path_params={'minerId': miner_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_uploads_learning_coverart(
        self,
        *,
        body: _schemas.LearningCoverArtUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Generates pre-signed URL to upload cover art for learning modules

        POST /api/v2/uploads/learning/coverart
        OAuth Scopes: upload
        Permissions (ALL): learning:coverart:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-uploads-learning-coverart
        """
        return self._http.request(
            method='POST',
            path='/api/v2/uploads/learning/coverart',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_uploads_publicassets_images(
        self,
        *,
        body: _schemas.UploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates presigned url for uploading a public asset image

        POST /api/v2/uploads/publicassets/images
        OAuth Scopes: upload
        Permissions (ALL): uploads:publicasset:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-uploads-publicassets-images
        """
        return self._http.request(
            method='POST',
            path='/api/v2/uploads/publicassets/images',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_uploads_recordings(
        self,
        *,
        body: _schemas.UploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates presigned url for uploading a recording file

        POST /api/v2/uploads/recordings
        OAuth Scopes: upload
        Permissions (ALL): recording:recording:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-uploads-recordings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/uploads/recordings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_uploads_workforcemanagement_historicaldata_csv(
        self,
        *,
        body: _schemas.UploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates presigned url for uploading WFM historical data file. Requires data in csv format.

        POST /api/v2/uploads/workforcemanagement/historicaldata/csv
        OAuth Scopes: upload
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-uploads-workforcemanagement-historicaldata-csv
        """
        return self._http.request(
            method='POST',
            path='/api/v2/uploads/workforcemanagement/historicaldata/csv',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncUploadsApi:
    """Asynchronous Uploads API (11 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_gamification_contests_uploads_prizeimages(
        self,
        *,
        body: _schemas.GamificationContestPrizeImageUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Generates pre-signed URL to upload a prize image for gamification contests

        POST /api/v2/gamification/contests/uploads/prizeimages
        OAuth Scopes: gamification
        Permissions (ALL): gamification:contestPrizeImage:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-gamification-contests-uploads-prizeimages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/gamification/contests/uploads/prizeimages',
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

    async def post_integrations_action_draft_function_upload(
        self,
        *,
        action_id: str,
        body: _schemas.FunctionUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FunctionUploadResponse:
        """Create upload presigned URL for draft function package file.

        POST /api/v2/integrations/actions/{actionId}/draft/function/upload
        OAuth Scopes: upload
        Permissions (ANY): integrations:actionFunction:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-integrations-actions--actionId--draft-function-upload
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/integrations/actions/{actionId}/draft/function/upload',
            path_params={'actionId': action_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_documentuploads(
        self,
        *,
        body: _schemas.UploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates a presigned URL for uploading a knowledge import file with a set of documents

        POST /api/v2/knowledge/documentuploads
        OAuth Scopes: upload
        Permissions (ALL): knowledge:document:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-documentuploads
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/documentuploads',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_uploads_urls_jobs(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.CreateUploadSourceUrlJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateUploadSourceUrlJobResponse:
        """Create content upload from URL job

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:uploadSourceUrlJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--uploads-urls-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_uploads_urls_job(
        self,
        *,
        knowledge_base_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetUploadSourceUrlJobStatusResponse:
        """Get content upload from URL job status

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs/{jobId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:uploadSourceUrlJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--uploads-urls-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/uploads/urls/jobs/{jobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_languageunderstanding_miner_uploads(
        self,
        *,
        miner_id: str,
        body: _schemas.Empty | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates a presigned URL for uploading a chat corpus which will be used for mining by intent miner

        POST /api/v2/languageunderstanding/miners/{minerId}/uploads
        OAuth Scopes: upload
        Permissions (ALL): languageUnderstanding:miner:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languageunderstanding-miners--minerId--uploads
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languageunderstanding/miners/{minerId}/uploads',
            path_params={'minerId': miner_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_uploads_learning_coverart(
        self,
        *,
        body: _schemas.LearningCoverArtUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Generates pre-signed URL to upload cover art for learning modules

        POST /api/v2/uploads/learning/coverart
        OAuth Scopes: upload
        Permissions (ALL): learning:coverart:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-uploads-learning-coverart
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/uploads/learning/coverart',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_uploads_publicassets_images(
        self,
        *,
        body: _schemas.UploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates presigned url for uploading a public asset image

        POST /api/v2/uploads/publicassets/images
        OAuth Scopes: upload
        Permissions (ALL): uploads:publicasset:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-uploads-publicassets-images
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/uploads/publicassets/images',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_uploads_recordings(
        self,
        *,
        body: _schemas.UploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates presigned url for uploading a recording file

        POST /api/v2/uploads/recordings
        OAuth Scopes: upload
        Permissions (ALL): recording:recording:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-uploads-recordings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/uploads/recordings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_uploads_workforcemanagement_historicaldata_csv(
        self,
        *,
        body: _schemas.UploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates presigned url for uploading WFM historical data file. Requires data in csv format.

        POST /api/v2/uploads/workforcemanagement/historicaldata/csv
        OAuth Scopes: upload
        Permissions (ALL): wfm:historicalData:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-uploads-workforcemanagement-historicaldata-csv
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/uploads/workforcemanagement/historicaldata/csv',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['UploadsApi', 'AsyncUploadsApi']
