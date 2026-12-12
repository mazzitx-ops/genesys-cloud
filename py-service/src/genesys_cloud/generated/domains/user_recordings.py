"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: User Recordings (user-recordings) — 6 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class UserRecordingsApi:
    """Synchronous User Recordings API (6 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_userrecordings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRecordingEntityListing:
        """Get a list of user recordings.

        GET /api/v2/userrecordings
        OAuth Scopes: user-recordings, user-recordings:readonly
        Query params: pageSize, pageNumber, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-userrecordings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/userrecordings',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_userrecordings_summary(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxSummary:
        """Get user recording summary

        GET /api/v2/userrecordings/summary
        OAuth Scopes: user-recordings, user-recordings:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-userrecordings-summary
        """
        return self._http.request(
            method='GET',
            path='/api/v2/userrecordings/summary',
            headers=headers,
            timeout=timeout,
        )

    def get_userrecording(
        self,
        *,
        recording_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRecording:
        """Get a user recording.

        GET /api/v2/userrecordings/{recordingId}
        OAuth Scopes: user-recordings, user-recordings:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-userrecordings--recordingId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/userrecordings/{recordingId}',
            path_params={'recordingId': recording_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_userrecording(
        self,
        *,
        recording_id: str,
        body: _schemas.UserRecording | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRecording:
        """Update a user recording.

        PUT /api/v2/userrecordings/{recordingId}
        OAuth Scopes: user-recordings
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-userrecordings--recordingId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/userrecordings/{recordingId}',
            path_params={'recordingId': recording_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_userrecording(
        self,
        *,
        recording_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a user recording.

        DELETE /api/v2/userrecordings/{recordingId}
        OAuth Scopes: user-recordings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-userrecordings--recordingId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/userrecordings/{recordingId}',
            path_params={'recordingId': recording_id},
            headers=headers,
            timeout=timeout,
        )

    def get_userrecording_transcoding(
        self,
        *,
        recording_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DownloadResponse:
        """Download a user recording.

        GET /api/v2/userrecordings/{recordingId}/transcoding
        OAuth Scopes: user-recordings, user-recordings:readonly
        Permissions (ANY): They are enforced by the backend
        Query params: formatId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-userrecordings--recordingId--transcoding
        """
        return self._http.request(
            method='GET',
            path='/api/v2/userrecordings/{recordingId}/transcoding',
            path_params={'recordingId': recording_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncUserRecordingsApi:
    """Asynchronous User Recordings API (6 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_userrecordings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRecordingEntityListing:
        """Get a list of user recordings.

        GET /api/v2/userrecordings
        OAuth Scopes: user-recordings, user-recordings:readonly
        Query params: pageSize, pageNumber, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-userrecordings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/userrecordings',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_userrecordings_summary(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxSummary:
        """Get user recording summary

        GET /api/v2/userrecordings/summary
        OAuth Scopes: user-recordings, user-recordings:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-userrecordings-summary
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/userrecordings/summary',
            headers=headers,
            timeout=timeout,
        )

    async def get_userrecording(
        self,
        *,
        recording_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRecording:
        """Get a user recording.

        GET /api/v2/userrecordings/{recordingId}
        OAuth Scopes: user-recordings, user-recordings:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-userrecordings--recordingId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/userrecordings/{recordingId}',
            path_params={'recordingId': recording_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_userrecording(
        self,
        *,
        recording_id: str,
        body: _schemas.UserRecording | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UserRecording:
        """Update a user recording.

        PUT /api/v2/userrecordings/{recordingId}
        OAuth Scopes: user-recordings
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-userrecordings--recordingId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/userrecordings/{recordingId}',
            path_params={'recordingId': recording_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_userrecording(
        self,
        *,
        recording_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a user recording.

        DELETE /api/v2/userrecordings/{recordingId}
        OAuth Scopes: user-recordings
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-userrecordings--recordingId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/userrecordings/{recordingId}',
            path_params={'recordingId': recording_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_userrecording_transcoding(
        self,
        *,
        recording_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DownloadResponse:
        """Download a user recording.

        GET /api/v2/userrecordings/{recordingId}/transcoding
        OAuth Scopes: user-recordings, user-recordings:readonly
        Permissions (ANY): They are enforced by the backend
        Query params: formatId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-userrecordings--recordingId--transcoding
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/userrecordings/{recordingId}/transcoding',
            path_params={'recordingId': recording_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['UserRecordingsApi', 'AsyncUserRecordingsApi']
