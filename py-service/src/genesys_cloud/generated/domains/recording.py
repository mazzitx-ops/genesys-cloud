"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Recording (recording) — 59 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class RecordingApi:
    """Synchronous Recording API (59 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_conversation_recordingmetadata(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.RecordingMetadata]:
        """Get recording metadata for a conversation. Does not return playable media nor system annotations. Bookmark annotations will be excluded if either recording:recording:view or recording:annotation:view permission is missing.

        GET /api/v2/conversations/{conversationId}/recordingmetadata
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordingmetadata
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/recordingmetadata',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_recordingmetadata_recording_id(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingMetadata:
        """Get metadata for a specific recording. Does not return playable media. Bookmark annotations will be excluded if either recording:recording:view or recording:annotation:view permission is missing.

        GET /api/v2/conversations/{conversationId}/recordingmetadata/{recordingId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordingmetadata--recordingId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/recordingmetadata/{recordingId}',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id},
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_recordings(
        self,
        *,
        conversation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.Recording] | None:
        """Get all of a Conversation's Recordings.

        GET /api/v2/conversations/{conversationId}/recordings
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Query params: maxWaitMs, formatId, mediaFormats, locale, includePauseAnnotationsForScreenRecordings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/recordings',
            path_params={'conversationId': conversation_id},
            query=query,
            query_collection_formats={'mediaFormats': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_recording(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recording:
        """Gets a specific recording.

        GET /api/v2/conversations/{conversationId}/recordings/{recordingId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Query params: formatId, emailFormatId, chatFormatId, messageFormatId, download, fileName, locale, mediaFormats
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordings--recordingId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id},
            query=query,
            query_collection_formats={'mediaFormats': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_conversation_recording(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        body: _schemas.Recording | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recording:
        """Updates the retention records on a recording.

        PUT /api/v2/conversations/{conversationId}/recordings/{recordingId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:recording:editRetention, recording:recording:restore, recording:recording:view, recording:screenRecording:editRetention, recording:screenRecording:restore, recording:screenRecording:view, recording:snippetRecording:editRetention, recording:snippetRecording:restore, recording:snippetRecording:view
        Query params: clearExport
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--recordings--recordingId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_recording_annotations(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.Annotation]:
        """Get annotations for recording

        GET /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:annotation:view, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordings--recordingId--annotations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id},
            headers=headers,
            timeout=timeout,
        )

    def post_conversation_recording_annotations(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        body: _schemas.Annotation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Annotation:
        """Create annotation

        POST /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations
        OAuth Scopes: recordings
        Permissions (ANY): recording:annotation:add, recording:annotation:edit, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--recordings--recordingId--annotations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_conversation_recording_annotation(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        annotation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Annotation:
        """Get annotation

        GET /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:annotation:view, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordings--recordingId--annotations--annotationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id, 'annotationId': annotation_id},
            headers=headers,
            timeout=timeout,
        )

    def put_conversation_recording_annotation(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        annotation_id: str,
        body: _schemas.Annotation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Annotation:
        """Update annotation

        PUT /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:annotation:add, recording:annotation:edit, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--recordings--recordingId--annotations--annotationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id, 'annotationId': annotation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_conversation_recording_annotation(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        annotation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete annotation

        DELETE /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:annotation:delete, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--recordings--recordingId--annotations--annotationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id, 'annotationId': annotation_id},
            headers=headers,
            timeout=timeout,
        )

    def get_orphanrecordings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrphanRecordingListing:
        """Gets all orphan recordings. When querying without 'hasConversation = true', the results are capped at 500 orphan recordings

        GET /api/v2/orphanrecordings
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): recording:orphan:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, hasConversation, media
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orphanrecordings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orphanrecordings',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_orphanrecording(
        self,
        *,
        orphan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrphanRecording:
        """Gets a single orphan recording

        GET /api/v2/orphanrecordings/{orphanId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): recording:orphan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orphanrecordings--orphanId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orphanrecordings/{orphanId}',
            path_params={'orphanId': orphan_id},
            headers=headers,
            timeout=timeout,
        )

    def put_orphanrecording(
        self,
        *,
        orphan_id: str,
        body: _schemas.OrphanUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recording:
        """Updates an orphan recording to a regular recording with retention values

        PUT /api/v2/orphanrecordings/{orphanId}
        OAuth Scopes: quality
        Permissions (ANY): recording:orphan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orphanrecordings--orphanId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/orphanrecordings/{orphanId}',
            path_params={'orphanId': orphan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_orphanrecording(
        self,
        *,
        orphan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrphanRecording:
        """Deletes a single orphan recording

        DELETE /api/v2/orphanrecordings/{orphanId}
        OAuth Scopes: quality
        Permissions (ANY): recording:orphan:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orphanrecordings--orphanId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/orphanrecordings/{orphanId}',
            path_params={'orphanId': orphan_id},
            headers=headers,
            timeout=timeout,
        )

    def get_orphanrecording_media(
        self,
        *,
        orphan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recording | None:
        """Gets the media of a single orphan recording

        GET /api/v2/orphanrecordings/{orphanId}/media
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): recording:orphan:view
        Query params: formatId, emailFormatId, chatFormatId, messageFormatId, download, fileName, locale, mediaFormats
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orphanrecordings--orphanId--media
        """
        return self._http.request(
            method='GET',
            path='/api/v2/orphanrecordings/{orphanId}/media',
            path_params={'orphanId': orphan_id},
            query=query,
            query_collection_formats={'mediaFormats': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_recording_batchrequests(
        self,
        *,
        body: _schemas.BatchDownloadJobSubmission | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BatchDownloadJobSubmissionResult:
        """Submit a batch download request for recordings. Recordings in response will be in their original format/codec - configured in the Trunk configuration. If the recording:recording:viewSensitiveData permission is missing and the organization has sensitive data redaction enabled, recordings with sensitive data will be excluded from the batch download.

        POST /api/v2/recording/batchrequests
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-batchrequests
        """
        return self._http.request(
            method='POST',
            path='/api/v2/recording/batchrequests',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_recording_batchrequest(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BatchDownloadJobStatusResult:
        """Get the status and results for a batch request job, only the user that submitted the job may retrieve results. Each result may contain either a URL to a recording or an error; additionally, a recording could be associated with multiple results.

        GET /api/v2/recording/batchrequests/{jobId}
        OAuth Scopes: quality, quality:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-batchrequests--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/batchrequests/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_recording_crossplatform_mediaretentionpolicies(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PolicyEntityListing:
        """Gets media retention policy list with query options to filter on name and enabled.

        GET /api/v2/recording/crossplatform/mediaretentionpolicies
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:crossPlatformRetentionPolicy:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, name, enabled, summary, hasErrors, deleteDaysThreshold
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-crossplatform-mediaretentionpolicies
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_recording_crossplatform_mediaretentionpolicies(
        self,
        *,
        body: _schemas.CrossPlatformPolicyCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CrossPlatformPolicy:
        """Create media retention policy

        POST /api/v2/recording/crossplatform/mediaretentionpolicies
        OAuth Scopes: recordings
        Permissions (ANY): recording:crossPlatformRetentionPolicy:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-crossplatform-mediaretentionpolicies
        """
        return self._http.request(
            method='POST',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_recording_crossplatform_mediaretentionpolicies(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete media retention policies

        DELETE /api/v2/recording/crossplatform/mediaretentionpolicies
        OAuth Scopes: recordings
        Permissions (ANY): recording:crossPlatformRetentionPolicy:delete
        Query params: ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-crossplatform-mediaretentionpolicies
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_recording_crossplatform_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CrossPlatformPolicy:
        """Get a media retention policy

        GET /api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:crossPlatformRetentionPolicy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-crossplatform-mediaretentionpolicies--policyId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            headers=headers,
            timeout=timeout,
        )

    def put_recording_crossplatform_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        body: _schemas.CrossPlatformPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CrossPlatformPolicy:
        """Update a media retention policy

        PUT /api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:crossPlatformRetentionPolicy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-crossplatform-mediaretentionpolicies--policyId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_recording_crossplatform_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        body: _schemas.CrossPlatformPolicyUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CrossPlatformPolicy:
        """Patch a media retention policy

        PATCH /api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:crossPlatformRetentionPolicy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-recording-crossplatform-mediaretentionpolicies--policyId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_recording_crossplatform_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a media retention policy

        DELETE /api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:crossPlatformRetentionPolicy:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-crossplatform-mediaretentionpolicies--policyId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            headers=headers,
            timeout=timeout,
        )

    def get_recording_jobs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingJobEntityListing:
        """Get the status of all jobs within the user's organization

        GET /api/v2/recording/jobs
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ALL): recording:job:view
        Query params: pageSize, pageNumber, sortBy, state, showOnlyMyJobs, jobType, includeTotal, cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/jobs',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_recording_jobs(
        self,
        *,
        body: _schemas.RecordingJobsQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingJob:
        """Create a recording bulk job.

        POST /api/v2/recording/jobs
        OAuth Scopes: recordings
        Permissions (ALL): recording:job:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/recording/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_recording_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingJob:
        """Get the status of the job associated with the job id.

        GET /api/v2/recording/jobs/{jobId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ALL): recording:job:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def put_recording_job(
        self,
        *,
        job_id: str,
        body: _schemas.ExecuteRecordingJobsQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingJob:
        """Execute the recording bulk job.

        PUT /api/v2/recording/jobs/{jobId}
        OAuth Scopes: recordings
        Permissions (ALL): recording:job:edit, recording:recording:editRetention, recording:screenRecording:editRetention, recording:snippetRecording:editRetention
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-jobs--jobId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/recording/jobs/{jobId}',
            path_params={'jobId': job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_recording_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the recording bulk job

        DELETE /api/v2/recording/jobs/{jobId}
        OAuth Scopes: recordings
        Permissions (ALL): recording:job:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/recording/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_recording_job_failedrecordings(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FailedRecordingEntityListing:
        """Get IDs of recordings that the bulk job failed for

        GET /api/v2/recording/jobs/{jobId}/failedrecordings
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ALL): recording:job:view
        Query params: pageSize, pageNumber, includeTotal, cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-jobs--jobId--failedrecordings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/jobs/{jobId}/failedrecordings',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_recording_keyconfigurations(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingEncryptionConfigurationListing:
        """Get a list of key configurations data

        GET /api/v2/recording/keyconfigurations
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:encryptionKey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-keyconfigurations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/keyconfigurations',
            headers=headers,
            timeout=timeout,
        )

    def post_recording_keyconfigurations(
        self,
        *,
        body: _schemas.RecordingEncryptionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingEncryptionConfiguration:
        """Setup configurations for encryption key creation

        POST /api/v2/recording/keyconfigurations
        OAuth Scopes: recordings
        Permissions (ANY): recording:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-keyconfigurations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/recording/keyconfigurations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_recording_keyconfigurations_validate(
        self,
        *,
        body: _schemas.RecordingEncryptionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingEncryptionConfiguration:
        """Validate encryption key configurations without saving it

        POST /api/v2/recording/keyconfigurations/validate
        OAuth Scopes: recordings
        Permissions (ANY): recording:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-keyconfigurations-validate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/recording/keyconfigurations/validate',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_recording_keyconfiguration(
        self,
        *,
        key_configuration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingEncryptionConfiguration:
        """Get the encryption key configurations

        GET /api/v2/recording/keyconfigurations/{keyConfigurationId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:encryptionKey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-keyconfigurations--keyConfigurationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/keyconfigurations/{keyConfigurationId}',
            path_params={'keyConfigurationId': key_configuration_id},
            headers=headers,
            timeout=timeout,
        )

    def put_recording_keyconfiguration(
        self,
        *,
        key_configuration_id: str,
        body: _schemas.RecordingEncryptionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingEncryptionConfiguration:
        """Update the encryption key configurations

        PUT /api/v2/recording/keyconfigurations/{keyConfigurationId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-keyconfigurations--keyConfigurationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/recording/keyconfigurations/{keyConfigurationId}',
            path_params={'keyConfigurationId': key_configuration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_recording_localkeys(
        self,
        *,
        body: _schemas.LocalEncryptionKeyRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EncryptionKey:
        """create a local key management recording key

        POST /api/v2/recording/localkeys
        OAuth Scopes: recordings
        Permissions (ANY): recording:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-localkeys
        """
        return self._http.request(
            method='POST',
            path='/api/v2/recording/localkeys',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_recording_mediaretentionpolicies(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PolicyEntityListing:
        """Gets media retention policy list with query options to filter on name and enabled.

        GET /api/v2/recording/mediaretentionpolicies
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:retentionPolicy:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, name, enabled, summary, hasErrors, deleteDaysThreshold
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-mediaretentionpolicies
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/mediaretentionpolicies',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_recording_mediaretentionpolicies(
        self,
        *,
        body: _schemas.PolicyCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Policy:
        """Create media retention policy

        POST /api/v2/recording/mediaretentionpolicies
        OAuth Scopes: recordings
        Permissions (ANY): recording:retentionPolicy:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-mediaretentionpolicies
        """
        return self._http.request(
            method='POST',
            path='/api/v2/recording/mediaretentionpolicies',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_recording_mediaretentionpolicies(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete media retention policies

        DELETE /api/v2/recording/mediaretentionpolicies
        OAuth Scopes: recordings
        Permissions (ANY): recording:retentionPolicy:delete
        Query params: ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-mediaretentionpolicies
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/recording/mediaretentionpolicies',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_recording_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Policy:
        """Get a media retention policy

        GET /api/v2/recording/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:retentionPolicy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-mediaretentionpolicies--policyId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            headers=headers,
            timeout=timeout,
        )

    def put_recording_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        body: _schemas.Policy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Policy:
        """Update a media retention policy

        PUT /api/v2/recording/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:retentionPolicy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-mediaretentionpolicies--policyId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/recording/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_recording_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        body: _schemas.PolicyUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Policy:
        """Patch a media retention policy

        PATCH /api/v2/recording/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:retentionPolicy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-recording-mediaretentionpolicies--policyId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/recording/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_recording_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a media retention policy

        DELETE /api/v2/recording/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:retentionPolicy:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-mediaretentionpolicies--policyId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/recording/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            headers=headers,
            timeout=timeout,
        )

    def get_recording_recordingkeys(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EncryptionKeyEntityListing:
        """Get encryption key list

        GET /api/v2/recording/recordingkeys
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:encryptionKey:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-recordingkeys
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/recordingkeys',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_recording_recordingkeys(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EncryptionKey:
        """Create encryption key

        POST /api/v2/recording/recordingkeys
        OAuth Scopes: recordings
        Permissions (ANY): recording:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-recordingkeys
        """
        return self._http.request(
            method='POST',
            path='/api/v2/recording/recordingkeys',
            headers=headers,
            timeout=timeout,
        )

    def get_recording_recordingkeys_rotationschedule(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KeyRotationSchedule:
        """Get key rotation schedule

        GET /api/v2/recording/recordingkeys/rotationschedule
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:encryptionKey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-recordingkeys-rotationschedule
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/recordingkeys/rotationschedule',
            headers=headers,
            timeout=timeout,
        )

    def put_recording_recordingkeys_rotationschedule(
        self,
        *,
        body: _schemas.KeyRotationSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KeyRotationSchedule:
        """Update key rotation schedule

        PUT /api/v2/recording/recordingkeys/rotationschedule
        OAuth Scopes: recordings
        Permissions (ANY): recording:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-recordingkeys-rotationschedule
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/recording/recordingkeys/rotationschedule',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_recording_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingSettings:
        """Get the Recording Settings for the Organization

        GET /api/v2/recording/settings
        OAuth Scopes: recordings, recordings:readonly
        Query params: createDefault
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_recording_settings(
        self,
        *,
        body: _schemas.RecordingSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingSettings:
        """Update the Recording Settings for the Organization

        PUT /api/v2/recording/settings
        OAuth Scopes: recordings
        Permissions (ANY): recording:settings:editConferenceRecording, recording:settings:editHierarchyAccessControl, recording:settings:editRegionalStorage, recording:settings:editScreenRecordings, recording:settings:editUrlExpiration
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/recording/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_recording_snippets_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SnippetRecordingSettings:
        """Get the Snippet Recording Settings for the Organization

        GET /api/v2/recording/snippets/settings
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ALL): recording:snippetRecordingSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-snippets-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/snippets/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_recording_snippets_settings(
        self,
        *,
        body: _schemas.SnippetRecordingSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SnippetRecordingSettings:
        """Update the Snippet Recording Settings for the Organization

        PUT /api/v2/recording/snippets/settings
        OAuth Scopes: recordings
        Permissions (ALL): recording:snippetRecordingSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-snippets-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/recording/snippets/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_recording_uploads_reports(
        self,
        *,
        body: _schemas.RecordingUploadReportRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingUploadReport:
        """Creates a recording upload status report

        POST /api/v2/recording/uploads/reports
        OAuth Scopes: recordings
        Permissions (ALL): recording:uploadReport:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-uploads-reports
        """
        return self._http.request(
            method='POST',
            path='/api/v2/recording/uploads/reports',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_recording_uploads_report(
        self,
        *,
        report_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingUploadReport:
        """Get the status of a recording upload status report

        GET /api/v2/recording/uploads/reports/{reportId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ALL): recording:uploadReport:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-uploads-reports--reportId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recording/uploads/reports/{reportId}',
            path_params={'reportId': report_id},
            headers=headers,
            timeout=timeout,
        )

    def post_recordings_deletionprotection(
        self,
        *,
        body: _schemas.ConversationDeletionProtectionQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.AddressableEntityRef]:
        """Get a list of conversations with protected recordings

        POST /api/v2/recordings/deletionprotection
        OAuth Scopes: recordings, recordings:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recordings-deletionprotection
        """
        return self._http.request(
            method='POST',
            path='/api/v2/recordings/deletionprotection',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_recordings_deletionprotection(
        self,
        *,
        body: _schemas.ConversationDeletionProtectionQuery | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManageDeleteProtectionResult | None:
        """Apply or revoke recording protection for conversations

        PUT /api/v2/recordings/deletionprotection
        OAuth Scopes: recordings
        Permissions (ANY): recording:deletionProtection:apply, recording:deletionProtection:revoke
        Query params: protect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recordings-deletionprotection
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/recordings/deletionprotection',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_recordings_retention_query(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingRetentionCursorEntityListing:
        """Query for recording retention data

        GET /api/v2/recordings/retention/query
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:recording:view
        Query params: retentionThresholdDays, cursor, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recordings-retention-query
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recordings/retention/query',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_recordings_screensessions_acknowledge(
        self,
        *,
        body: _schemas.AcknowledgeScreenRecordingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Acknowledge a screen recording.

        POST /api/v2/recordings/screensessions/acknowledge
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recordings-screensessions-acknowledge
        """
        return self._http.request(
            method='POST',
            path='/api/v2/recordings/screensessions/acknowledge',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_recordings_screensessions_details(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenRecordingActiveSessions:
        """Retrieves an object containing the total number of concurrent active screen recordings

        GET /api/v2/recordings/screensessions/details
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:screenRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recordings-screensessions-details
        """
        return self._http.request(
            method='GET',
            path='/api/v2/recordings/screensessions/details',
            headers=headers,
            timeout=timeout,
        )

    def post_recordings_screensessions_metadata(
        self,
        *,
        body: _schemas.ScreenRecordingMetaDataRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Provide meta-data a screen recording.

        POST /api/v2/recordings/screensessions/metadata
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recordings-screensessions-metadata
        """
        return self._http.request(
            method='POST',
            path='/api/v2/recordings/screensessions/metadata',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncRecordingApi:
    """Asynchronous Recording API (59 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_conversation_recordingmetadata(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.RecordingMetadata]:
        """Get recording metadata for a conversation. Does not return playable media nor system annotations. Bookmark annotations will be excluded if either recording:recording:view or recording:annotation:view permission is missing.

        GET /api/v2/conversations/{conversationId}/recordingmetadata
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordingmetadata
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/recordingmetadata',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_recordingmetadata_recording_id(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingMetadata:
        """Get metadata for a specific recording. Does not return playable media. Bookmark annotations will be excluded if either recording:recording:view or recording:annotation:view permission is missing.

        GET /api/v2/conversations/{conversationId}/recordingmetadata/{recordingId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordingmetadata--recordingId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/recordingmetadata/{recordingId}',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_recordings(
        self,
        *,
        conversation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.Recording] | None:
        """Get all of a Conversation's Recordings.

        GET /api/v2/conversations/{conversationId}/recordings
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Query params: maxWaitMs, formatId, mediaFormats, locale, includePauseAnnotationsForScreenRecordings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/recordings',
            path_params={'conversationId': conversation_id},
            query=query,
            query_collection_formats={'mediaFormats': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_recording(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recording:
        """Gets a specific recording.

        GET /api/v2/conversations/{conversationId}/recordings/{recordingId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Query params: formatId, emailFormatId, chatFormatId, messageFormatId, download, fileName, locale, mediaFormats
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordings--recordingId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id},
            query=query,
            query_collection_formats={'mediaFormats': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversation_recording(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        body: _schemas.Recording | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recording:
        """Updates the retention records on a recording.

        PUT /api/v2/conversations/{conversationId}/recordings/{recordingId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:recording:editRetention, recording:recording:restore, recording:recording:view, recording:screenRecording:editRetention, recording:screenRecording:restore, recording:screenRecording:view, recording:snippetRecording:editRetention, recording:snippetRecording:restore, recording:snippetRecording:view
        Query params: clearExport
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--recordings--recordingId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_recording_annotations(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.Annotation]:
        """Get annotations for recording

        GET /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:annotation:view, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordings--recordingId--annotations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_conversation_recording_annotations(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        body: _schemas.Annotation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Annotation:
        """Create annotation

        POST /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations
        OAuth Scopes: recordings
        Permissions (ANY): recording:annotation:add, recording:annotation:edit, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-conversations--conversationId--recordings--recordingId--annotations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_conversation_recording_annotation(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        annotation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Annotation:
        """Get annotation

        GET /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:annotation:view, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-conversations--conversationId--recordings--recordingId--annotations--annotationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id, 'annotationId': annotation_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_conversation_recording_annotation(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        annotation_id: str,
        body: _schemas.Annotation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Annotation:
        """Update annotation

        PUT /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:annotation:add, recording:annotation:edit, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-conversations--conversationId--recordings--recordingId--annotations--annotationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id, 'annotationId': annotation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_conversation_recording_annotation(
        self,
        *,
        conversation_id: str,
        recording_id: str,
        annotation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete annotation

        DELETE /api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:annotation:delete, recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-conversations--conversationId--recordings--recordingId--annotations--annotationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/conversations/{conversationId}/recordings/{recordingId}/annotations/{annotationId}',
            path_params={'conversationId': conversation_id, 'recordingId': recording_id, 'annotationId': annotation_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_orphanrecordings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrphanRecordingListing:
        """Gets all orphan recordings. When querying without 'hasConversation = true', the results are capped at 500 orphan recordings

        GET /api/v2/orphanrecordings
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): recording:orphan:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, hasConversation, media
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orphanrecordings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orphanrecordings',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_orphanrecording(
        self,
        *,
        orphan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrphanRecording:
        """Gets a single orphan recording

        GET /api/v2/orphanrecordings/{orphanId}
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): recording:orphan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orphanrecordings--orphanId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orphanrecordings/{orphanId}',
            path_params={'orphanId': orphan_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_orphanrecording(
        self,
        *,
        orphan_id: str,
        body: _schemas.OrphanUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recording:
        """Updates an orphan recording to a regular recording with retention values

        PUT /api/v2/orphanrecordings/{orphanId}
        OAuth Scopes: quality
        Permissions (ANY): recording:orphan:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-orphanrecordings--orphanId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/orphanrecordings/{orphanId}',
            path_params={'orphanId': orphan_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_orphanrecording(
        self,
        *,
        orphan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrphanRecording:
        """Deletes a single orphan recording

        DELETE /api/v2/orphanrecordings/{orphanId}
        OAuth Scopes: quality
        Permissions (ANY): recording:orphan:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-orphanrecordings--orphanId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/orphanrecordings/{orphanId}',
            path_params={'orphanId': orphan_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_orphanrecording_media(
        self,
        *,
        orphan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Recording | None:
        """Gets the media of a single orphan recording

        GET /api/v2/orphanrecordings/{orphanId}/media
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): recording:orphan:view
        Query params: formatId, emailFormatId, chatFormatId, messageFormatId, download, fileName, locale, mediaFormats
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-orphanrecordings--orphanId--media
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/orphanrecordings/{orphanId}/media',
            path_params={'orphanId': orphan_id},
            query=query,
            query_collection_formats={'mediaFormats': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_recording_batchrequests(
        self,
        *,
        body: _schemas.BatchDownloadJobSubmission | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BatchDownloadJobSubmissionResult:
        """Submit a batch download request for recordings. Recordings in response will be in their original format/codec - configured in the Trunk configuration. If the recording:recording:viewSensitiveData permission is missing and the organization has sensitive data redaction enabled, recordings with sensitive data will be excluded from the batch download.

        POST /api/v2/recording/batchrequests
        OAuth Scopes: quality, quality:readonly
        Permissions (ANY): recording:recording:view, recording:recordingSegment:view, recording:screenRecording:view, recording:snippetRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-batchrequests
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/recording/batchrequests',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_batchrequest(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BatchDownloadJobStatusResult:
        """Get the status and results for a batch request job, only the user that submitted the job may retrieve results. Each result may contain either a URL to a recording or an error; additionally, a recording could be associated with multiple results.

        GET /api/v2/recording/batchrequests/{jobId}
        OAuth Scopes: quality, quality:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-batchrequests--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/batchrequests/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_crossplatform_mediaretentionpolicies(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PolicyEntityListing:
        """Gets media retention policy list with query options to filter on name and enabled.

        GET /api/v2/recording/crossplatform/mediaretentionpolicies
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:crossPlatformRetentionPolicy:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, name, enabled, summary, hasErrors, deleteDaysThreshold
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-crossplatform-mediaretentionpolicies
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_recording_crossplatform_mediaretentionpolicies(
        self,
        *,
        body: _schemas.CrossPlatformPolicyCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CrossPlatformPolicy:
        """Create media retention policy

        POST /api/v2/recording/crossplatform/mediaretentionpolicies
        OAuth Scopes: recordings
        Permissions (ANY): recording:crossPlatformRetentionPolicy:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-crossplatform-mediaretentionpolicies
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_recording_crossplatform_mediaretentionpolicies(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete media retention policies

        DELETE /api/v2/recording/crossplatform/mediaretentionpolicies
        OAuth Scopes: recordings
        Permissions (ANY): recording:crossPlatformRetentionPolicy:delete
        Query params: ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-crossplatform-mediaretentionpolicies
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_crossplatform_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CrossPlatformPolicy:
        """Get a media retention policy

        GET /api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:crossPlatformRetentionPolicy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-crossplatform-mediaretentionpolicies--policyId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_recording_crossplatform_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        body: _schemas.CrossPlatformPolicy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CrossPlatformPolicy:
        """Update a media retention policy

        PUT /api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:crossPlatformRetentionPolicy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-crossplatform-mediaretentionpolicies--policyId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_recording_crossplatform_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        body: _schemas.CrossPlatformPolicyUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CrossPlatformPolicy:
        """Patch a media retention policy

        PATCH /api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:crossPlatformRetentionPolicy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-recording-crossplatform-mediaretentionpolicies--policyId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_recording_crossplatform_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a media retention policy

        DELETE /api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:crossPlatformRetentionPolicy:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-crossplatform-mediaretentionpolicies--policyId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/recording/crossplatform/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_jobs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingJobEntityListing:
        """Get the status of all jobs within the user's organization

        GET /api/v2/recording/jobs
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ALL): recording:job:view
        Query params: pageSize, pageNumber, sortBy, state, showOnlyMyJobs, jobType, includeTotal, cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/jobs',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_recording_jobs(
        self,
        *,
        body: _schemas.RecordingJobsQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingJob:
        """Create a recording bulk job.

        POST /api/v2/recording/jobs
        OAuth Scopes: recordings
        Permissions (ALL): recording:job:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/recording/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingJob:
        """Get the status of the job associated with the job id.

        GET /api/v2/recording/jobs/{jobId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ALL): recording:job:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_recording_job(
        self,
        *,
        job_id: str,
        body: _schemas.ExecuteRecordingJobsQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingJob:
        """Execute the recording bulk job.

        PUT /api/v2/recording/jobs/{jobId}
        OAuth Scopes: recordings
        Permissions (ALL): recording:job:edit, recording:recording:editRetention, recording:screenRecording:editRetention, recording:snippetRecording:editRetention
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-jobs--jobId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/recording/jobs/{jobId}',
            path_params={'jobId': job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_recording_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete the recording bulk job

        DELETE /api/v2/recording/jobs/{jobId}
        OAuth Scopes: recordings
        Permissions (ALL): recording:job:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/recording/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_job_failedrecordings(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FailedRecordingEntityListing:
        """Get IDs of recordings that the bulk job failed for

        GET /api/v2/recording/jobs/{jobId}/failedrecordings
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ALL): recording:job:view
        Query params: pageSize, pageNumber, includeTotal, cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-jobs--jobId--failedrecordings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/jobs/{jobId}/failedrecordings',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_keyconfigurations(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingEncryptionConfigurationListing:
        """Get a list of key configurations data

        GET /api/v2/recording/keyconfigurations
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:encryptionKey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-keyconfigurations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/keyconfigurations',
            headers=headers,
            timeout=timeout,
        )

    async def post_recording_keyconfigurations(
        self,
        *,
        body: _schemas.RecordingEncryptionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingEncryptionConfiguration:
        """Setup configurations for encryption key creation

        POST /api/v2/recording/keyconfigurations
        OAuth Scopes: recordings
        Permissions (ANY): recording:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-keyconfigurations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/recording/keyconfigurations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_recording_keyconfigurations_validate(
        self,
        *,
        body: _schemas.RecordingEncryptionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingEncryptionConfiguration:
        """Validate encryption key configurations without saving it

        POST /api/v2/recording/keyconfigurations/validate
        OAuth Scopes: recordings
        Permissions (ANY): recording:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-keyconfigurations-validate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/recording/keyconfigurations/validate',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_keyconfiguration(
        self,
        *,
        key_configuration_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingEncryptionConfiguration:
        """Get the encryption key configurations

        GET /api/v2/recording/keyconfigurations/{keyConfigurationId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:encryptionKey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-keyconfigurations--keyConfigurationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/keyconfigurations/{keyConfigurationId}',
            path_params={'keyConfigurationId': key_configuration_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_recording_keyconfiguration(
        self,
        *,
        key_configuration_id: str,
        body: _schemas.RecordingEncryptionConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingEncryptionConfiguration:
        """Update the encryption key configurations

        PUT /api/v2/recording/keyconfigurations/{keyConfigurationId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-keyconfigurations--keyConfigurationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/recording/keyconfigurations/{keyConfigurationId}',
            path_params={'keyConfigurationId': key_configuration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_recording_localkeys(
        self,
        *,
        body: _schemas.LocalEncryptionKeyRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EncryptionKey:
        """create a local key management recording key

        POST /api/v2/recording/localkeys
        OAuth Scopes: recordings
        Permissions (ANY): recording:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-localkeys
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/recording/localkeys',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_mediaretentionpolicies(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PolicyEntityListing:
        """Gets media retention policy list with query options to filter on name and enabled.

        GET /api/v2/recording/mediaretentionpolicies
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:retentionPolicy:view
        Query params: pageSize, pageNumber, sortBy, expand, nextPage, previousPage, name, enabled, summary, hasErrors, deleteDaysThreshold
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-mediaretentionpolicies
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/mediaretentionpolicies',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_recording_mediaretentionpolicies(
        self,
        *,
        body: _schemas.PolicyCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Policy:
        """Create media retention policy

        POST /api/v2/recording/mediaretentionpolicies
        OAuth Scopes: recordings
        Permissions (ANY): recording:retentionPolicy:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-mediaretentionpolicies
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/recording/mediaretentionpolicies',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_recording_mediaretentionpolicies(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete media retention policies

        DELETE /api/v2/recording/mediaretentionpolicies
        OAuth Scopes: recordings
        Permissions (ANY): recording:retentionPolicy:delete
        Query params: ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-mediaretentionpolicies
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/recording/mediaretentionpolicies',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Policy:
        """Get a media retention policy

        GET /api/v2/recording/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:retentionPolicy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-mediaretentionpolicies--policyId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_recording_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        body: _schemas.Policy | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Policy:
        """Update a media retention policy

        PUT /api/v2/recording/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:retentionPolicy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-mediaretentionpolicies--policyId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/recording/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_recording_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        body: _schemas.PolicyUpdate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Policy:
        """Patch a media retention policy

        PATCH /api/v2/recording/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:retentionPolicy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-recording-mediaretentionpolicies--policyId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/recording/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_recording_mediaretentionpolicy(
        self,
        *,
        policy_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a media retention policy

        DELETE /api/v2/recording/mediaretentionpolicies/{policyId}
        OAuth Scopes: recordings
        Permissions (ANY): recording:retentionPolicy:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-recording-mediaretentionpolicies--policyId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/recording/mediaretentionpolicies/{policyId}',
            path_params={'policyId': policy_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_recordingkeys(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EncryptionKeyEntityListing:
        """Get encryption key list

        GET /api/v2/recording/recordingkeys
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:encryptionKey:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-recordingkeys
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/recordingkeys',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_recording_recordingkeys(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EncryptionKey:
        """Create encryption key

        POST /api/v2/recording/recordingkeys
        OAuth Scopes: recordings
        Permissions (ANY): recording:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-recordingkeys
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/recording/recordingkeys',
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_recordingkeys_rotationschedule(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KeyRotationSchedule:
        """Get key rotation schedule

        GET /api/v2/recording/recordingkeys/rotationschedule
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:encryptionKey:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-recordingkeys-rotationschedule
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/recordingkeys/rotationschedule',
            headers=headers,
            timeout=timeout,
        )

    async def put_recording_recordingkeys_rotationschedule(
        self,
        *,
        body: _schemas.KeyRotationSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KeyRotationSchedule:
        """Update key rotation schedule

        PUT /api/v2/recording/recordingkeys/rotationschedule
        OAuth Scopes: recordings
        Permissions (ANY): recording:encryptionKey:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-recordingkeys-rotationschedule
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/recording/recordingkeys/rotationschedule',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingSettings:
        """Get the Recording Settings for the Organization

        GET /api/v2/recording/settings
        OAuth Scopes: recordings, recordings:readonly
        Query params: createDefault
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_recording_settings(
        self,
        *,
        body: _schemas.RecordingSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingSettings:
        """Update the Recording Settings for the Organization

        PUT /api/v2/recording/settings
        OAuth Scopes: recordings
        Permissions (ANY): recording:settings:editConferenceRecording, recording:settings:editHierarchyAccessControl, recording:settings:editRegionalStorage, recording:settings:editScreenRecordings, recording:settings:editUrlExpiration
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/recording/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_snippets_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SnippetRecordingSettings:
        """Get the Snippet Recording Settings for the Organization

        GET /api/v2/recording/snippets/settings
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ALL): recording:snippetRecordingSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-snippets-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/snippets/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_recording_snippets_settings(
        self,
        *,
        body: _schemas.SnippetRecordingSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SnippetRecordingSettings:
        """Update the Snippet Recording Settings for the Organization

        PUT /api/v2/recording/snippets/settings
        OAuth Scopes: recordings
        Permissions (ALL): recording:snippetRecordingSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recording-snippets-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/recording/snippets/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_recording_uploads_reports(
        self,
        *,
        body: _schemas.RecordingUploadReportRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingUploadReport:
        """Creates a recording upload status report

        POST /api/v2/recording/uploads/reports
        OAuth Scopes: recordings
        Permissions (ALL): recording:uploadReport:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recording-uploads-reports
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/recording/uploads/reports',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_recording_uploads_report(
        self,
        *,
        report_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingUploadReport:
        """Get the status of a recording upload status report

        GET /api/v2/recording/uploads/reports/{reportId}
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ALL): recording:uploadReport:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recording-uploads-reports--reportId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recording/uploads/reports/{reportId}',
            path_params={'reportId': report_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_recordings_deletionprotection(
        self,
        *,
        body: _schemas.ConversationDeletionProtectionQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.AddressableEntityRef]:
        """Get a list of conversations with protected recordings

        POST /api/v2/recordings/deletionprotection
        OAuth Scopes: recordings, recordings:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recordings-deletionprotection
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/recordings/deletionprotection',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_recordings_deletionprotection(
        self,
        *,
        body: _schemas.ConversationDeletionProtectionQuery | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ManageDeleteProtectionResult | None:
        """Apply or revoke recording protection for conversations

        PUT /api/v2/recordings/deletionprotection
        OAuth Scopes: recordings
        Permissions (ANY): recording:deletionProtection:apply, recording:deletionProtection:revoke
        Query params: protect
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-recordings-deletionprotection
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/recordings/deletionprotection',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_recordings_retention_query(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RecordingRetentionCursorEntityListing:
        """Query for recording retention data

        GET /api/v2/recordings/retention/query
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:recording:view
        Query params: retentionThresholdDays, cursor, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recordings-retention-query
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recordings/retention/query',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_recordings_screensessions_acknowledge(
        self,
        *,
        body: _schemas.AcknowledgeScreenRecordingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Acknowledge a screen recording.

        POST /api/v2/recordings/screensessions/acknowledge
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recordings-screensessions-acknowledge
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/recordings/screensessions/acknowledge',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_recordings_screensessions_details(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScreenRecordingActiveSessions:
        """Retrieves an object containing the total number of concurrent active screen recordings

        GET /api/v2/recordings/screensessions/details
        OAuth Scopes: recordings, recordings:readonly
        Permissions (ANY): recording:screenRecording:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-recordings-screensessions-details
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/recordings/screensessions/details',
            headers=headers,
            timeout=timeout,
        )

    async def post_recordings_screensessions_metadata(
        self,
        *,
        body: _schemas.ScreenRecordingMetaDataRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Provide meta-data a screen recording.

        POST /api/v2/recordings/screensessions/metadata
        OAuth Scopes: conversations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-recordings-screensessions-metadata
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/recordings/screensessions/metadata',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['RecordingApi', 'AsyncRecordingApi']
