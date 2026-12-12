"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Content Management (content-management) — 36 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class ContentManagementApi:
    """Synchronous Content Management API (36 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_contentmanagement_documents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentEntityListing:
        """Get a list of documents.

        GET /api/v2/contentmanagement/documents
        OAuth Scopes: content-management, content-management:readonly
        Query params: workspaceId, name, expand, pageSize, pageNumber, sortBy, sortOrder
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-documents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/documents',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_contentmanagement_documents(
        self,
        *,
        body: _schemas.DocumentUpload | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Document:
        """Add a document.

        POST /api/v2/contentmanagement/documents
        OAuth Scopes: content-management
        Query params: copySource, moveSource, override
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-documents
        """
        return self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/documents',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_document(
        self,
        *,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Document:
        """Get a document.

        GET /api/v2/contentmanagement/documents/{documentId}
        OAuth Scopes: content-management, content-management:readonly
        Permissions (ANY): content_management_user
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-documents--documentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/documents/{documentId}',
            path_params={'documentId': document_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_contentmanagement_document(
        self,
        *,
        document_id: str,
        body: _schemas.DocumentUpdate | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Document:
        """Update a document.

        POST /api/v2/contentmanagement/documents/{documentId}
        OAuth Scopes: content-management
        Permissions (ANY): content_management_user
        Query params: expand, override
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-documents--documentId-
        """
        return self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/documents/{documentId}',
            path_params={'documentId': document_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_contentmanagement_document(
        self,
        *,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a document.

        DELETE /api/v2/contentmanagement/documents/{documentId}
        OAuth Scopes: content-management
        Permissions (ANY): content_management_user
        Query params: override
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-documents--documentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/contentmanagement/documents/{documentId}',
            path_params={'documentId': document_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_document_content(
        self,
        *,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DownloadResponse | None:
        """Download a document.

        GET /api/v2/contentmanagement/documents/{documentId}/content
        OAuth Scopes: content-management, content-management:readonly
        Permissions (ANY): content_management_user
        Query params: disposition, contentType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-documents--documentId--content
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/documents/{documentId}/content',
            path_params={'documentId': document_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_contentmanagement_document_content(
        self,
        *,
        document_id: str,
        body: _schemas.ReplaceRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReplaceResponse:
        """Replace the contents of a document.

        POST /api/v2/contentmanagement/documents/{documentId}/content
        OAuth Scopes: content-management
        Permissions (ANY): content_management_user
        Query params: override
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-documents--documentId--content
        """
        return self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/documents/{documentId}/content',
            path_params={'documentId': document_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_query(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryResults:
        """Query content

        GET /api/v2/contentmanagement/query
        OAuth Scopes: content-management, content-management:readonly
        Query params: pageSize, pageNumber, sortBy, sortOrder, queryPhrase, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-query
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/query',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_contentmanagement_query(
        self,
        *,
        body: _schemas.QueryRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryResults:
        """Query content

        POST /api/v2/contentmanagement/query
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_securityprofiles(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SecurityProfileEntityListing:
        """Get a List of Security Profiles

        GET /api/v2/contentmanagement/securityprofiles
        OAuth Scopes: content-management, content-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-securityprofiles
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/securityprofiles',
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_securityprofile(
        self,
        *,
        security_profile_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SecurityProfile:
        """Get a Security Profile

        GET /api/v2/contentmanagement/securityprofiles/{securityProfileId}
        OAuth Scopes: content-management, content-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-securityprofiles--securityProfileId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/securityprofiles/{securityProfileId}',
            path_params={'securityProfileId': security_profile_id},
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_shared_shared_id(
        self,
        *,
        shared_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SharedResponse | None:
        """Get shared documents. Securely download a shared document.

        GET /api/v2/contentmanagement/shared/{sharedId}
        OAuth Scopes: content-management, content-management:readonly
        Query params: disposition, contentType, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-shared--sharedId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/shared/{sharedId}',
            path_params={'sharedId': shared_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_shares(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShareEntityListing:
        """Gets a list of shares.  You must specify at least one filter (e.g. entityId).

        GET /api/v2/contentmanagement/shares
        OAuth Scopes: content-management, content-management:readonly
        Query params: entityId, expand, pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-shares
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/shares',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_contentmanagement_shares(
        self,
        *,
        body: _schemas.CreateShareRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateShareResponse:
        """Creates a new share or updates an existing share if the entity has already been shared

        POST /api/v2/contentmanagement/shares
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-shares
        """
        return self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/shares',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_share(
        self,
        *,
        share_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Share:
        """Retrieve details about an existing share.

        GET /api/v2/contentmanagement/shares/{shareId}
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-shares--shareId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/shares/{shareId}',
            path_params={'shareId': share_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def delete_contentmanagement_share(
        self,
        *,
        share_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Deletes an existing share.

        DELETE /api/v2/contentmanagement/shares/{shareId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-shares--shareId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/contentmanagement/shares/{shareId}',
            path_params={'shareId': share_id},
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_status(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommandStatusEntityListing:
        """Get a list of statuses for pending operations

        GET /api/v2/contentmanagement/status
        OAuth Scopes: content-management, content-management:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-status
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/status',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_status_status_id(
        self,
        *,
        status_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommandStatus:
        """Get a status.

        GET /api/v2/contentmanagement/status/{statusId}
        OAuth Scopes: content-management, content-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-status--statusId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/status/{statusId}',
            path_params={'statusId': status_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_contentmanagement_status_status_id(
        self,
        *,
        status_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Cancel the command for this status

        DELETE /api/v2/contentmanagement/status/{statusId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-status--statusId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/contentmanagement/status/{statusId}',
            path_params={'statusId': status_id},
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_usage(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Usage:
        """Get usage details.

        GET /api/v2/contentmanagement/usage
        OAuth Scopes: content-management, content-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-usage
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/usage',
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_workspaces(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkspaceEntityListing:
        """Get a list of workspaces.

        GET /api/v2/contentmanagement/workspaces
        OAuth Scopes: content-management, content-management:readonly
        Query params: pageSize, pageNumber, access, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces',
            query=query,
            query_collection_formats={'access': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_contentmanagement_workspaces(
        self,
        *,
        body: _schemas.WorkspaceCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workspace:
        """Create a group workspace

        POST /api/v2/contentmanagement/workspaces
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-workspaces
        """
        return self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/workspaces',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_workspace(
        self,
        *,
        workspace_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workspace:
        """Get a workspace.

        GET /api/v2/contentmanagement/workspaces/{workspaceId}
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}',
            path_params={'workspaceId': workspace_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_contentmanagement_workspace(
        self,
        *,
        workspace_id: str,
        body: _schemas.Workspace | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workspace:
        """Update a workspace

        PUT /api/v2/contentmanagement/workspaces/{workspaceId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-contentmanagement-workspaces--workspaceId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}',
            path_params={'workspaceId': workspace_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_contentmanagement_workspace(
        self,
        *,
        workspace_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a workspace

        DELETE /api/v2/contentmanagement/workspaces/{workspaceId}
        OAuth Scopes: content-management
        Query params: moveChildrenToWorkspaceId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-workspaces--workspaceId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}',
            path_params={'workspaceId': workspace_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_workspace_documents(
        self,
        *,
        workspace_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentEntityListing:
        """Get a list of documents.

        GET /api/v2/contentmanagement/workspaces/{workspaceId}/documents
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand, pageSize, pageNumber, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--documents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/documents',
            path_params={'workspaceId': workspace_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_workspace_members(
        self,
        *,
        workspace_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkspaceMemberEntityListing:
        """Get a list workspace members

        GET /api/v2/contentmanagement/workspaces/{workspaceId}/members
        OAuth Scopes: content-management, content-management:readonly
        Query params: pageSize, pageNumber, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--members
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/members',
            path_params={'workspaceId': workspace_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_workspace_member(
        self,
        *,
        workspace_id: str,
        member_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkspaceMember:
        """Get a workspace member

        GET /api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--members--memberId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}',
            path_params={'workspaceId': workspace_id, 'memberId': member_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_contentmanagement_workspace_member(
        self,
        *,
        workspace_id: str,
        member_id: str,
        body: _schemas.WorkspaceMember | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkspaceMember:
        """Add a member to a workspace

        PUT /api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-contentmanagement-workspaces--workspaceId--members--memberId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}',
            path_params={'workspaceId': workspace_id, 'memberId': member_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_contentmanagement_workspace_member(
        self,
        *,
        workspace_id: str,
        member_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete a member from a workspace

        DELETE /api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-workspaces--workspaceId--members--memberId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}',
            path_params={'workspaceId': workspace_id, 'memberId': member_id},
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_workspace_tagvalues(
        self,
        *,
        workspace_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TagValueEntityListing:
        """Get a list of workspace tags

        GET /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues
        OAuth Scopes: content-management, content-management:readonly
        Query params: value, pageSize, pageNumber, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--tagvalues
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues',
            path_params={'workspaceId': workspace_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_contentmanagement_workspace_tagvalues(
        self,
        *,
        workspace_id: str,
        body: _schemas.TagValue | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TagValue:
        """Create a workspace tag

        POST /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-workspaces--workspaceId--tagvalues
        """
        return self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues',
            path_params={'workspaceId': workspace_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_contentmanagement_workspace_tagvalues_query(
        self,
        *,
        workspace_id: str,
        body: _schemas.TagQueryRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TagValueEntityListing:
        """Perform a prefix query on tags in the workspace

        POST /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/query
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-workspaces--workspaceId--tagvalues-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/query',
            path_params={'workspaceId': workspace_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_contentmanagement_workspace_tagvalue(
        self,
        *,
        workspace_id: str,
        tag_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TagValue:
        """Get a workspace tag

        GET /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--tagvalues--tagId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}',
            path_params={'workspaceId': workspace_id, 'tagId': tag_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_contentmanagement_workspace_tagvalue(
        self,
        *,
        workspace_id: str,
        tag_id: str,
        body: _schemas.TagValue | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TagValue | None:
        """Update a workspace tag. Will update all documents with the new tag value.

        PUT /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-contentmanagement-workspaces--workspaceId--tagvalues--tagId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}',
            path_params={'workspaceId': workspace_id, 'tagId': tag_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_contentmanagement_workspace_tagvalue(
        self,
        *,
        workspace_id: str,
        tag_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete workspace tag

        DELETE /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-workspaces--workspaceId--tagvalues--tagId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}',
            path_params={'workspaceId': workspace_id, 'tagId': tag_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncContentManagementApi:
    """Asynchronous Content Management API (36 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_contentmanagement_documents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentEntityListing:
        """Get a list of documents.

        GET /api/v2/contentmanagement/documents
        OAuth Scopes: content-management, content-management:readonly
        Query params: workspaceId, name, expand, pageSize, pageNumber, sortBy, sortOrder
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-documents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/documents',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_contentmanagement_documents(
        self,
        *,
        body: _schemas.DocumentUpload | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Document:
        """Add a document.

        POST /api/v2/contentmanagement/documents
        OAuth Scopes: content-management
        Query params: copySource, moveSource, override
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-documents
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/documents',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_document(
        self,
        *,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Document:
        """Get a document.

        GET /api/v2/contentmanagement/documents/{documentId}
        OAuth Scopes: content-management, content-management:readonly
        Permissions (ANY): content_management_user
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-documents--documentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/documents/{documentId}',
            path_params={'documentId': document_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_contentmanagement_document(
        self,
        *,
        document_id: str,
        body: _schemas.DocumentUpdate | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Document:
        """Update a document.

        POST /api/v2/contentmanagement/documents/{documentId}
        OAuth Scopes: content-management
        Permissions (ANY): content_management_user
        Query params: expand, override
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-documents--documentId-
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/documents/{documentId}',
            path_params={'documentId': document_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_contentmanagement_document(
        self,
        *,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a document.

        DELETE /api/v2/contentmanagement/documents/{documentId}
        OAuth Scopes: content-management
        Permissions (ANY): content_management_user
        Query params: override
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-documents--documentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/contentmanagement/documents/{documentId}',
            path_params={'documentId': document_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_document_content(
        self,
        *,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DownloadResponse | None:
        """Download a document.

        GET /api/v2/contentmanagement/documents/{documentId}/content
        OAuth Scopes: content-management, content-management:readonly
        Permissions (ANY): content_management_user
        Query params: disposition, contentType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-documents--documentId--content
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/documents/{documentId}/content',
            path_params={'documentId': document_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_contentmanagement_document_content(
        self,
        *,
        document_id: str,
        body: _schemas.ReplaceRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReplaceResponse:
        """Replace the contents of a document.

        POST /api/v2/contentmanagement/documents/{documentId}/content
        OAuth Scopes: content-management
        Permissions (ANY): content_management_user
        Query params: override
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-documents--documentId--content
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/documents/{documentId}/content',
            path_params={'documentId': document_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_query(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryResults:
        """Query content

        GET /api/v2/contentmanagement/query
        OAuth Scopes: content-management, content-management:readonly
        Query params: pageSize, pageNumber, sortBy, sortOrder, queryPhrase, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-query
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/query',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_contentmanagement_query(
        self,
        *,
        body: _schemas.QueryRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.QueryResults:
        """Query content

        POST /api/v2/contentmanagement/query
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_securityprofiles(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SecurityProfileEntityListing:
        """Get a List of Security Profiles

        GET /api/v2/contentmanagement/securityprofiles
        OAuth Scopes: content-management, content-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-securityprofiles
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/securityprofiles',
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_securityprofile(
        self,
        *,
        security_profile_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SecurityProfile:
        """Get a Security Profile

        GET /api/v2/contentmanagement/securityprofiles/{securityProfileId}
        OAuth Scopes: content-management, content-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-securityprofiles--securityProfileId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/securityprofiles/{securityProfileId}',
            path_params={'securityProfileId': security_profile_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_shared_shared_id(
        self,
        *,
        shared_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SharedResponse | None:
        """Get shared documents. Securely download a shared document.

        GET /api/v2/contentmanagement/shared/{sharedId}
        OAuth Scopes: content-management, content-management:readonly
        Query params: disposition, contentType, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-shared--sharedId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/shared/{sharedId}',
            path_params={'sharedId': shared_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_shares(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ShareEntityListing:
        """Gets a list of shares.  You must specify at least one filter (e.g. entityId).

        GET /api/v2/contentmanagement/shares
        OAuth Scopes: content-management, content-management:readonly
        Query params: entityId, expand, pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-shares
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/shares',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_contentmanagement_shares(
        self,
        *,
        body: _schemas.CreateShareRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CreateShareResponse:
        """Creates a new share or updates an existing share if the entity has already been shared

        POST /api/v2/contentmanagement/shares
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-shares
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/shares',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_share(
        self,
        *,
        share_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Share:
        """Retrieve details about an existing share.

        GET /api/v2/contentmanagement/shares/{shareId}
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-shares--shareId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/shares/{shareId}',
            path_params={'shareId': share_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def delete_contentmanagement_share(
        self,
        *,
        share_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Deletes an existing share.

        DELETE /api/v2/contentmanagement/shares/{shareId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-shares--shareId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/contentmanagement/shares/{shareId}',
            path_params={'shareId': share_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_status(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommandStatusEntityListing:
        """Get a list of statuses for pending operations

        GET /api/v2/contentmanagement/status
        OAuth Scopes: content-management, content-management:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-status
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/status',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_status_status_id(
        self,
        *,
        status_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommandStatus:
        """Get a status.

        GET /api/v2/contentmanagement/status/{statusId}
        OAuth Scopes: content-management, content-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-status--statusId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/status/{statusId}',
            path_params={'statusId': status_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_contentmanagement_status_status_id(
        self,
        *,
        status_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Cancel the command for this status

        DELETE /api/v2/contentmanagement/status/{statusId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-status--statusId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/contentmanagement/status/{statusId}',
            path_params={'statusId': status_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_usage(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Usage:
        """Get usage details.

        GET /api/v2/contentmanagement/usage
        OAuth Scopes: content-management, content-management:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-usage
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/usage',
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_workspaces(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkspaceEntityListing:
        """Get a list of workspaces.

        GET /api/v2/contentmanagement/workspaces
        OAuth Scopes: content-management, content-management:readonly
        Query params: pageSize, pageNumber, access, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces',
            query=query,
            query_collection_formats={'access': 'multi', 'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_contentmanagement_workspaces(
        self,
        *,
        body: _schemas.WorkspaceCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workspace:
        """Create a group workspace

        POST /api/v2/contentmanagement/workspaces
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-workspaces
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/workspaces',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_workspace(
        self,
        *,
        workspace_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workspace:
        """Get a workspace.

        GET /api/v2/contentmanagement/workspaces/{workspaceId}
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}',
            path_params={'workspaceId': workspace_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_contentmanagement_workspace(
        self,
        *,
        workspace_id: str,
        body: _schemas.Workspace | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Workspace:
        """Update a workspace

        PUT /api/v2/contentmanagement/workspaces/{workspaceId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-contentmanagement-workspaces--workspaceId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}',
            path_params={'workspaceId': workspace_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_contentmanagement_workspace(
        self,
        *,
        workspace_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a workspace

        DELETE /api/v2/contentmanagement/workspaces/{workspaceId}
        OAuth Scopes: content-management
        Query params: moveChildrenToWorkspaceId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-workspaces--workspaceId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}',
            path_params={'workspaceId': workspace_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_workspace_documents(
        self,
        *,
        workspace_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentEntityListing:
        """Get a list of documents.

        GET /api/v2/contentmanagement/workspaces/{workspaceId}/documents
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand, pageSize, pageNumber, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--documents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/documents',
            path_params={'workspaceId': workspace_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_workspace_members(
        self,
        *,
        workspace_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkspaceMemberEntityListing:
        """Get a list workspace members

        GET /api/v2/contentmanagement/workspaces/{workspaceId}/members
        OAuth Scopes: content-management, content-management:readonly
        Query params: pageSize, pageNumber, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--members
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/members',
            path_params={'workspaceId': workspace_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_workspace_member(
        self,
        *,
        workspace_id: str,
        member_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkspaceMember:
        """Get a workspace member

        GET /api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--members--memberId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}',
            path_params={'workspaceId': workspace_id, 'memberId': member_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_contentmanagement_workspace_member(
        self,
        *,
        workspace_id: str,
        member_id: str,
        body: _schemas.WorkspaceMember | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WorkspaceMember:
        """Add a member to a workspace

        PUT /api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-contentmanagement-workspaces--workspaceId--members--memberId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}',
            path_params={'workspaceId': workspace_id, 'memberId': member_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_contentmanagement_workspace_member(
        self,
        *,
        workspace_id: str,
        member_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete a member from a workspace

        DELETE /api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-workspaces--workspaceId--members--memberId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/members/{memberId}',
            path_params={'workspaceId': workspace_id, 'memberId': member_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_workspace_tagvalues(
        self,
        *,
        workspace_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TagValueEntityListing:
        """Get a list of workspace tags

        GET /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues
        OAuth Scopes: content-management, content-management:readonly
        Query params: value, pageSize, pageNumber, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--tagvalues
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues',
            path_params={'workspaceId': workspace_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_contentmanagement_workspace_tagvalues(
        self,
        *,
        workspace_id: str,
        body: _schemas.TagValue | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TagValue:
        """Create a workspace tag

        POST /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-workspaces--workspaceId--tagvalues
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues',
            path_params={'workspaceId': workspace_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_contentmanagement_workspace_tagvalues_query(
        self,
        *,
        workspace_id: str,
        body: _schemas.TagQueryRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TagValueEntityListing:
        """Perform a prefix query on tags in the workspace

        POST /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/query
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-contentmanagement-workspaces--workspaceId--tagvalues-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/query',
            path_params={'workspaceId': workspace_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_contentmanagement_workspace_tagvalue(
        self,
        *,
        workspace_id: str,
        tag_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TagValue:
        """Get a workspace tag

        GET /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}
        OAuth Scopes: content-management, content-management:readonly
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-contentmanagement-workspaces--workspaceId--tagvalues--tagId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}',
            path_params={'workspaceId': workspace_id, 'tagId': tag_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_contentmanagement_workspace_tagvalue(
        self,
        *,
        workspace_id: str,
        tag_id: str,
        body: _schemas.TagValue | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TagValue | None:
        """Update a workspace tag. Will update all documents with the new tag value.

        PUT /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-contentmanagement-workspaces--workspaceId--tagvalues--tagId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}',
            path_params={'workspaceId': workspace_id, 'tagId': tag_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_contentmanagement_workspace_tagvalue(
        self,
        *,
        workspace_id: str,
        tag_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete workspace tag

        DELETE /api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}
        OAuth Scopes: content-management
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-contentmanagement-workspaces--workspaceId--tagvalues--tagId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/contentmanagement/workspaces/{workspaceId}/tagvalues/{tagId}',
            path_params={'workspaceId': workspace_id, 'tagId': tag_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['ContentManagementApi', 'AsyncContentManagementApi']
