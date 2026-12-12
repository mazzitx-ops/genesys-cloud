"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Knowledge (knowledge) — 130 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class KnowledgeApi:
    """Synchronous Knowledge API (130 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_knowledge_connections(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConnectionListing:
        """Get connections

        GET /api/v2/knowledge/connections
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:connection:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-connections
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/connections',
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_connections(
        self,
        *,
        body: _schemas.ConnectionCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConnectionCreateResponse:
        """Create new connection

        POST /api/v2/knowledge/connections
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:connection:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-connections
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/connections',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_connection(
        self,
        *,
        connection_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConnectionResponse:
        """Get connection

        GET /api/v2/knowledge/connections/{connectionId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:connection:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-connections--connectionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/connections/{connectionId}',
            path_params={'connectionId': connection_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_connection(
        self,
        *,
        connection_id: str,
        body: _schemas.ConnectionUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConnectionResponse:
        """Update connection

        PATCH /api/v2/knowledge/connections/{connectionId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:connection:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-connections--connectionId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/connections/{connectionId}',
            path_params={'connectionId': connection_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_connection(
        self,
        *,
        connection_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConnectionResponse | None:
        """Delete connection

        DELETE /api/v2/knowledge/connections/{connectionId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:connection:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-connections--connectionId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/connections/{connectionId}',
            path_params={'connectionId': connection_id},
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_connection_options(
        self,
        *,
        connection_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConnectionOptionListing:
        """Get connection options

        GET /api/v2/knowledge/connections/{connectionId}/options
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:connectionOptions:view
        Query params: after, pageSize, parentId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-connections--connectionId--options
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/connections/{connectionId}/options',
            path_params={'connectionId': connection_id},
            query=query,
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

    def post_knowledge_guest_sessions(
        self,
        *,
        body: _schemas.KnowledgeGuestSession | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeGuestSession:
        """Create guest session

        POST /api/v2/knowledge/guest/sessions
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_guest_session_categories(
        self,
        *,
        session_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuestCategoryResponseListing:
        """Get categories

        GET /api/v2/knowledge/guest/sessions/{sessionId}/categories
        Query params: before, after, pageSize, parentId, isRoot, name, sortBy, expand, includeDocumentCount
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-guest-sessions--sessionId--categories
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/categories',
            path_params={'sessionId': session_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_guest_session_documents(
        self,
        *,
        session_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeGuestDocumentResponseListing:
        """Get documents.

        GET /api/v2/knowledge/guest/sessions/{sessionId}/documents
        Query params: categoryId, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-guest-sessions--sessionId--documents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents',
            path_params={'sessionId': session_id},
            query=query,
            query_collection_formats={'categoryId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_guest_session_documents_answers(
        self,
        *,
        session_id: str,
        body: _schemas.KnowledgeDocumentsAnswerFilter | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeGuestAnswerDocumentsResponse:
        """Answer documents.

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/answers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents-answers
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/answers',
            path_params={'sessionId': session_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_guest_session_documents_presentations(
        self,
        *,
        session_id: str,
        body: _schemas.KnowledgeGuestDocumentPresentation | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Indicate that documents were presented to the user.

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/presentations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents-presentations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/presentations',
            path_params={'sessionId': session_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_guest_session_documents_search(
        self,
        *,
        session_id: str,
        body: _schemas.KnowledgeDocumentGuestSearchRequest | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentGuestSearch:
        """Search the documents in a guest session.

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/search
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/search',
            path_params={'sessionId': session_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_guest_session_documents_search_suggestions(
        self,
        *,
        session_id: str,
        body: _schemas.KnowledgeGuestDocumentSuggestionRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeGuestDocumentSuggestion:
        """Query the knowledge documents to provide suggestions for auto completion.

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/search/suggestions
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents-search-suggestions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/search/suggestions',
            path_params={'sessionId': session_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_guest_session_documents_search_search_id(
        self,
        *,
        session_id: str,
        search_id: str,
        body: _schemas.SearchUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update search result.

        PATCH /api/v2/knowledge/guest/sessions/{sessionId}/documents/search/{searchId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-guest-sessions--sessionId--documents-search--searchId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/search/{searchId}',
            path_params={'sessionId': session_id, 'searchId': search_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_guest_session_document(
        self,
        *,
        session_id: str,
        document_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeGuestDocumentResponse:
        """Get a knowledge document by ID.

        GET /api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-guest-sessions--sessionId--documents--documentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}',
            path_params={'sessionId': session_id, 'documentId': document_id},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_guest_session_document_copies(
        self,
        *,
        session_id: str,
        document_id: str,
        body: _schemas.KnowledgeGuestDocumentCopy | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Indicate that the document was copied by the user.

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/copies
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents--documentId--copies
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/copies',
            path_params={'sessionId': session_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_guest_session_document_feedback(
        self,
        *,
        session_id: str,
        document_id: str,
        body: _schemas.KnowledgeGuestDocumentFeedback | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeGuestDocumentFeedback:
        """Give feedback on a document

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/feedback
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents--documentId--feedback
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/feedback',
            path_params={'sessionId': session_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_guest_session_document_views(
        self,
        *,
        session_id: str,
        document_id: str,
        body: _schemas.KnowledgeGuestDocumentView | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Create view event for a document.

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/views
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents--documentId--views
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/views',
            path_params={'sessionId': session_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_integration_options(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeIntegrationOptionsResponse:
        """Get sync options available for a knowledge-connect integration

        GET /api/v2/knowledge/integrations/{integrationId}/options
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:integrationOptions:view
        Query params: knowledgeBaseIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-integrations--integrationId--options
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/integrations/{integrationId}/options',
            path_params={'integrationId': integration_id},
            query=query,
            query_collection_formats={'knowledgeBaseIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebases(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeBaseListing:
        """Get knowledge bases

        GET /api/v2/knowledge/knowledgebases
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgebase:view
        Query params: before, after, limit, pageSize, name, coreLanguage, published, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebases(
        self,
        *,
        body: _schemas.KnowledgeBaseCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeBase:
        """Create new knowledge base

        POST /api/v2/knowledge/knowledgebases
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:knowledgebase:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase(
        self,
        *,
        knowledge_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeBase:
        """Get knowledge base

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgebase:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}',
            path_params={'knowledgeBaseId': knowledge_base_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_knowledgebase(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeBaseUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeBase:
        """Update knowledge base

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:knowledgebase:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_knowledgebase(
        self,
        *,
        knowledge_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeBase | None:
        """Delete knowledge base

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgebase:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}',
            path_params={'knowledgeBaseId': knowledge_base_id},
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_categories(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoryResponseListing:
        """Get categories

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:category:view
        Query params: before, after, pageSize, parentId, isRoot, name, sortBy, expand, includeDocumentCount
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_categories(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.CategoryCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoryResponse:
        """Create new category

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:category:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_category(
        self,
        *,
        knowledge_base_id: str,
        category_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoryResponse:
        """Get category

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:category:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories--categoryId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'categoryId': category_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_knowledgebase_category(
        self,
        *,
        knowledge_base_id: str,
        category_id: str,
        body: _schemas.CategoryUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoryResponse:
        """Update category

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:category:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories--categoryId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'categoryId': category_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_knowledgebase_category(
        self,
        *,
        knowledge_base_id: str,
        category_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoryResponse | None:
        """Delete category

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:category:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories--categoryId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'categoryId': category_id},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_chunks_search(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentChunkRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentChunkResponse:
        """Search for chunks in a knowledge base

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/chunks/search
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgebase:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--chunks-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/chunks/search',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_knowledgebase_chunks_search_search_id(
        self,
        *,
        knowledge_base_id: str,
        search_id: str,
        body: _schemas.ChunkSearchRegisterRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Register chunk search result.

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/chunks/search/{searchId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:knowledgebase:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--chunks-search--searchId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/chunks/search/{searchId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'searchId': search_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_documents(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentResponseListing:
        """Get documents.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:document:view
        Query params: before, after, pageSize, interval, documentId, categoryId, includeSubcategories, includeDrafts, labelIds, expand, externalIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            query_collection_formats={'documentId': 'multi', 'categoryId': 'multi', 'labelIds': 'multi', 'expand': 'multi', 'externalIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_documents(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentReq | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentResponse:
        """Create document.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_documents_answers(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentsAnswerFilter | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeAnswerDocumentsResponse:
        """Answer documents.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/answers
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:document:view, knowledge:documentAnswer:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-answers
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/answers',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_documents_bulk_remove(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentBulkRemoveRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse:
        """Bulk remove documents.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/bulk/remove
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-bulk-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/bulk/remove',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_documents_bulk_update(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentBulkUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse:
        """Bulk update documents.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/bulk/update
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-bulk-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/bulk/update',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_documents_feedback(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentFeedbackResponseListing:
        """Get a list of feedback records given on documents in a knowledge base

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/feedback
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ANY): knowledge:feedback:view
        Query params: before, after, pageSize, onlyCommented, documentVersionId, documentVariationId, appType, queryType, userId, queueId, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-feedback
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/feedback',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_documents_presentations(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentPresentation | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Indicate that documents were presented to the user.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/presentations
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:documentPresentation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-presentations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/presentations',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_documents_query(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentQuery | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentQueryResponse:
        """Query for knowledge documents.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/query
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:document:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/query',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_documents_search(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentSearchRequest | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentSearch:
        """Search the documents in a knowledge base.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgebase:search
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_documents_search_suggestions(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentSuggestionRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentSuggestion:
        """Query the knowledge documents to provide suggestions for auto completion.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search/suggestions
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgebase:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-search-suggestions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search/suggestions',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_knowledgebase_documents_search_search_id(
        self,
        *,
        knowledge_base_id: str,
        search_id: str,
        body: _schemas.SearchUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update search result.

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search/{searchId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:search:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-search--searchId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search/{searchId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'searchId': search_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_documents_versions_bulk_add(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentBulkVersionAddRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse:
        """Bulk add document versions.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/versions/bulk/add
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:documentVersion:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-versions-bulk-add
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/versions/bulk/add',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_document(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentResponse:
        """Get document.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:document:view
        Query params: expand, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_knowledgebase_document(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        body: _schemas.KnowledgeDocumentReq | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentResponse:
        """Update document.

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_knowledgebase_document(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete document.

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_document_copies(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        body: _schemas.KnowledgeDocumentCopy | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Indicate that the document was copied by the user.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/copies
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:documentCopy:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--copies
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/copies',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_document_feedback(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentFeedbackResponseListing:
        """Get a list of feedback records given on a document

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ANY): knowledge:feedback:view
        Query params: before, after, pageSize, onlyCommented, documentVersionId, documentVariationId, appType, queryType, userId, queueId, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--feedback
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_document_feedback(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        body: _schemas.KnowledgeDocumentFeedback | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentFeedbackResponse:
        """Give feedback on a document

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback
        OAuth Scopes: knowledge
        Permissions (ANY): knowledge:feedback:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--feedback
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_document_feedback_feedback_id(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        feedback_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentFeedbackResponse:
        """Get a single feedback record given on a document

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback/{feedbackId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ANY): knowledge:feedback:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--feedback--feedbackId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback/{feedbackId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id, 'feedbackId': feedback_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_knowledgebase_document_feedback_feedback_id(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        feedback_id: str,
        body: _schemas.KnowledgeDocumentFeedbackUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentFeedbackResponse:
        """Update feedback on a document

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback/{feedbackId}
        OAuth Scopes: knowledge
        Permissions (ANY): knowledge:feedback:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--feedback--feedbackId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback/{feedbackId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id, 'feedbackId': feedback_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_document_variations(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentVariationResponseListing:
        """Get variations for a document.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:document:view
        Query params: before, after, pageSize, documentState, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_document_variations(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        body: _schemas.DocumentVariationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentVariationResponse:
        """Create a variation for a document.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations
        OAuth Scopes: knowledge
        Permissions (ANY): knowledge:document:add, knowledge:document:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_document_variation(
        self,
        *,
        document_variation_id: str,
        document_id: str,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentVariationResponse:
        """Get a variation for a document.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:document:view
        Query params: documentState, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations--documentVariationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}',
            path_params={'documentVariationId': document_variation_id, 'documentId': document_id, 'knowledgeBaseId': knowledge_base_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_knowledgebase_document_variation(
        self,
        *,
        document_variation_id: str,
        document_id: str,
        knowledge_base_id: str,
        body: _schemas.DocumentVariationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentVariationResponse:
        """Update a variation for a document.

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations--documentVariationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}',
            path_params={'documentVariationId': document_variation_id, 'documentId': document_id, 'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_knowledgebase_document_variation(
        self,
        *,
        document_variation_id: str,
        document_id: str,
        knowledge_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a variation for a document.

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}
        OAuth Scopes: knowledge
        Permissions (ANY): knowledge:document:delete, knowledge:document:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations--documentVariationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}',
            path_params={'documentVariationId': document_variation_id, 'documentId': document_id, 'knowledgeBaseId': knowledge_base_id},
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_document_versions(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentVersionListing:
        """Get document versions.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:documentVersion:view
        Query params: before, after, pageSize, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_document_versions(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        body: _schemas.KnowledgeDocumentVersion | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentVersion:
        """Creates or restores a document version.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:documentVersion:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_document_version(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentVersion:
        """Get document version.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:documentVersion:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id, 'versionId': version_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_document_version_variations(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentVersionVariationListing:
        """Get variations for the given document version.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}/variations
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:documentVersion:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions--versionId--variations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}/variations',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id, 'versionId': version_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_document_version_variation(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        version_id: str,
        variation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentVersionVariation:
        """Get variation for the given document version.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}/variations/{variationId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:documentVersion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions--versionId--variations--variationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}/variations/{variationId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id, 'versionId': version_id, 'variationId': variation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_document_views(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        body: _schemas.KnowledgeDocumentView | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Create view for a document.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/views
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:documentView:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--views
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/views',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_export_jobs(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeExportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeExportJobResponse:
        """Create export job

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:exportJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--export-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_export_job(
        self,
        *,
        knowledge_base_id: str,
        export_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeExportJobResponse:
        """Get export job report

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs/{exportJobId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:exportJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--export-jobs--exportJobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs/{exportJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'exportJobId': export_job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_knowledgebase_export_job(
        self,
        *,
        knowledge_base_id: str,
        export_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete export job

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs/{exportJobId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:exportJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--export-jobs--exportJobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs/{exportJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'exportJobId': export_job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_import_jobs(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeImportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeImportJobResponse:
        """Create import job

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:importJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--import-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_import_job(
        self,
        *,
        knowledge_base_id: str,
        import_job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeImportJobResponse:
        """Get import job report

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:importJob:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--import-jobs--importJobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'importJobId': import_job_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_knowledgebase_import_job(
        self,
        *,
        knowledge_base_id: str,
        import_job_id: str,
        body: _schemas.ImportStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeImportJobResponse:
        """Start import job

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:importJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--import-jobs--importJobId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'importJobId': import_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_knowledgebase_import_job(
        self,
        *,
        knowledge_base_id: str,
        import_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete import job

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:importJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--import-jobs--importJobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'importJobId': import_job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_labels(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LabelListing:
        """Get labels

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:label:view
        Query params: before, after, pageSize, name, includeDocumentCount
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_labels(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.LabelCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LabelResponse:
        """Create new label

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:label:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_label(
        self,
        *,
        knowledge_base_id: str,
        label_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LabelResponse:
        """Get label

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:label:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels--labelId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'labelId': label_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_knowledgebase_label(
        self,
        *,
        knowledge_base_id: str,
        label_id: str,
        body: _schemas.LabelUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LabelResponse:
        """Update label

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:label:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels--labelId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'labelId': label_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_knowledgebase_label(
        self,
        *,
        knowledge_base_id: str,
        label_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LabelResponse | None:
        """Delete label

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:label:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels--labelId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'labelId': label_id},
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_operations(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OperationListing:
        """Get operations

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/operations
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:importExportOperationsList:view
        Query params: before, after, pageSize, userId, type, status, interval, sourceId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--operations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/operations',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            query_collection_formats={'userId': 'multi', 'type': 'multi', 'status': 'multi', 'sourceId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_operations_users_query(
        self,
        *,
        knowledge_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OperationCreatorUserResponse:
        """Get ids of operation creator users and oauth clients

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/operations/users/query
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:importExportOperationsList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--operations-users-query
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/operations/users/query',
            path_params={'knowledgeBaseId': knowledge_base_id},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_parse_jobs(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeParseJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeParseJobResponse:
        """Create parse job

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:importJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--parse-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_parse_job(
        self,
        *,
        knowledge_base_id: str,
        parse_job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeParseJobResponse:
        """Get parse job report

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:importJob:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--parse-jobs--parseJobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'parseJobId': parse_job_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_knowledgebase_parse_job(
        self,
        *,
        knowledge_base_id: str,
        parse_job_id: str,
        body: _schemas.KnowledgeParseJobRequestPatch | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Send update to the parse operation

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:importJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--parse-jobs--parseJobId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'parseJobId': parse_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_parse_job_import(
        self,
        *,
        knowledge_base_id: str,
        parse_job_id: str,
        body: _schemas.KnowledgeParseJobRequestImport | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Import the parsed articles

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}/import
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:importJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--parse-jobs--parseJobId--import
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}/import',
            path_params={'knowledgeBaseId': knowledge_base_id, 'parseJobId': parse_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_sources(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.SourceBaseResponse]:
        """Get Knowledge integration sources

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:integrationSource:view
        Query params: type, expand, ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            query_collection_formats={'expand': 'multi', 'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_sources_salesforce(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.SalesforceSourceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSyncJobResponse:
        """Create Salesforce Knowledge integration source

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_sources_salesforce_source_id(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SalesforceSourceResponse:
        """Get Salesforce Knowledge integration source

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:integrationSource:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce--sourceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_knowledge_knowledgebase_sources_salesforce_source_id(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        body: _schemas.SalesforceSourceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SalesforceSourceResponse:
        """Update Salesforce Knowledge integration source

        PUT /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce--sourceId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_knowledgebase_sources_salesforce_source_id(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Salesforce Knowledge integration source

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce--sourceId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_sources_salesforce_source_id_sync(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        body: _schemas.KnowledgeSyncRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SourceSyncResponse:
        """Start sync on Salesforce Knowledge integration source

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}/sync
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce--sourceId--sync
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}/sync',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_sources_servicenow(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.ServiceNowSourceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSyncJobResponse:
        """Create ServiceNow Knowledge integration source

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_sources_servicenow_source_id(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServiceNowSourceResponse:
        """Get ServiceNow Knowledge integration source

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:integrationSource:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow--sourceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_knowledge_knowledgebase_sources_servicenow_source_id(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        body: _schemas.ServiceNowSourceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServiceNowSourceResponse:
        """Update ServiceNow Knowledge integration source

        PUT /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow--sourceId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_knowledgebase_sources_servicenow_source_id(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete ServiceNow Knowledge integration source

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow--sourceId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_sources_servicenow_source_id_sync(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        body: _schemas.KnowledgeSyncRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SourceSyncResponse:
        """Start synchronization on ServiceNow Knowledge integration source

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}/sync
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow--sourceId--sync
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}/sync',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_knowledgebase_synchronize_jobs(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeSyncJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSyncJobResponse:
        """Create synchronization job

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:syncJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--synchronize-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_synchronize_job(
        self,
        *,
        knowledge_base_id: str,
        sync_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSyncJobResponse:
        """Get synchronization job report

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:syncJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--synchronize-jobs--syncJobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'syncJobId': sync_job_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_knowledgebase_synchronize_job(
        self,
        *,
        knowledge_base_id: str,
        sync_job_id: str,
        body: _schemas.SyncStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSyncJobResponse:
        """Update synchronization job

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:syncJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--synchronize-jobs--syncJobId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'syncJobId': sync_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_knowledgebase_synchronize_job(
        self,
        *,
        knowledge_base_id: str,
        sync_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete synchronization job

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:syncJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--synchronize-jobs--syncJobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'syncJobId': sync_job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_unanswered_groups(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnansweredGroups:
        """Get knowledge base unanswered groups

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:groups:view
        Query params: app, dateStart, dateEnd
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--unanswered-groups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_unanswered_group(
        self,
        *,
        knowledge_base_id: str,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnansweredGroup:
        """Get knowledge base unanswered group for a particular groupId

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:groups:view
        Query params: app, dateStart, dateEnd
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--unanswered-groups--groupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'groupId': group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_knowledgebase_unanswered_group_phrasegroup(
        self,
        *,
        knowledge_base_id: str,
        group_id: str,
        phrase_group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnansweredPhraseGroup:
        """Get knowledge base unanswered phrase group for a particular phraseGroupId

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}/phrasegroups/{phraseGroupId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:groups:view
        Query params: app, dateStart, dateEnd
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--unanswered-groups--groupId--phrasegroups--phraseGroupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}/phrasegroups/{phraseGroupId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'groupId': group_id, 'phraseGroupId': phrase_group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_knowledgebase_unanswered_group_phrasegroup(
        self,
        *,
        knowledge_base_id: str,
        group_id: str,
        phrase_group_id: str,
        body: _schemas.UnansweredPhraseGroupPatchRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnansweredPhraseGroupUpdateResponse:
        """Update a Knowledge base unanswered phrase group

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}/phrasegroups/{phraseGroupId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:edit, knowledge:groups:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--unanswered-groups--groupId--phrasegroups--phraseGroupId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}/phrasegroups/{phraseGroupId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'groupId': group_id, 'phraseGroupId': phrase_group_id},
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

    def post_knowledge_search(
        self,
        *,
        body: _schemas.KnowledgeSourcesSearchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSourcesSearchResponse:
        """Get Knowledge Search

        POST /api/v2/knowledge/search
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgeSetting:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_search_preview(
        self,
        *,
        body: _schemas.KnowledgeSearchPreviewRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSearchPreviewResponse:
        """Get Knowledge Search Preview

        POST /api/v2/knowledge/search/preview
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgeSetting:searchPreview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-search-preview
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/search/preview',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSettingListing:
        """Get Knowledge settings.

        GET /api/v2/knowledge/settings
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgeSetting:view
        Query params: before, after, pageSize, name, sourceId, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_settings(
        self,
        *,
        body: _schemas.KnowledgeSettingsRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSettingsResponse:
        """Create Knowledge setting.

        POST /api/v2/knowledge/settings
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:knowledgeSetting:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-settings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_setting(
        self,
        *,
        knowledge_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSettingsResponse:
        """Get Knowledge setting.

        GET /api/v2/knowledge/settings/{knowledgeSettingId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgeSetting:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-settings--knowledgeSettingId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/settings/{knowledgeSettingId}',
            path_params={'knowledgeSettingId': knowledge_setting_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_setting(
        self,
        *,
        knowledge_setting_id: str,
        body: _schemas.KnowledgeSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSettingsResponse:
        """Update Knowledge setting.

        PATCH /api/v2/knowledge/settings/{knowledgeSettingId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:knowledgeSetting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-settings--knowledgeSettingId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/settings/{knowledgeSettingId}',
            path_params={'knowledgeSettingId': knowledge_setting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_setting(
        self,
        *,
        knowledge_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Knowledge setting.

        DELETE /api/v2/knowledge/settings/{knowledgeSettingId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:knowledgeSetting:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-settings--knowledgeSettingId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/settings/{knowledgeSettingId}',
            path_params={'knowledgeSettingId': knowledge_setting_id},
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_sources(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SourceExpandableListing:
        """List sources

        GET /api/v2/knowledge/sources
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:source:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_sources(
        self,
        *,
        body: _schemas.V3SourceCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SourceDetailedResponse:
        """Create a new source

        POST /api/v2/knowledge/sources
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:source:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/sources',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_sources_files_counts(
        self,
        *,
        body: _schemas.V3SourceFileCountsRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SourceFileCountsResponse:
        """Get per-source file counts for the selected tag filter

        POST /api/v2/knowledge/sources/files/counts
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:sourceFileCount:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources-files-counts
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/sources/files/counts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_sources_synchronizations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationListing:
        """Get synchronizations of all sources of the organization.

        GET /api/v2/knowledge/sources/synchronizations
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronization:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources-synchronizations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/synchronizations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_sources_tags(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrgV3SourcesTagsResponse:
        """Get tags across sources for the organization

        GET /api/v2/knowledge/sources/tags
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:sourceTagList:view
        Query params: pageNumber, pageSize, tagName, sourceIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources-tags
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/tags',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_sources_tags_grouped(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SourceTagsGroupedResponse:
        """Get tags grouped by source for the organization

        GET /api/v2/knowledge/sources/tags/grouped
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:sourceTagList:view
        Query params: pageNumber, pageSize, tagName
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources-tags-grouped
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/tags/grouped',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_source(
        self,
        *,
        source_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SourceExpandableResponse:
        """Get source

        GET /api/v2/knowledge/sources/{sourceId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:source:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}',
            path_params={'sourceId': source_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_knowledge_source(
        self,
        *,
        source_id: str,
        body: _schemas.V3SourceUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SourceDetailedResponse:
        """Update the source

        PUT /api/v2/knowledge/sources/{sourceId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:source:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-knowledge-sources--sourceId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/knowledge/sources/{sourceId}',
            path_params={'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_source(
        self,
        *,
        source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete source

        DELETE /api/v2/knowledge/sources/{sourceId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:source:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-sources--sourceId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/sources/{sourceId}',
            path_params={'sourceId': source_id},
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_source_synchronizations(
        self,
        *,
        source_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationListing:
        """Get synchronizations of a source.

        GET /api/v2/knowledge/sources/{sourceId}/synchronizations
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronization:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations',
            path_params={'sourceId': source_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_source_synchronizations(
        self,
        *,
        source_id: str,
        body: _schemas.V3StartManualSyncRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3Synchronization:
        """Start a manual synchronization from a source.

        POST /api/v2/knowledge/sources/{sourceId}/synchronizations
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:synchronization:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources--sourceId--synchronizations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations',
            path_params={'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_source_synchronization(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3Synchronization:
        """Get a specific synchronization of a source.

        GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_knowledge_source_synchronization(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        body: _schemas.V3SynchronizationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3Synchronization:
        """Update synchronization.

        PATCH /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:synchronization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_source_synchronization_deletions(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationDeletionListing:
        """Get deletion entries associated with the synchronization.

        GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronizationFileDeletion:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--deletions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_source_synchronization_deletions(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        body: _schemas.V3SynchronizationFileDeletionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationDeletion:
        """Mark a previously synced file for deletion in the synchronization.

        POST /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:synchronization:deleteFile
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--deletions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_source_synchronization_deletion(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        file_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationDeletion:
        """Get a deletion entry associated with the synchronization

        GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions/{fileId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronizationFileDeletion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--deletions--fileId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions/{fileId}',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id, 'fileId': file_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_source_synchronization_deletion(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        file_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a deletion entry associated with the synchronization

        DELETE /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions/{fileId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:synchronizationFileDeletion:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--deletions--fileId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions/{fileId}',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id, 'fileId': file_id},
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_source_synchronization_uploads(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationUploadListing:
        """Get file upload entries associated with the synchronization

        GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronizationFileUpload:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--uploads
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_knowledge_source_synchronization_uploads(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        body: _schemas.V3SynchronizationUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationUploadUrlResponse:
        """Create presigned URL for uploading a file in the synchronization.

        POST /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:synchronization:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--uploads
        """
        return self._http.request(
            method='POST',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_knowledge_source_synchronization_upload(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        file_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationUpload:
        """Get a file upload entry associated with the synchronization

        GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads/{fileId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronizationFileUpload:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--uploads--fileId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads/{fileId}',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id, 'fileId': file_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_knowledge_source_synchronization_upload(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        file_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a file upload entry associated with the synchronization

        DELETE /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads/{fileId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:synchronizationFileUpload:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--uploads--fileId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads/{fileId}',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id, 'fileId': file_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncKnowledgeApi:
    """Asynchronous Knowledge API (130 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_knowledge_connections(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConnectionListing:
        """Get connections

        GET /api/v2/knowledge/connections
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:connection:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-connections
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/connections',
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_connections(
        self,
        *,
        body: _schemas.ConnectionCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConnectionCreateResponse:
        """Create new connection

        POST /api/v2/knowledge/connections
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:connection:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-connections
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/connections',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_connection(
        self,
        *,
        connection_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConnectionResponse:
        """Get connection

        GET /api/v2/knowledge/connections/{connectionId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:connection:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-connections--connectionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/connections/{connectionId}',
            path_params={'connectionId': connection_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_connection(
        self,
        *,
        connection_id: str,
        body: _schemas.ConnectionUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConnectionResponse:
        """Update connection

        PATCH /api/v2/knowledge/connections/{connectionId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:connection:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-connections--connectionId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/connections/{connectionId}',
            path_params={'connectionId': connection_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_connection(
        self,
        *,
        connection_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConnectionResponse | None:
        """Delete connection

        DELETE /api/v2/knowledge/connections/{connectionId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:connection:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-connections--connectionId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/connections/{connectionId}',
            path_params={'connectionId': connection_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_connection_options(
        self,
        *,
        connection_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConnectionOptionListing:
        """Get connection options

        GET /api/v2/knowledge/connections/{connectionId}/options
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:connectionOptions:view
        Query params: after, pageSize, parentId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-connections--connectionId--options
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/connections/{connectionId}/options',
            path_params={'connectionId': connection_id},
            query=query,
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

    async def post_knowledge_guest_sessions(
        self,
        *,
        body: _schemas.KnowledgeGuestSession | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeGuestSession:
        """Create guest session

        POST /api/v2/knowledge/guest/sessions
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_guest_session_categories(
        self,
        *,
        session_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GuestCategoryResponseListing:
        """Get categories

        GET /api/v2/knowledge/guest/sessions/{sessionId}/categories
        Query params: before, after, pageSize, parentId, isRoot, name, sortBy, expand, includeDocumentCount
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-guest-sessions--sessionId--categories
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/categories',
            path_params={'sessionId': session_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_guest_session_documents(
        self,
        *,
        session_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeGuestDocumentResponseListing:
        """Get documents.

        GET /api/v2/knowledge/guest/sessions/{sessionId}/documents
        Query params: categoryId, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-guest-sessions--sessionId--documents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents',
            path_params={'sessionId': session_id},
            query=query,
            query_collection_formats={'categoryId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_guest_session_documents_answers(
        self,
        *,
        session_id: str,
        body: _schemas.KnowledgeDocumentsAnswerFilter | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeGuestAnswerDocumentsResponse:
        """Answer documents.

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/answers
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents-answers
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/answers',
            path_params={'sessionId': session_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_guest_session_documents_presentations(
        self,
        *,
        session_id: str,
        body: _schemas.KnowledgeGuestDocumentPresentation | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Indicate that documents were presented to the user.

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/presentations
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents-presentations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/presentations',
            path_params={'sessionId': session_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_guest_session_documents_search(
        self,
        *,
        session_id: str,
        body: _schemas.KnowledgeDocumentGuestSearchRequest | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentGuestSearch:
        """Search the documents in a guest session.

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/search
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/search',
            path_params={'sessionId': session_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_guest_session_documents_search_suggestions(
        self,
        *,
        session_id: str,
        body: _schemas.KnowledgeGuestDocumentSuggestionRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeGuestDocumentSuggestion:
        """Query the knowledge documents to provide suggestions for auto completion.

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/search/suggestions
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents-search-suggestions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/search/suggestions',
            path_params={'sessionId': session_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_guest_session_documents_search_search_id(
        self,
        *,
        session_id: str,
        search_id: str,
        body: _schemas.SearchUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update search result.

        PATCH /api/v2/knowledge/guest/sessions/{sessionId}/documents/search/{searchId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-guest-sessions--sessionId--documents-search--searchId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/search/{searchId}',
            path_params={'sessionId': session_id, 'searchId': search_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_guest_session_document(
        self,
        *,
        session_id: str,
        document_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeGuestDocumentResponse:
        """Get a knowledge document by ID.

        GET /api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-guest-sessions--sessionId--documents--documentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}',
            path_params={'sessionId': session_id, 'documentId': document_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_guest_session_document_copies(
        self,
        *,
        session_id: str,
        document_id: str,
        body: _schemas.KnowledgeGuestDocumentCopy | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Indicate that the document was copied by the user.

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/copies
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents--documentId--copies
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/copies',
            path_params={'sessionId': session_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_guest_session_document_feedback(
        self,
        *,
        session_id: str,
        document_id: str,
        body: _schemas.KnowledgeGuestDocumentFeedback | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeGuestDocumentFeedback:
        """Give feedback on a document

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/feedback
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents--documentId--feedback
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/feedback',
            path_params={'sessionId': session_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_guest_session_document_views(
        self,
        *,
        session_id: str,
        document_id: str,
        body: _schemas.KnowledgeGuestDocumentView | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Create view event for a document.

        POST /api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/views
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-guest-sessions--sessionId--documents--documentId--views
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/guest/sessions/{sessionId}/documents/{documentId}/views',
            path_params={'sessionId': session_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_integration_options(
        self,
        *,
        integration_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeIntegrationOptionsResponse:
        """Get sync options available for a knowledge-connect integration

        GET /api/v2/knowledge/integrations/{integrationId}/options
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:integrationOptions:view
        Query params: knowledgeBaseIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-integrations--integrationId--options
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/integrations/{integrationId}/options',
            path_params={'integrationId': integration_id},
            query=query,
            query_collection_formats={'knowledgeBaseIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebases(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeBaseListing:
        """Get knowledge bases

        GET /api/v2/knowledge/knowledgebases
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgebase:view
        Query params: before, after, limit, pageSize, name, coreLanguage, published, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebases(
        self,
        *,
        body: _schemas.KnowledgeBaseCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeBase:
        """Create new knowledge base

        POST /api/v2/knowledge/knowledgebases
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:knowledgebase:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase(
        self,
        *,
        knowledge_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeBase:
        """Get knowledge base

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgebase:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}',
            path_params={'knowledgeBaseId': knowledge_base_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_knowledgebase(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeBaseUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeBase:
        """Update knowledge base

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:knowledgebase:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_knowledgebase(
        self,
        *,
        knowledge_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeBase | None:
        """Delete knowledge base

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgebase:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}',
            path_params={'knowledgeBaseId': knowledge_base_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_categories(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoryResponseListing:
        """Get categories

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:category:view
        Query params: before, after, pageSize, parentId, isRoot, name, sortBy, expand, includeDocumentCount
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_categories(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.CategoryCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoryResponse:
        """Create new category

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:category:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_category(
        self,
        *,
        knowledge_base_id: str,
        category_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoryResponse:
        """Get category

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:category:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories--categoryId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'categoryId': category_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_knowledgebase_category(
        self,
        *,
        knowledge_base_id: str,
        category_id: str,
        body: _schemas.CategoryUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoryResponse:
        """Update category

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:category:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories--categoryId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'categoryId': category_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_knowledgebase_category(
        self,
        *,
        knowledge_base_id: str,
        category_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CategoryResponse | None:
        """Delete category

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:category:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--categories--categoryId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/categories/{categoryId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'categoryId': category_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_chunks_search(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentChunkRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentChunkResponse:
        """Search for chunks in a knowledge base

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/chunks/search
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgebase:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--chunks-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/chunks/search',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_knowledgebase_chunks_search_search_id(
        self,
        *,
        knowledge_base_id: str,
        search_id: str,
        body: _schemas.ChunkSearchRegisterRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Register chunk search result.

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/chunks/search/{searchId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:knowledgebase:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--chunks-search--searchId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/chunks/search/{searchId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'searchId': search_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_documents(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentResponseListing:
        """Get documents.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:document:view
        Query params: before, after, pageSize, interval, documentId, categoryId, includeSubcategories, includeDrafts, labelIds, expand, externalIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            query_collection_formats={'documentId': 'multi', 'categoryId': 'multi', 'labelIds': 'multi', 'expand': 'multi', 'externalIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_documents(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentReq | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentResponse:
        """Create document.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_documents_answers(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentsAnswerFilter | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeAnswerDocumentsResponse:
        """Answer documents.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/answers
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:document:view, knowledge:documentAnswer:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-answers
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/answers',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_documents_bulk_remove(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentBulkRemoveRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse:
        """Bulk remove documents.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/bulk/remove
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-bulk-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/bulk/remove',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_documents_bulk_update(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentBulkUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse:
        """Bulk update documents.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/bulk/update
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-bulk-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/bulk/update',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_documents_feedback(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentFeedbackResponseListing:
        """Get a list of feedback records given on documents in a knowledge base

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/feedback
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ANY): knowledge:feedback:view
        Query params: before, after, pageSize, onlyCommented, documentVersionId, documentVariationId, appType, queryType, userId, queueId, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-feedback
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/feedback',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_documents_presentations(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentPresentation | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Indicate that documents were presented to the user.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/presentations
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:documentPresentation:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-presentations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/presentations',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_documents_query(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentQuery | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentQueryResponse:
        """Query for knowledge documents.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/query
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:document:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/query',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_documents_search(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentSearchRequest | _t.Mapping[str, _t.Any] | None = None,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentSearch:
        """Search the documents in a knowledge base.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgebase:search
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_documents_search_suggestions(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentSuggestionRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentSuggestion:
        """Query the knowledge documents to provide suggestions for auto completion.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search/suggestions
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgebase:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-search-suggestions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search/suggestions',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_knowledgebase_documents_search_search_id(
        self,
        *,
        knowledge_base_id: str,
        search_id: str,
        body: _schemas.SearchUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update search result.

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search/{searchId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:search:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-search--searchId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/search/{searchId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'searchId': search_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_documents_versions_bulk_add(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeDocumentBulkVersionAddRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkResponse:
        """Bulk add document versions.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/versions/bulk/add
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:documentVersion:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents-versions-bulk-add
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/versions/bulk/add',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_document(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentResponse:
        """Get document.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:document:view
        Query params: expand, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_knowledgebase_document(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        body: _schemas.KnowledgeDocumentReq | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentResponse:
        """Update document.

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_knowledgebase_document(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete document.

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_document_copies(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        body: _schemas.KnowledgeDocumentCopy | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Indicate that the document was copied by the user.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/copies
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:documentCopy:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--copies
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/copies',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_document_feedback(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentFeedbackResponseListing:
        """Get a list of feedback records given on a document

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ANY): knowledge:feedback:view
        Query params: before, after, pageSize, onlyCommented, documentVersionId, documentVariationId, appType, queryType, userId, queueId, state
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--feedback
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_document_feedback(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        body: _schemas.KnowledgeDocumentFeedback | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentFeedbackResponse:
        """Give feedback on a document

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback
        OAuth Scopes: knowledge
        Permissions (ANY): knowledge:feedback:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--feedback
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_document_feedback_feedback_id(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        feedback_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentFeedbackResponse:
        """Get a single feedback record given on a document

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback/{feedbackId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ANY): knowledge:feedback:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--feedback--feedbackId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback/{feedbackId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id, 'feedbackId': feedback_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_knowledgebase_document_feedback_feedback_id(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        feedback_id: str,
        body: _schemas.KnowledgeDocumentFeedbackUpdateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentFeedbackResponse:
        """Update feedback on a document

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback/{feedbackId}
        OAuth Scopes: knowledge
        Permissions (ANY): knowledge:feedback:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--feedback--feedbackId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/feedback/{feedbackId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id, 'feedbackId': feedback_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_document_variations(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentVariationResponseListing:
        """Get variations for a document.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:document:view
        Query params: before, after, pageSize, documentState, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_document_variations(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        body: _schemas.DocumentVariationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentVariationResponse:
        """Create a variation for a document.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations
        OAuth Scopes: knowledge
        Permissions (ANY): knowledge:document:add, knowledge:document:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_document_variation(
        self,
        *,
        document_variation_id: str,
        document_id: str,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentVariationResponse:
        """Get a variation for a document.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:document:view
        Query params: documentState, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations--documentVariationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}',
            path_params={'documentVariationId': document_variation_id, 'documentId': document_id, 'knowledgeBaseId': knowledge_base_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_knowledgebase_document_variation(
        self,
        *,
        document_variation_id: str,
        document_id: str,
        knowledge_base_id: str,
        body: _schemas.DocumentVariationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DocumentVariationResponse:
        """Update a variation for a document.

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations--documentVariationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}',
            path_params={'documentVariationId': document_variation_id, 'documentId': document_id, 'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_knowledgebase_document_variation(
        self,
        *,
        document_variation_id: str,
        document_id: str,
        knowledge_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a variation for a document.

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}
        OAuth Scopes: knowledge
        Permissions (ANY): knowledge:document:delete, knowledge:document:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--variations--documentVariationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/variations/{documentVariationId}',
            path_params={'documentVariationId': document_variation_id, 'documentId': document_id, 'knowledgeBaseId': knowledge_base_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_document_versions(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentVersionListing:
        """Get document versions.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:documentVersion:view
        Query params: before, after, pageSize, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_document_versions(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        body: _schemas.KnowledgeDocumentVersion | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentVersion:
        """Creates or restores a document version.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:documentVersion:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_document_version(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentVersion:
        """Get document version.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:documentVersion:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id, 'versionId': version_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_document_version_variations(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentVersionVariationListing:
        """Get variations for the given document version.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}/variations
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:documentVersion:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions--versionId--variations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}/variations',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id, 'versionId': version_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_document_version_variation(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        version_id: str,
        variation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeDocumentVersionVariation:
        """Get variation for the given document version.

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}/variations/{variationId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:documentVersion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--versions--versionId--variations--variationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/versions/{versionId}/variations/{variationId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id, 'versionId': version_id, 'variationId': variation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_document_views(
        self,
        *,
        knowledge_base_id: str,
        document_id: str,
        body: _schemas.KnowledgeDocumentView | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Create view for a document.

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/views
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:documentView:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--documents--documentId--views
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/documents/{documentId}/views',
            path_params={'knowledgeBaseId': knowledge_base_id, 'documentId': document_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_export_jobs(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeExportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeExportJobResponse:
        """Create export job

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:exportJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--export-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_export_job(
        self,
        *,
        knowledge_base_id: str,
        export_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeExportJobResponse:
        """Get export job report

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs/{exportJobId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:exportJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--export-jobs--exportJobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs/{exportJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'exportJobId': export_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_knowledgebase_export_job(
        self,
        *,
        knowledge_base_id: str,
        export_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete export job

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs/{exportJobId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:exportJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--export-jobs--exportJobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/export/jobs/{exportJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'exportJobId': export_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_import_jobs(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeImportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeImportJobResponse:
        """Create import job

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:importJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--import-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_import_job(
        self,
        *,
        knowledge_base_id: str,
        import_job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeImportJobResponse:
        """Get import job report

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:importJob:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--import-jobs--importJobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'importJobId': import_job_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_knowledgebase_import_job(
        self,
        *,
        knowledge_base_id: str,
        import_job_id: str,
        body: _schemas.ImportStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeImportJobResponse:
        """Start import job

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:importJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--import-jobs--importJobId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'importJobId': import_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_knowledgebase_import_job(
        self,
        *,
        knowledge_base_id: str,
        import_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete import job

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:importJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--import-jobs--importJobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/import/jobs/{importJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'importJobId': import_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_labels(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LabelListing:
        """Get labels

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:label:view
        Query params: before, after, pageSize, name, includeDocumentCount
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_labels(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.LabelCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LabelResponse:
        """Create new label

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:label:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_label(
        self,
        *,
        knowledge_base_id: str,
        label_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LabelResponse:
        """Get label

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:label:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels--labelId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'labelId': label_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_knowledgebase_label(
        self,
        *,
        knowledge_base_id: str,
        label_id: str,
        body: _schemas.LabelUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LabelResponse:
        """Update label

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:label:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels--labelId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'labelId': label_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_knowledgebase_label(
        self,
        *,
        knowledge_base_id: str,
        label_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LabelResponse | None:
        """Delete label

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:label:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--labels--labelId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/labels/{labelId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'labelId': label_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_operations(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OperationListing:
        """Get operations

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/operations
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:importExportOperationsList:view
        Query params: before, after, pageSize, userId, type, status, interval, sourceId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--operations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/operations',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            query_collection_formats={'userId': 'multi', 'type': 'multi', 'status': 'multi', 'sourceId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_operations_users_query(
        self,
        *,
        knowledge_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OperationCreatorUserResponse:
        """Get ids of operation creator users and oauth clients

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/operations/users/query
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:importExportOperationsList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--operations-users-query
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/operations/users/query',
            path_params={'knowledgeBaseId': knowledge_base_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_parse_jobs(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeParseJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeParseJobResponse:
        """Create parse job

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:importJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--parse-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_parse_job(
        self,
        *,
        knowledge_base_id: str,
        parse_job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeParseJobResponse:
        """Get parse job report

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:importJob:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--parse-jobs--parseJobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'parseJobId': parse_job_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_knowledgebase_parse_job(
        self,
        *,
        knowledge_base_id: str,
        parse_job_id: str,
        body: _schemas.KnowledgeParseJobRequestPatch | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Send update to the parse operation

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:importJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--parse-jobs--parseJobId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'parseJobId': parse_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_parse_job_import(
        self,
        *,
        knowledge_base_id: str,
        parse_job_id: str,
        body: _schemas.KnowledgeParseJobRequestImport | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Import the parsed articles

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}/import
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:importJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--parse-jobs--parseJobId--import
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/parse/jobs/{parseJobId}/import',
            path_params={'knowledgeBaseId': knowledge_base_id, 'parseJobId': parse_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_sources(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.SourceBaseResponse]:
        """Get Knowledge integration sources

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:integrationSource:view
        Query params: type, expand, ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            query_collection_formats={'expand': 'multi', 'ids': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_sources_salesforce(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.SalesforceSourceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSyncJobResponse:
        """Create Salesforce Knowledge integration source

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_sources_salesforce_source_id(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SalesforceSourceResponse:
        """Get Salesforce Knowledge integration source

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:integrationSource:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce--sourceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_knowledge_knowledgebase_sources_salesforce_source_id(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        body: _schemas.SalesforceSourceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SalesforceSourceResponse:
        """Update Salesforce Knowledge integration source

        PUT /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce--sourceId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_knowledgebase_sources_salesforce_source_id(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Salesforce Knowledge integration source

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce--sourceId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_sources_salesforce_source_id_sync(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        body: _schemas.KnowledgeSyncRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SourceSyncResponse:
        """Start sync on Salesforce Knowledge integration source

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}/sync
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-salesforce--sourceId--sync
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/salesforce/{sourceId}/sync',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_sources_servicenow(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.ServiceNowSourceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSyncJobResponse:
        """Create ServiceNow Knowledge integration source

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_sources_servicenow_source_id(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServiceNowSourceResponse:
        """Get ServiceNow Knowledge integration source

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:integrationSource:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow--sourceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_knowledge_knowledgebase_sources_servicenow_source_id(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        body: _schemas.ServiceNowSourceRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ServiceNowSourceResponse:
        """Update ServiceNow Knowledge integration source

        PUT /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow--sourceId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_knowledgebase_sources_servicenow_source_id(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete ServiceNow Knowledge integration source

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow--sourceId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_sources_servicenow_source_id_sync(
        self,
        *,
        knowledge_base_id: str,
        source_id: str,
        body: _schemas.KnowledgeSyncRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SourceSyncResponse:
        """Start synchronization on ServiceNow Knowledge integration source

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}/sync
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:integrationSource:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--sources-servicenow--sourceId--sync
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/sources/servicenow/{sourceId}/sync',
            path_params={'knowledgeBaseId': knowledge_base_id, 'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_knowledgebase_synchronize_jobs(
        self,
        *,
        knowledge_base_id: str,
        body: _schemas.KnowledgeSyncJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSyncJobResponse:
        """Create synchronization job

        POST /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:syncJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-knowledgebases--knowledgeBaseId--synchronize-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs',
            path_params={'knowledgeBaseId': knowledge_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_synchronize_job(
        self,
        *,
        knowledge_base_id: str,
        sync_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSyncJobResponse:
        """Get synchronization job report

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:syncJob:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--synchronize-jobs--syncJobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'syncJobId': sync_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_knowledgebase_synchronize_job(
        self,
        *,
        knowledge_base_id: str,
        sync_job_id: str,
        body: _schemas.SyncStatusRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSyncJobResponse:
        """Update synchronization job

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:syncJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--synchronize-jobs--syncJobId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'syncJobId': sync_job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_knowledgebase_synchronize_job(
        self,
        *,
        knowledge_base_id: str,
        sync_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete synchronization job

        DELETE /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:syncJob:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-knowledgebases--knowledgeBaseId--synchronize-jobs--syncJobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/synchronize/jobs/{syncJobId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'syncJobId': sync_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_unanswered_groups(
        self,
        *,
        knowledge_base_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnansweredGroups:
        """Get knowledge base unanswered groups

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:groups:view
        Query params: app, dateStart, dateEnd
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--unanswered-groups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups',
            path_params={'knowledgeBaseId': knowledge_base_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_unanswered_group(
        self,
        *,
        knowledge_base_id: str,
        group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnansweredGroup:
        """Get knowledge base unanswered group for a particular groupId

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:groups:view
        Query params: app, dateStart, dateEnd
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--unanswered-groups--groupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'groupId': group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_knowledgebase_unanswered_group_phrasegroup(
        self,
        *,
        knowledge_base_id: str,
        group_id: str,
        phrase_group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnansweredPhraseGroup:
        """Get knowledge base unanswered phrase group for a particular phraseGroupId

        GET /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}/phrasegroups/{phraseGroupId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:groups:view
        Query params: app, dateStart, dateEnd
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-knowledgebases--knowledgeBaseId--unanswered-groups--groupId--phrasegroups--phraseGroupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}/phrasegroups/{phraseGroupId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'groupId': group_id, 'phraseGroupId': phrase_group_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_knowledgebase_unanswered_group_phrasegroup(
        self,
        *,
        knowledge_base_id: str,
        group_id: str,
        phrase_group_id: str,
        body: _schemas.UnansweredPhraseGroupPatchRequestBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UnansweredPhraseGroupUpdateResponse:
        """Update a Knowledge base unanswered phrase group

        PATCH /api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}/phrasegroups/{phraseGroupId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:document:edit, knowledge:groups:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-knowledgebases--knowledgeBaseId--unanswered-groups--groupId--phrasegroups--phraseGroupId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/knowledgebases/{knowledgeBaseId}/unanswered/groups/{groupId}/phrasegroups/{phraseGroupId}',
            path_params={'knowledgeBaseId': knowledge_base_id, 'groupId': group_id, 'phraseGroupId': phrase_group_id},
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

    async def post_knowledge_search(
        self,
        *,
        body: _schemas.KnowledgeSourcesSearchRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSourcesSearchResponse:
        """Get Knowledge Search

        POST /api/v2/knowledge/search
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgeSetting:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_search_preview(
        self,
        *,
        body: _schemas.KnowledgeSearchPreviewRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSearchPreviewResponse:
        """Get Knowledge Search Preview

        POST /api/v2/knowledge/search/preview
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgeSetting:searchPreview
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-search-preview
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/search/preview',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSettingListing:
        """Get Knowledge settings.

        GET /api/v2/knowledge/settings
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgeSetting:view
        Query params: before, after, pageSize, name, sourceId, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_settings(
        self,
        *,
        body: _schemas.KnowledgeSettingsRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSettingsResponse:
        """Create Knowledge setting.

        POST /api/v2/knowledge/settings
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:knowledgeSetting:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-settings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_setting(
        self,
        *,
        knowledge_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSettingsResponse:
        """Get Knowledge setting.

        GET /api/v2/knowledge/settings/{knowledgeSettingId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:knowledgeSetting:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-settings--knowledgeSettingId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/settings/{knowledgeSettingId}',
            path_params={'knowledgeSettingId': knowledge_setting_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_setting(
        self,
        *,
        knowledge_setting_id: str,
        body: _schemas.KnowledgeSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.KnowledgeSettingsResponse:
        """Update Knowledge setting.

        PATCH /api/v2/knowledge/settings/{knowledgeSettingId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:knowledgeSetting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-settings--knowledgeSettingId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/settings/{knowledgeSettingId}',
            path_params={'knowledgeSettingId': knowledge_setting_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_setting(
        self,
        *,
        knowledge_setting_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Knowledge setting.

        DELETE /api/v2/knowledge/settings/{knowledgeSettingId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:knowledgeSetting:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-settings--knowledgeSettingId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/settings/{knowledgeSettingId}',
            path_params={'knowledgeSettingId': knowledge_setting_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_sources(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SourceExpandableListing:
        """List sources

        GET /api/v2/knowledge/sources
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:source:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_sources(
        self,
        *,
        body: _schemas.V3SourceCreateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SourceDetailedResponse:
        """Create a new source

        POST /api/v2/knowledge/sources
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:source:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/sources',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_sources_files_counts(
        self,
        *,
        body: _schemas.V3SourceFileCountsRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SourceFileCountsResponse:
        """Get per-source file counts for the selected tag filter

        POST /api/v2/knowledge/sources/files/counts
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:sourceFileCount:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources-files-counts
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/sources/files/counts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_sources_synchronizations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationListing:
        """Get synchronizations of all sources of the organization.

        GET /api/v2/knowledge/sources/synchronizations
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronization:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources-synchronizations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/synchronizations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_sources_tags(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrgV3SourcesTagsResponse:
        """Get tags across sources for the organization

        GET /api/v2/knowledge/sources/tags
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:sourceTagList:view
        Query params: pageNumber, pageSize, tagName, sourceIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources-tags
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/tags',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_sources_tags_grouped(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SourceTagsGroupedResponse:
        """Get tags grouped by source for the organization

        GET /api/v2/knowledge/sources/tags/grouped
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:sourceTagList:view
        Query params: pageNumber, pageSize, tagName
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources-tags-grouped
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/tags/grouped',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_source(
        self,
        *,
        source_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SourceExpandableResponse:
        """Get source

        GET /api/v2/knowledge/sources/{sourceId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:source:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}',
            path_params={'sourceId': source_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_knowledge_source(
        self,
        *,
        source_id: str,
        body: _schemas.V3SourceUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SourceDetailedResponse:
        """Update the source

        PUT /api/v2/knowledge/sources/{sourceId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:source:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-knowledge-sources--sourceId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/knowledge/sources/{sourceId}',
            path_params={'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_source(
        self,
        *,
        source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete source

        DELETE /api/v2/knowledge/sources/{sourceId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:source:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-sources--sourceId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/sources/{sourceId}',
            path_params={'sourceId': source_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_source_synchronizations(
        self,
        *,
        source_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationListing:
        """Get synchronizations of a source.

        GET /api/v2/knowledge/sources/{sourceId}/synchronizations
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronization:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations',
            path_params={'sourceId': source_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_source_synchronizations(
        self,
        *,
        source_id: str,
        body: _schemas.V3StartManualSyncRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3Synchronization:
        """Start a manual synchronization from a source.

        POST /api/v2/knowledge/sources/{sourceId}/synchronizations
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:synchronization:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources--sourceId--synchronizations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations',
            path_params={'sourceId': source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_source_synchronization(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3Synchronization:
        """Get a specific synchronization of a source.

        GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_knowledge_source_synchronization(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        body: _schemas.V3SynchronizationUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3Synchronization:
        """Update synchronization.

        PATCH /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:synchronization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_source_synchronization_deletions(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationDeletionListing:
        """Get deletion entries associated with the synchronization.

        GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronizationFileDeletion:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--deletions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_source_synchronization_deletions(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        body: _schemas.V3SynchronizationFileDeletionRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationDeletion:
        """Mark a previously synced file for deletion in the synchronization.

        POST /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:synchronization:deleteFile
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--deletions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_source_synchronization_deletion(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        file_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationDeletion:
        """Get a deletion entry associated with the synchronization

        GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions/{fileId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronizationFileDeletion:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--deletions--fileId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions/{fileId}',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id, 'fileId': file_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_source_synchronization_deletion(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        file_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a deletion entry associated with the synchronization

        DELETE /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions/{fileId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:synchronizationFileDeletion:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--deletions--fileId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/deletions/{fileId}',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id, 'fileId': file_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_source_synchronization_uploads(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationUploadListing:
        """Get file upload entries associated with the synchronization

        GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronizationFileUpload:view
        Query params: before, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--uploads
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_knowledge_source_synchronization_uploads(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        body: _schemas.V3SynchronizationUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationUploadUrlResponse:
        """Create presigned URL for uploading a file in the synchronization.

        POST /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:synchronization:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--uploads
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_knowledge_source_synchronization_upload(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        file_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.V3SynchronizationUpload:
        """Get a file upload entry associated with the synchronization

        GET /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads/{fileId}
        OAuth Scopes: knowledge, knowledge:readonly
        Permissions (ALL): knowledge:synchronizationFileUpload:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--uploads--fileId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads/{fileId}',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id, 'fileId': file_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_knowledge_source_synchronization_upload(
        self,
        *,
        source_id: str,
        synchronization_id: str,
        file_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Remove a file upload entry associated with the synchronization

        DELETE /api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads/{fileId}
        OAuth Scopes: knowledge
        Permissions (ALL): knowledge:synchronizationFileUpload:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-knowledge-sources--sourceId--synchronizations--synchronizationId--uploads--fileId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/knowledge/sources/{sourceId}/synchronizations/{synchronizationId}/uploads/{fileId}',
            path_params={'sourceId': source_id, 'synchronizationId': synchronization_id, 'fileId': file_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['KnowledgeApi', 'AsyncKnowledgeApi']
