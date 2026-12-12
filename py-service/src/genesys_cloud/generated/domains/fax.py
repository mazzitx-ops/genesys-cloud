"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Fax (fax) — 9 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class FaxApi:
    """Synchronous Fax API (9 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_fax_documents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxDocumentEntityListing:
        """Get a list of fax documents.

        GET /api/v2/fax/documents
        OAuth Scopes: fax, fax:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-documents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/fax/documents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_fax_document(
        self,
        *,
        document_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxDocument:
        """Get a document.

        GET /api/v2/fax/documents/{documentId}
        OAuth Scopes: fax, fax:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-documents--documentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/fax/documents/{documentId}',
            path_params={'documentId': document_id},
            headers=headers,
            timeout=timeout,
        )

    def put_fax_document(
        self,
        *,
        document_id: str,
        body: _schemas.FaxDocument | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxDocument:
        """Update a fax document.

        PUT /api/v2/fax/documents/{documentId}
        OAuth Scopes: fax
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-fax-documents--documentId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/fax/documents/{documentId}',
            path_params={'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_fax_document(
        self,
        *,
        document_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a fax document.

        DELETE /api/v2/fax/documents/{documentId}
        OAuth Scopes: fax
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-fax-documents--documentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/fax/documents/{documentId}',
            path_params={'documentId': document_id},
            headers=headers,
            timeout=timeout,
        )

    def get_fax_document_content(
        self,
        *,
        document_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DownloadResponse:
        """Download a fax document.

        GET /api/v2/fax/documents/{documentId}/content
        OAuth Scopes: fax, fax:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-documents--documentId--content
        """
        return self._http.request(
            method='GET',
            path='/api/v2/fax/documents/{documentId}/content',
            path_params={'documentId': document_id},
            headers=headers,
            timeout=timeout,
        )

    def get_fax_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxConfig:
        """Get organization config for given organization

        GET /api/v2/fax/settings
        OAuth Scopes: fax, fax:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/fax/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_fax_settings(
        self,
        *,
        body: _schemas.FaxConfig | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxConfig:
        """Update/write organization config for given organization

        PUT /api/v2/fax/settings
        OAuth Scopes: fax
        Permissions (ANY): directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-fax-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/fax/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_fax_summary(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxSummary:
        """Get fax summary

        GET /api/v2/fax/summary
        OAuth Scopes: fax, fax:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-summary
        """
        return self._http.request(
            method='GET',
            path='/api/v2/fax/summary',
            headers=headers,
            timeout=timeout,
        )

    def get_fax_fax_id_status(
        self,
        *,
        fax_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundFaxStatus:
        """Get fax status

        GET /api/v2/fax/{faxId}/status
        OAuth Scopes: fax, fax:readonly
        Permissions (ANY): conversation:fax:send
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax--faxId--status
        """
        return self._http.request(
            method='GET',
            path='/api/v2/fax/{faxId}/status',
            path_params={'faxId': fax_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncFaxApi:
    """Asynchronous Fax API (9 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_fax_documents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxDocumentEntityListing:
        """Get a list of fax documents.

        GET /api/v2/fax/documents
        OAuth Scopes: fax, fax:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-documents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/fax/documents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_fax_document(
        self,
        *,
        document_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxDocument:
        """Get a document.

        GET /api/v2/fax/documents/{documentId}
        OAuth Scopes: fax, fax:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-documents--documentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/fax/documents/{documentId}',
            path_params={'documentId': document_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_fax_document(
        self,
        *,
        document_id: str,
        body: _schemas.FaxDocument | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxDocument:
        """Update a fax document.

        PUT /api/v2/fax/documents/{documentId}
        OAuth Scopes: fax
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-fax-documents--documentId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/fax/documents/{documentId}',
            path_params={'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_fax_document(
        self,
        *,
        document_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a fax document.

        DELETE /api/v2/fax/documents/{documentId}
        OAuth Scopes: fax
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-fax-documents--documentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/fax/documents/{documentId}',
            path_params={'documentId': document_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_fax_document_content(
        self,
        *,
        document_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DownloadResponse:
        """Download a fax document.

        GET /api/v2/fax/documents/{documentId}/content
        OAuth Scopes: fax, fax:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-documents--documentId--content
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/fax/documents/{documentId}/content',
            path_params={'documentId': document_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_fax_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxConfig:
        """Get organization config for given organization

        GET /api/v2/fax/settings
        OAuth Scopes: fax, fax:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/fax/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_fax_settings(
        self,
        *,
        body: _schemas.FaxConfig | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxConfig:
        """Update/write organization config for given organization

        PUT /api/v2/fax/settings
        OAuth Scopes: fax
        Permissions (ANY): directory:organization:admin
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-fax-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/fax/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_fax_summary(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FaxSummary:
        """Get fax summary

        GET /api/v2/fax/summary
        OAuth Scopes: fax, fax:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax-summary
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/fax/summary',
            headers=headers,
            timeout=timeout,
        )

    async def get_fax_fax_id_status(
        self,
        *,
        fax_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundFaxStatus:
        """Get fax status

        GET /api/v2/fax/{faxId}/status
        OAuth Scopes: fax, fax:readonly
        Permissions (ANY): conversation:fax:send
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-fax--faxId--status
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/fax/{faxId}/status',
            path_params={'faxId': fax_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['FaxApi', 'AsyncFaxApi']
