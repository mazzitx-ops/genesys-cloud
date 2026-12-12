"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Architect (architect) — 150 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class ArchitectApi:
    """Synchronous Architect API (150 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_architect_capabilities(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Capabilities:
        """Get Architect capabilities such as actions, data types, flow types, functions, and languages

        GET /api/v2/architect/capabilities
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:ui:view
        Query params: expand, language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-capabilities
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/capabilities',
            query=query,
            query_collection_formats={'expand': 'multi', 'language': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_dependencytracking(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyObjectEntityListing | None:
        """Get Dependency Tracking objects that have a given display name

        GET /api/v2/architect/dependencytracking
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: pageNumber, pageSize, name, objectType, consumedResources, consumingResources, consumedResourceType, consumingResourceType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking',
            query=query,
            query_collection_formats={'objectType': 'multi', 'consumedResourceType': 'multi', 'consumingResourceType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_dependencytracking_build(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyStatus:
        """Get Dependency Tracking build status for an organization

        GET /api/v2/architect/dependencytracking/build
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-build
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/build',
            headers=headers,
            timeout=timeout,
        )

    def post_architect_dependencytracking_build(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Rebuild Dependency Tracking data for an organization

        POST /api/v2/architect/dependencytracking/build
        OAuth Scopes: architect
        Permissions (ALL): architect:dependencyTracking:rebuild
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-dependencytracking-build
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/dependencytracking/build',
            headers=headers,
            timeout=timeout,
        )

    def get_architect_dependencytracking_consumedresources(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsumedResourcesEntityListing | None:
        """Get resources that are consumed by a given Dependency Tracking object

        GET /api/v2/architect/dependencytracking/consumedresources
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: id, version, objectType, resourceType, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-consumedresources
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/consumedresources',
            query=query,
            query_collection_formats={'resourceType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_dependencytracking_consumingresources(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsumingResourcesEntityListing | None:
        """Get resources that consume a given Dependency Tracking object

        GET /api/v2/architect/dependencytracking/consumingresources
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: id, objectType, resourceType, version, pageNumber, pageSize, flowFilter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-consumingresources
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/consumingresources',
            query=query,
            query_collection_formats={'resourceType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_dependencytracking_deletedresourceconsumers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyObjectEntityListing | None:
        """Get Dependency Tracking objects that consume deleted resources

        GET /api/v2/architect/dependencytracking/deletedresourceconsumers
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: name, objectType, flowFilter, consumedResources, consumedResourceType, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-deletedresourceconsumers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/deletedresourceconsumers',
            query=query,
            query_collection_formats={'objectType': 'multi', 'consumedResourceType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_dependencytracking_object(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyObject | None:
        """Get a Dependency Tracking object

        GET /api/v2/architect/dependencytracking/object
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: id, version, objectType, consumedResources, consumingResources, consumedResourceType, consumingResourceType, consumedResourceRequest
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-object
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/object',
            query=query,
            query_collection_formats={'consumedResourceType': 'multi', 'consumingResourceType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_dependencytracking_types(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyTypeEntityListing:
        """Get Dependency Tracking types.

        GET /api/v2/architect/dependencytracking/types
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-types
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/types',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_architect_dependencytracking_type(
        self,
        *,
        type_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyType:
        """Get a Dependency Tracking type.

        GET /api/v2/architect/dependencytracking/types/{typeId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-types--typeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/types/{typeId}',
            path_params={'typeId': type_id},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_dependencytracking_updatedresourceconsumers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyObjectEntityListing | None:
        """Get Dependency Tracking objects that depend on updated resources

        GET /api/v2/architect/dependencytracking/updatedresourceconsumers
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: name, objectType, consumedResources, consumedResourceType, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-updatedresourceconsumers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/updatedresourceconsumers',
            query=query,
            query_collection_formats={'objectType': 'multi', 'consumedResourceType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_emergencygroups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyGroupListing:
        """Get a list of emergency groups.

        GET /api/v2/architect/emergencygroups
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:emergencyGroup:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-emergencygroups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/emergencygroups',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_architect_emergencygroups(
        self,
        *,
        body: _schemas.EmergencyGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyGroup:
        """Creates a new emergency group

        POST /api/v2/architect/emergencygroups
        OAuth Scopes: architect
        Permissions (ALL): routing:emergencyGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-emergencygroups
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/emergencygroups',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_architect_emergencygroups_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyGroupDivisionViewEntityListing:
        """Get a pageable list of basic emergency group objects filterable by query parameters.

        GET /api/v2/architect/emergencygroups/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:emergencyGroup:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-emergencygroups-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/emergencygroups/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_emergencygroup(
        self,
        *,
        emergency_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyGroup:
        """Gets a emergency group by ID

        GET /api/v2/architect/emergencygroups/{emergencyGroupId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:emergencyGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-emergencygroups--emergencyGroupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/emergencygroups/{emergencyGroupId}',
            path_params={'emergencyGroupId': emergency_group_id},
            headers=headers,
            timeout=timeout,
        )

    def put_architect_emergencygroup(
        self,
        *,
        emergency_group_id: str,
        body: _schemas.EmergencyGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyGroup:
        """Updates a emergency group by ID

        PUT /api/v2/architect/emergencygroups/{emergencyGroupId}
        OAuth Scopes: architect
        Permissions (ALL): routing:emergencyGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-emergencygroups--emergencyGroupId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/architect/emergencygroups/{emergencyGroupId}',
            path_params={'emergencyGroupId': emergency_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_emergencygroup(
        self,
        *,
        emergency_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a emergency group by ID

        DELETE /api/v2/architect/emergencygroups/{emergencyGroupId}
        OAuth Scopes: architect
        Permissions (ALL): routing:emergencyGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-emergencygroups--emergencyGroupId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/emergencygroups/{emergencyGroupId}',
            path_params={'emergencyGroupId': emergency_group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_grammars(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GrammarListing:
        """Get a pageable list of grammars, filtered by query parameters

        GET /api/v2/architect/grammars
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:grammar:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, description, nameOrDescription, includeFileUrls
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-grammars
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/grammars',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_architect_grammars(
        self,
        *,
        body: _schemas.Grammar | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Grammar:
        """Create a new grammar

        POST /api/v2/architect/grammars
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-grammars
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/grammars',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_architect_grammar(
        self,
        *,
        grammar_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Grammar:
        """Get a grammar

        GET /api/v2/architect/grammars/{grammarId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:grammar:view
        Query params: includeFileUrls
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-grammars--grammarId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/grammars/{grammarId}',
            path_params={'grammarId': grammar_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_architect_grammar(
        self,
        *,
        grammar_id: str,
        body: _schemas.Grammar | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Grammar:
        """Updates a grammar

        PATCH /api/v2/architect/grammars/{grammarId}
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-architect-grammars--grammarId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/architect/grammars/{grammarId}',
            path_params={'grammarId': grammar_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_grammar(
        self,
        *,
        grammar_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a grammar.

        DELETE /api/v2/architect/grammars/{grammarId}
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-grammars--grammarId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/grammars/{grammarId}',
            path_params={'grammarId': grammar_id},
            headers=headers,
            timeout=timeout,
        )

    def post_architect_grammar_languages(
        self,
        *,
        grammar_id: str,
        body: _schemas.GrammarLanguage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GrammarLanguage:
        """Create a new language for a given grammar

        POST /api/v2/architect/grammars/{grammarId}/languages
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-grammars--grammarId--languages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/grammars/{grammarId}/languages',
            path_params={'grammarId': grammar_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_architect_grammar_language(
        self,
        *,
        grammar_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GrammarLanguage:
        """Get a grammar language.

        GET /api/v2/architect/grammars/{grammarId}/languages/{languageCode}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:grammar:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-grammars--grammarId--languages--languageCode-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    def patch_architect_grammar_language(
        self,
        *,
        grammar_id: str,
        language_code: str,
        body: _schemas.GrammarLanguageUpdate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GrammarLanguage:
        """Updates a grammar language

        PATCH /api/v2/architect/grammars/{grammarId}/languages/{languageCode}
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-architect-grammars--grammarId--languages--languageCode-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_grammar_language(
        self,
        *,
        grammar_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete specified grammar language

        DELETE /api/v2/architect/grammars/{grammarId}/languages/{languageCode}
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-grammars--grammarId--languages--languageCode-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    def post_architect_grammar_language_files_dtmf(
        self,
        *,
        grammar_id: str,
        language_code: str,
        body: _schemas.GrammarFileUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates a presigned URL for uploading a grammar DTMF mode file

        POST /api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/dtmf
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-grammars--grammarId--languages--languageCode--files-dtmf
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/dtmf',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_grammar_language_files_dtmf(
        self,
        *,
        grammar_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Clear the DTMF mode file for the grammar language if there is one

        DELETE /api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/dtmf
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-grammars--grammarId--languages--languageCode--files-dtmf
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/dtmf',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    def post_architect_grammar_language_files_voice(
        self,
        *,
        grammar_id: str,
        language_code: str,
        body: _schemas.GrammarFileUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates a presigned URL for uploading a grammar voice mode file

        POST /api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/voice
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-grammars--grammarId--languages--languageCode--files-voice
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/voice',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_grammar_language_files_voice(
        self,
        *,
        grammar_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Clear the voice mode file for the grammar language if there is one

        DELETE /api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/voice
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-grammars--grammarId--languages--languageCode--files-voice
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/voice',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_ivrs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVREntityListing:
        """Get IVR configs.

        GET /api/v2/architect/ivrs
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:callRoute:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, name, dnis, scheduleGroup, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-ivrs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/ivrs',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_architect_ivrs(
        self,
        *,
        body: _schemas.IVR | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVR:
        """Create IVR config.

        POST /api/v2/architect/ivrs
        OAuth Scopes: architect
        Permissions (ALL): routing:callRoute:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-ivrs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/ivrs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_architect_ivrs_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVRDivisionViewEntityListing:
        """Get a pageable list of basic ivr configuration information objects filterable by query parameters.

        GET /api/v2/architect/ivrs/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:callRoute:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-ivrs-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/ivrs/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_ivr(
        self,
        *,
        ivr_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVR:
        """Get an IVR config.

        GET /api/v2/architect/ivrs/{ivrId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:callRoute:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-ivrs--ivrId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/ivrs/{ivrId}',
            path_params={'ivrId': ivr_id},
            headers=headers,
            timeout=timeout,
        )

    def put_architect_ivr(
        self,
        *,
        ivr_id: str,
        body: _schemas.IVR | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVR:
        """Update an IVR Config.

        PUT /api/v2/architect/ivrs/{ivrId}
        OAuth Scopes: architect
        Permissions (ALL): routing:callRoute:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-ivrs--ivrId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/architect/ivrs/{ivrId}',
            path_params={'ivrId': ivr_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_ivr(
        self,
        *,
        ivr_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an IVR Config.

        DELETE /api/v2/architect/ivrs/{ivrId}
        OAuth Scopes: architect
        Permissions (ALL): routing:callRoute:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-ivrs--ivrId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/ivrs/{ivrId}',
            path_params={'ivrId': ivr_id},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_ivr_identityresolution(
        self,
        *,
        ivr_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVRIdentityResolutionConfig:
        """Get an IVR IdentityResolutionConfig.

        GET /api/v2/architect/ivrs/{ivrId}/identityresolution
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:callRoute:view, routing:identityResolutionIvr:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-ivrs--ivrId--identityresolution
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/ivrs/{ivrId}/identityresolution',
            path_params={'ivrId': ivr_id},
            headers=headers,
            timeout=timeout,
        )

    def put_architect_ivr_identityresolution(
        self,
        *,
        ivr_id: str,
        body: _schemas.IVRIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVRIdentityResolutionConfig:
        """Update an IVR IdentityResolutionConfig.

        PUT /api/v2/architect/ivrs/{ivrId}/identityresolution
        OAuth Scopes: architect
        Permissions (ALL): routing:callRoute:edit, routing:identityResolutionIvr:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-ivrs--ivrId--identityresolution
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/architect/ivrs/{ivrId}/identityresolution',
            path_params={'ivrId': ivr_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_architect_prompts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PromptEntityListing:
        """Get a pageable list of user prompts

        GET /api/v2/architect/prompts
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:userPrompt:view
        Query params: pageNumber, pageSize, name, description, nameOrDescription, sortBy, sortOrder, includeMediaUris, includeResources, language, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/prompts',
            query=query,
            query_collection_formats={'name': 'multi', 'language': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_architect_prompts(
        self,
        *,
        body: _schemas.Prompt | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Prompt:
        """Create a new user prompt

        POST /api/v2/architect/prompts
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-prompts
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/prompts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_prompts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Batch-delete a list of prompts

        DELETE /api/v2/architect/prompts
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-prompts
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/prompts',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_prompt(
        self,
        *,
        prompt_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Prompt:
        """Get specified user prompt

        GET /api/v2/architect/prompts/{promptId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:userPrompt:view
        Query params: includeMediaUris, includeResources, language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts--promptId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/prompts/{promptId}',
            path_params={'promptId': prompt_id},
            query=query,
            query_collection_formats={'language': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_architect_prompt(
        self,
        *,
        prompt_id: str,
        body: _schemas.Prompt | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Prompt:
        """Update specified user prompt

        PUT /api/v2/architect/prompts/{promptId}
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-prompts--promptId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/architect/prompts/{promptId}',
            path_params={'promptId': prompt_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_prompt(
        self,
        *,
        prompt_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete specified user prompt

        DELETE /api/v2/architect/prompts/{promptId}
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:delete
        Query params: allResources
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-prompts--promptId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/prompts/{promptId}',
            path_params={'promptId': prompt_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_architect_prompt_history(
        self,
        *,
        prompt_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Generate prompt history

        POST /api/v2/architect/prompts/{promptId}/history
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-prompts--promptId--history
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/prompts/{promptId}/history',
            path_params={'promptId': prompt_id},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_prompt_history_history_id(
        self,
        *,
        prompt_id: str,
        history_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoryListing:
        """Get generated prompt history

        GET /api/v2/architect/prompts/{promptId}/history/{historyId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:userPrompt:view
        Query params: pageNumber, pageSize, sortOrder, sortBy, action
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts--promptId--history--historyId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/prompts/{promptId}/history/{historyId}',
            path_params={'promptId': prompt_id, 'historyId': history_id},
            query=query,
            query_collection_formats={'action': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_prompt_resources(
        self,
        *,
        prompt_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PromptAssetEntityListing:
        """Get a pageable list of user prompt resources

        GET /api/v2/architect/prompts/{promptId}/resources
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:userPrompt:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts--promptId--resources
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/prompts/{promptId}/resources',
            path_params={'promptId': prompt_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_architect_prompt_resources(
        self,
        *,
        prompt_id: str,
        body: _schemas.PromptAssetCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PromptAsset:
        """Create a new user prompt resource

        POST /api/v2/architect/prompts/{promptId}/resources
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-prompts--promptId--resources
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/prompts/{promptId}/resources',
            path_params={'promptId': prompt_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_architect_prompt_resource(
        self,
        *,
        prompt_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PromptAsset:
        """Get specified user prompt resource

        GET /api/v2/architect/prompts/{promptId}/resources/{languageCode}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:userPrompt:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts--promptId--resources--languageCode-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/prompts/{promptId}/resources/{languageCode}',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    def put_architect_prompt_resource(
        self,
        *,
        prompt_id: str,
        language_code: str,
        body: _schemas.PromptAsset | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PromptAsset:
        """Update specified user prompt resource

        PUT /api/v2/architect/prompts/{promptId}/resources/{languageCode}
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-prompts--promptId--resources--languageCode-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/architect/prompts/{promptId}/resources/{languageCode}',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_prompt_resource(
        self,
        *,
        prompt_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete specified user prompt resource

        DELETE /api/v2/architect/prompts/{promptId}/resources/{languageCode}
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-prompts--promptId--resources--languageCode-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/prompts/{promptId}/resources/{languageCode}',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_prompt_resource_audio(
        self,
        *,
        prompt_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete specified user prompt resource audio

        DELETE /api/v2/architect/prompts/{promptId}/resources/{languageCode}/audio
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-prompts--promptId--resources--languageCode--audio
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/prompts/{promptId}/resources/{languageCode}/audio',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_schedulegroups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleGroupEntityListing:
        """Get a list of schedule groups.

        GET /api/v2/architect/schedulegroups
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:scheduleGroup:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, name, scheduleIds, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedulegroups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/schedulegroups',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_architect_schedulegroups(
        self,
        *,
        body: _schemas.ScheduleGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleGroup:
        """Creates a new schedule group

        POST /api/v2/architect/schedulegroups
        OAuth Scopes: architect
        Permissions (ALL): routing:scheduleGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-schedulegroups
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/schedulegroups',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_architect_schedulegroups_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleGroupDivisionViewEntityListing:
        """Get a pageable list of basic schedule group configuration information objects filterable by query parameters.

        GET /api/v2/architect/schedulegroups/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:scheduleGroup:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedulegroups-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/schedulegroups/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_schedulegroup(
        self,
        *,
        schedule_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleGroup:
        """Gets a schedule group by ID

        GET /api/v2/architect/schedulegroups/{scheduleGroupId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:scheduleGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedulegroups--scheduleGroupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/schedulegroups/{scheduleGroupId}',
            path_params={'scheduleGroupId': schedule_group_id},
            headers=headers,
            timeout=timeout,
        )

    def put_architect_schedulegroup(
        self,
        *,
        schedule_group_id: str,
        body: _schemas.ScheduleGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleGroup:
        """Updates a schedule group by ID

        PUT /api/v2/architect/schedulegroups/{scheduleGroupId}
        OAuth Scopes: architect
        Permissions (ALL): routing:scheduleGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-schedulegroups--scheduleGroupId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/architect/schedulegroups/{scheduleGroupId}',
            path_params={'scheduleGroupId': schedule_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_schedulegroup(
        self,
        *,
        schedule_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a schedule group by ID

        DELETE /api/v2/architect/schedulegroups/{scheduleGroupId}
        OAuth Scopes: architect
        Permissions (ALL): routing:scheduleGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-schedulegroups--scheduleGroupId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/schedulegroups/{scheduleGroupId}',
            path_params={'scheduleGroupId': schedule_group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_schedules(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleEntityListing:
        """Get a list of schedules.

        GET /api/v2/architect/schedules
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:schedule:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/schedules',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_architect_schedules(
        self,
        *,
        body: _schemas.Schedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Schedule:
        """Create a new schedule.

        POST /api/v2/architect/schedules
        OAuth Scopes: architect
        Permissions (ALL): routing:schedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-schedules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/schedules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_architect_schedules_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleDivisionViewEntityListing:
        """Get a pageable list of basic schedule configuration information objects filterable by query parameters.

        GET /api/v2/architect/schedules/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:schedule:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedules-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/schedules/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_schedule(
        self,
        *,
        schedule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Schedule:
        """Get a schedule by ID

        GET /api/v2/architect/schedules/{scheduleId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedules--scheduleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/schedules/{scheduleId}',
            path_params={'scheduleId': schedule_id},
            headers=headers,
            timeout=timeout,
        )

    def put_architect_schedule(
        self,
        *,
        schedule_id: str,
        body: _schemas.Schedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Schedule:
        """Update schedule by ID

        PUT /api/v2/architect/schedules/{scheduleId}
        OAuth Scopes: architect
        Permissions (ALL): routing:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-schedules--scheduleId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/architect/schedules/{scheduleId}',
            path_params={'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_schedule(
        self,
        *,
        schedule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schedule by id

        DELETE /api/v2/architect/schedules/{scheduleId}
        OAuth Scopes: architect
        Permissions (ALL): routing:schedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-schedules--scheduleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/schedules/{scheduleId}',
            path_params={'scheduleId': schedule_id},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_systemprompts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SystemPromptEntityListing:
        """Get System Prompts

        GET /api/v2/architect/systemprompts
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:systemPrompt:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, name, description, nameOrDescription, includeMediaUris, includeResources, language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/systemprompts',
            query=query,
            query_collection_formats={'language': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_systemprompt(
        self,
        *,
        prompt_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SystemPrompt:
        """Get a system prompt

        GET /api/v2/architect/systemprompts/{promptId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:systemPrompt:view
        Query params: includeMediaUris, includeResources, language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts--promptId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/systemprompts/{promptId}',
            path_params={'promptId': prompt_id},
            query=query,
            query_collection_formats={'language': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_architect_systemprompt_history(
        self,
        *,
        prompt_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Generate system prompt history

        POST /api/v2/architect/systemprompts/{promptId}/history
        OAuth Scopes: architect
        Permissions (ALL): architect:systemPrompt:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-systemprompts--promptId--history
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/systemprompts/{promptId}/history',
            path_params={'promptId': prompt_id},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_systemprompt_history_history_id(
        self,
        *,
        prompt_id: str,
        history_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoryListing:
        """Get generated prompt history

        GET /api/v2/architect/systemprompts/{promptId}/history/{historyId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:systemPrompt:view
        Query params: pageNumber, pageSize, sortOrder, sortBy, action
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts--promptId--history--historyId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/systemprompts/{promptId}/history/{historyId}',
            path_params={'promptId': prompt_id, 'historyId': history_id},
            query=query,
            query_collection_formats={'action': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_architect_systemprompt_resources(
        self,
        *,
        prompt_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SystemPromptAssetEntityListing:
        """Get system prompt resources.

        GET /api/v2/architect/systemprompts/{promptId}/resources
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:systemPrompt:view
        Query params: pageNumber, pageSize, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts--promptId--resources
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/systemprompts/{promptId}/resources',
            path_params={'promptId': prompt_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_architect_systemprompt_resources(
        self,
        *,
        prompt_id: str,
        body: _schemas.SystemPromptAsset | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SystemPromptAsset:
        """Create system prompt resource override.

        POST /api/v2/architect/systemprompts/{promptId}/resources
        OAuth Scopes: architect
        Permissions (ALL): architect:systemPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-systemprompts--promptId--resources
        """
        return self._http.request(
            method='POST',
            path='/api/v2/architect/systemprompts/{promptId}/resources',
            path_params={'promptId': prompt_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_architect_systemprompt_resource(
        self,
        *,
        prompt_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SystemPromptAsset:
        """Get a system prompt resource.

        GET /api/v2/architect/systemprompts/{promptId}/resources/{languageCode}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:systemPrompt:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts--promptId--resources--languageCode-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/architect/systemprompts/{promptId}/resources/{languageCode}',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    def put_architect_systemprompt_resource(
        self,
        *,
        prompt_id: str,
        language_code: str,
        body: _schemas.SystemPromptAsset | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SystemPromptAsset:
        """Updates a system prompt resource override.

        PUT /api/v2/architect/systemprompts/{promptId}/resources/{languageCode}
        OAuth Scopes: architect
        Permissions (ALL): architect:systemPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-systemprompts--promptId--resources--languageCode-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/architect/systemprompts/{promptId}/resources/{languageCode}',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_architect_systemprompt_resource(
        self,
        *,
        prompt_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a system prompt resource override.

        DELETE /api/v2/architect/systemprompts/{promptId}/resources/{languageCode}
        OAuth Scopes: architect
        Permissions (ALL): architect:systemPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-systemprompts--promptId--resources--languageCode-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/architect/systemprompts/{promptId}/resources/{languageCode}',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    def get_flows(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowEntityListing:
        """Get a pageable list of flows, filtered by query parameters

        GET /api/v2/flows
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: type, pageNumber, pageSize, sortBy, sortOrder, id, name, description, nameOrDescription, publishVersionId, editableBy, lockedBy, lockedByClientId, secure, deleted, includeSchemas, virtualAgentEnabled, publishedAfter, publishedBefore, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows',
            query=query,
            query_collection_formats={'type': 'multi', 'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_flows(
        self,
        *,
        body: _schemas.Flow | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Create flow

        POST /api/v2/flows
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:add
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_flows(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Batch-delete a list of flows

        DELETE /api/v2/flows
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/flows',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_flows_actions_checkin(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Check-in flow

        POST /api/v2/flows/actions/checkin
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:edit, architect:flow:unlock
        Query params: flow
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-checkin
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/actions/checkin',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_flows_actions_checkout(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Check-out flow

        POST /api/v2/flows/actions/checkout
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:edit
        Query params: flow
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-checkout
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/actions/checkout',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_flows_actions_deactivate(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Deactivate flow

        POST /api/v2/flows/actions/deactivate
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:publish
        Query params: flow
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-deactivate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/actions/deactivate',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_flows_actions_publish(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation | None:
        """Publish flow

        POST /api/v2/flows/actions/publish
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:publish, architect:flow:unlock
        Query params: flow, version
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-publish
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/actions/publish',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_flows_actions_revert(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Revert flow

        POST /api/v2/flows/actions/revert
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:edit
        Query params: flow
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-revert
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/actions/revert',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_flows_actions_unlock(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Unlock flow

        POST /api/v2/flows/actions/unlock
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:unlock
        Query params: flow
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-unlock
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/actions/unlock',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_datatables(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTablesDomainEntityListing:
        """Retrieve a list of datatables for the org

        GET /api/v2/flows/datatables
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view
        Query params: expand, pageNumber, pageSize, sortBy, sortOrder, divisionId, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/datatables',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_flows_datatables(
        self,
        *,
        body: _schemas.DataTable | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTable:
        """Create a new datatable with the specified json-schema definition

        POST /api/v2/flows/datatables
        OAuth Scopes: architect
        Permissions (ANY): architect:datatable:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/datatables',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_datatables_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTablesDomainEntityListing:
        """Retrieve a list of datatables for the org

        GET /api/v2/flows/datatables/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:datatable:search
        Query params: expand, pageNumber, pageSize, sortBy, sortOrder, divisionId, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/divisionviews',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_flows_datatables_divisionview(
        self,
        *,
        datatable_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTable:
        """Returns a specific datatable by id

        GET /api/v2/flows/datatables/divisionviews/{datatableId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:datatable:search
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables-divisionviews--datatableId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/divisionviews/{datatableId}',
            path_params={'datatableId': datatable_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_datatable(
        self,
        *,
        datatable_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTable:
        """Returns a specific datatable by id

        GET /api/v2/flows/datatables/{datatableId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/{datatableId}',
            path_params={'datatableId': datatable_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_flows_datatable(
        self,
        *,
        datatable_id: str,
        body: _schemas.DataTable | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTable:
        """Updates a specific datatable by id

        PUT /api/v2/flows/datatables/{datatableId}
        OAuth Scopes: architect
        Permissions (ANY): architect:datatable:edit
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-datatables--datatableId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/flows/datatables/{datatableId}',
            path_params={'datatableId': datatable_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_flows_datatable(
        self,
        *,
        datatable_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """deletes a specific datatable by id

        DELETE /api/v2/flows/datatables/{datatableId}
        OAuth Scopes: architect
        Permissions (ANY): architect:datatable:delete
        Query params: force
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows-datatables--datatableId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/flows/datatables/{datatableId}',
            path_params={'datatableId': datatable_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_flows_datatable_export_jobs(
        self,
        *,
        datatable_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableExportJob:
        """Begin an export process for exporting all rows from a datatable

        POST /api/v2/flows/datatables/{datatableId}/export/jobs
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view, architect:datatableRow:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables--datatableId--export-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/datatables/{datatableId}/export/jobs',
            path_params={'datatableId': datatable_id},
            headers=headers,
            timeout=timeout,
        )

    def get_flows_datatable_export_job(
        self,
        *,
        datatable_id: str,
        export_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableExportJob:
        """Returns the state information about an export job

        GET /api/v2/flows/datatables/{datatableId}/export/jobs/{exportJobId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view, architect:datatableRow:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--export-jobs--exportJobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/{datatableId}/export/jobs/{exportJobId}',
            path_params={'datatableId': datatable_id, 'exportJobId': export_job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_flows_datatable_import_csv_jobs(
        self,
        *,
        datatable_id: str,
        body: _schemas.DataTableImportJob | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableImportJob:
        """Begin an import process for importing rows from a CSV file into a datatable. CSV file is uploaded by performing a PUT request against the URL in the returned 'uploadURI' field. Headers for the PUT request must contain all headers contained in the returned 'uploadHeaders' field.

        POST /api/v2/flows/datatables/{datatableId}/import/csv/jobs
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:edit, architect:datatableRow:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables--datatableId--import-csv-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/datatables/{datatableId}/import/csv/jobs',
            path_params={'datatableId': datatable_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_datatable_import_jobs(
        self,
        *,
        datatable_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableImportEntityListing:
        """Get all recent import jobs

        GET /api/v2/flows/datatables/{datatableId}/import/jobs
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:edit, architect:datatableRow:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--import-jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/{datatableId}/import/jobs',
            path_params={'datatableId': datatable_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_flows_datatable_import_jobs(
        self,
        *,
        datatable_id: str,
        body: _schemas.DataTableImportJob | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableImportJob:
        """Begin an import process for importing rows into a datatable. Apps should migrate to use POST /api/v2/flows/datatables/{datatableId}/import/csv/jobs instead

        POST /api/v2/flows/datatables/{datatableId}/import/jobs
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:edit, architect:datatableRow:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables--datatableId--import-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/datatables/{datatableId}/import/jobs',
            path_params={'datatableId': datatable_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_datatable_import_job(
        self,
        *,
        datatable_id: str,
        import_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableImportJob:
        """Returns the state information about an import job

        GET /api/v2/flows/datatables/{datatableId}/import/jobs/{importJobId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view, architect:datatableRow:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--import-jobs--importJobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/{datatableId}/import/jobs/{importJobId}',
            path_params={'datatableId': datatable_id, 'importJobId': import_job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_flows_datatable_rows(
        self,
        *,
        datatable_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableRowEntityListing:
        """Returns the rows for the datatable with the given id

        GET /api/v2/flows/datatables/{datatableId}/rows
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view, architect:datatableRow:view
        Query params: pageNumber, pageSize, showbrief, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--rows
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/{datatableId}/rows',
            path_params={'datatableId': datatable_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_flows_datatable_rows(
        self,
        *,
        datatable_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Create a new row entry for the datatable.

        POST /api/v2/flows/datatables/{datatableId}/rows
        OAuth Scopes: architect
        Permissions (ANY): architect:datatable:add, architect:datatableRow:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables--datatableId--rows
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/datatables/{datatableId}/rows',
            path_params={'datatableId': datatable_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_datatable_row(
        self,
        *,
        datatable_id: str,
        row_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Returns a specific row for the datatable

        GET /api/v2/flows/datatables/{datatableId}/rows/{rowId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view, architect:datatableRow:view
        Query params: showbrief
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--rows--rowId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/{datatableId}/rows/{rowId}',
            path_params={'datatableId': datatable_id, 'rowId': row_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_flows_datatable_row(
        self,
        *,
        datatable_id: str,
        row_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Update a row entry

        PUT /api/v2/flows/datatables/{datatableId}/rows/{rowId}
        OAuth Scopes: architect
        Permissions (ANY): architect:datatable:edit, architect:datatableRow:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-datatables--datatableId--rows--rowId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/flows/datatables/{datatableId}/rows/{rowId}',
            path_params={'datatableId': datatable_id, 'rowId': row_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_flows_datatable_row(
        self,
        *,
        datatable_id: str,
        row_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a row entry

        DELETE /api/v2/flows/datatables/{datatableId}/rows/{rowId}
        OAuth Scopes: architect
        Permissions (ANY): architect:datatable:delete, architect:datatableRow:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows-datatables--datatableId--rows--rowId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/flows/datatables/{datatableId}/rows/{rowId}',
            path_params={'datatableId': datatable_id, 'rowId': row_id},
            headers=headers,
            timeout=timeout,
        )

    def get_flows_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowDivisionViewEntityListing:
        """Get a pageable list of basic flow information objects filterable by query parameters.

        GET /api/v2/flows/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flow:search
        Query params: type, pageNumber, pageSize, sortBy, sortOrder, id, name, publishVersionId, publishedAfter, publishedBefore, divisionId, includeSchemas
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/divisionviews',
            query=query,
            query_collection_formats={'type': 'multi', 'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_flows_executions(
        self,
        *,
        body: _schemas.FlowExecutionLaunchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowExecutionLaunchResponse:
        """Launch an instance of a flow definition, for flow types that support it such as the 'workflow' type.

        POST /api/v2/flows/executions
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:launch
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-executions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/executions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_execution(
        self,
        *,
        flow_execution_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowRuntimeExecution:
        """Get a flow execution's details. Flow execution details are available for several days after the flow is started.

        GET /api/v2/flows/executions/{flowExecutionId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowExecution:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-executions--flowExecutionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/executions/{flowExecutionId}',
            path_params={'flowExecutionId': flow_execution_id},
            headers=headers,
            timeout=timeout,
        )

    def post_flows_export_jobs(
        self,
        *,
        body: _schemas.RegisterArchitectExportJob | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RegisterArchitectExportJobResponse:
        """Register Architect Export Job

        POST /api/v2/flows/export/jobs
        OAuth Scopes: architect
        Permissions (ALL): architect:jobExport:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-export-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/export/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_export_job(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ArchitectExportJobStateResponse:
        """Fetch Architect Export Job Status

        GET /api/v2/flows/export/jobs/{jobId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:jobExport:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-export-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/export/jobs/{jobId}',
            path_params={'jobId': job_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_flows_instances_jobs(
        self,
        *,
        body: _schemas.ExecutionDataRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetFlowExecutionDataJobResult:
        """Start a process (job) that will prepare a list of execution data IDs for download.

        POST /api/v2/flows/instances/jobs
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowInstance:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-instances-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/instances/jobs',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_instances_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetFlowExecutionDataJobResult:
        """Get the status and/or results of an asynchronous flow execution data retrieval job

        GET /api/v2/flows/instances/jobs/{jobId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowInstance:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/instances/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_flows_instances_query(
        self,
        *,
        body: _schemas.CriteriaQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowResultEntityListing:
        """Query the database of existing flow histories to look for particular flow criteria

        POST /api/v2/flows/instances/query
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowInstance:search
        Query params: indexOnly, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-instances-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/instances/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_instances_querycapabilities(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowsQueryCriteriaResponse:
        """Retrieve a list of capabilities that the org can use to query for execution data

        GET /api/v2/flows/instances/querycapabilities
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowInstance:search
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-querycapabilities
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/instances/querycapabilities',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_instances_settings_executiondata(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExecutionDataFlowSettingsResponse:
        """Get the execution history enabled setting.

        GET /api/v2/flows/instances/settings/executiondata
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowinstanceexecutiondata:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-settings-executiondata
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/instances/settings/executiondata',
            headers=headers,
            timeout=timeout,
        )

    def patch_flows_instances_settings_executiondata(
        self,
        *,
        body: _schemas.ExecutionDataSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExecutionDataFlowSettingsResponse:
        """Edit the execution history enabled setting.

        PATCH /api/v2/flows/instances/settings/executiondata
        OAuth Scopes: architect
        Permissions (ANY): architect:flowinstanceexecutiondata:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-flows-instances-settings-executiondata
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/flows/instances/settings/executiondata',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_instances_settings_loglevels(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowSettingsResponseEntityListing:
        """Retrieve a list of LogLevels for the organization.

        GET /api/v2/flows/instances/settings/loglevels
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flow:search, architect:flowLogLevel:view
        Query params: expand, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-settings-loglevels
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/instances/settings/loglevels',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_flows_instances_settings_loglevels_characteristics(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowLogLevelCharacteristicsDefinitions:
        """Gets the available flow log level characteristics for this organization.

        GET /api/v2/flows/instances/settings/loglevels/characteristics
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowLogLevel:view, architect:flowLogLevelDefault:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-settings-loglevels-characteristics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/instances/settings/loglevels/characteristics',
            headers=headers,
            timeout=timeout,
        )

    def get_flows_instances_settings_loglevels_default(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowSettingsResponse:
        """Returns the flow default log level.

        GET /api/v2/flows/instances/settings/loglevels/default
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowLogLevelDefault:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-settings-loglevels-default
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/instances/settings/loglevels/default',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_flows_instances_settings_loglevels_default(
        self,
        *,
        body: _schemas.FlowLogLevelRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowSettingsResponse:
        """Edit the flow default log level.

        PUT /api/v2/flows/instances/settings/loglevels/default
        OAuth Scopes: architect
        Permissions (ANY): architect:flowLogLevelDefault:edit
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-instances-settings-loglevels-default
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/flows/instances/settings/loglevels/default',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_flows_instances_settings_loglevels_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Resets the org log level to default, base

        DELETE /api/v2/flows/instances/settings/loglevels/default
        OAuth Scopes: architect
        Permissions (ANY): architect:flowLogLevelDefault:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows-instances-settings-loglevels-default
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/flows/instances/settings/loglevels/default',
            headers=headers,
            timeout=timeout,
        )

    def get_flows_instance(
        self,
        *,
        instance_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetFlowExecutionDataJobResult:
        """Start a process (job) to prepare a download of a singular flow execution data instance by Id

        GET /api/v2/flows/instances/{instanceId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowInstance:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances--instanceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/instances/{instanceId}',
            path_params={'instanceId': instance_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_flows_jobs(
        self,
        *,
        body: _schemas.RegisterArchitectJobRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RegisterArchitectJobResponse:
        """Register Architect Job. Returns a URL where a file, such as an Architect flow YAML file, can be PUT which will then initiate the job.

        POST /api/v2/flows/jobs
        OAuth Scopes: architect
        Permissions (ALL): architect:job:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_job(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ArchitectJobStateResponse:
        """Fetch Architect Job Status

        GET /api/v2/flows/jobs/{jobId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:job:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/jobs/{jobId}',
            path_params={'jobId': job_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_flows_lookup(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowEntityListing:
        """Look up flows by ID

        GET /api/v2/flows/lookup
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: id, pageNumber, pageSize, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-lookup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/lookup',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_flows_milestones(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowMilestoneListing:
        """Get a pageable list of flow milestones, filtered by query parameters

        GET /api/v2/flows/milestones
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowMilestone:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, description, nameOrDescription, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-milestones
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/milestones',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_flows_milestones(
        self,
        *,
        body: _schemas.FlowMilestone | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowMilestone:
        """Create a flow milestone

        POST /api/v2/flows/milestones
        OAuth Scopes: architect
        Permissions (ALL): architect:flowMilestone:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-milestones
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/milestones',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_milestones_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowMilestoneDivisionViewEntityListing:
        """Get a pageable list of basic flow milestone information objects filterable by query parameters.

        GET /api/v2/flows/milestones/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowMilestone:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-milestones-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/milestones/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_flows_milestone(
        self,
        *,
        milestone_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowMilestone:
        """Get a flow milestone

        GET /api/v2/flows/milestones/{milestoneId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowMilestone:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-milestones--milestoneId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/milestones/{milestoneId}',
            path_params={'milestoneId': milestone_id},
            headers=headers,
            timeout=timeout,
        )

    def put_flows_milestone(
        self,
        *,
        milestone_id: str,
        body: _schemas.FlowMilestone | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowMilestone:
        """Updates a flow milestone

        PUT /api/v2/flows/milestones/{milestoneId}
        OAuth Scopes: architect
        Permissions (ALL): architect:flowMilestone:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-milestones--milestoneId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/flows/milestones/{milestoneId}',
            path_params={'milestoneId': milestone_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_flows_milestone(
        self,
        *,
        milestone_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a flow milestone.

        DELETE /api/v2/flows/milestones/{milestoneId}
        OAuth Scopes: architect
        Permissions (ALL): architect:flowMilestone:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows-milestones--milestoneId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/flows/milestones/{milestoneId}',
            path_params={'milestoneId': milestone_id},
            headers=headers,
            timeout=timeout,
        )

    def get_flows_outcomes(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowOutcomeListing:
        """Get a pageable list of flow outcomes, filtered by query parameters

        GET /api/v2/flows/outcomes
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowOutcome:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, description, nameOrDescription, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-outcomes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/outcomes',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_flows_outcomes(
        self,
        *,
        body: _schemas.FlowOutcome | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowOutcome:
        """Create a flow outcome

        POST /api/v2/flows/outcomes
        OAuth Scopes: architect
        Permissions (ALL): architect:flowOutcome:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-outcomes
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/outcomes',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_outcomes_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowOutcomeDivisionViewEntityListing:
        """Get a pageable list of basic flow outcome information objects filterable by query parameters.

        GET /api/v2/flows/outcomes/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowOutcome:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-outcomes-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/outcomes/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_flows_outcome(
        self,
        *,
        flow_outcome_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowOutcome:
        """Get a flow outcome

        GET /api/v2/flows/outcomes/{flowOutcomeId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowOutcome:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-outcomes--flowOutcomeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/outcomes/{flowOutcomeId}',
            path_params={'flowOutcomeId': flow_outcome_id},
            headers=headers,
            timeout=timeout,
        )

    def put_flows_outcome(
        self,
        *,
        flow_outcome_id: str,
        body: _schemas.FlowOutcome | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Updates a flow outcome

        PUT /api/v2/flows/outcomes/{flowOutcomeId}
        OAuth Scopes: architect
        Permissions (ALL): architect:flowOutcome:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-outcomes--flowOutcomeId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/flows/outcomes/{flowOutcomeId}',
            path_params={'flowOutcomeId': flow_outcome_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_flows_validate_jobs(
        self,
        *,
        body: _schemas.RegisterArchitectValidateJob | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RegisterArchitectValidateJobResponse:
        """Register Architect Validate Job

        POST /api/v2/flows/validate/jobs
        OAuth Scopes: architect
        Permissions (ALL): architect:jobValidate:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-validate-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/validate/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flows_validate_job(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ArchitectValidateJobStateResponse:
        """Fetch Architect Validate Job Status

        GET /api/v2/flows/validate/jobs/{jobId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:jobValidate:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-validate-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/validate/jobs/{jobId}',
            path_params={'jobId': job_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_flow(
        self,
        *,
        flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Get flow

        GET /api/v2/flows/{flowId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: deleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}',
            path_params={'flowId': flow_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_flow(
        self,
        *,
        flow_id: str,
        body: _schemas.Flow | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Update flow

        PUT /api/v2/flows/{flowId}
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows--flowId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/flows/{flowId}',
            path_params={'flowId': flow_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_flow(
        self,
        *,
        flow_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete flow

        DELETE /api/v2/flows/{flowId}
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows--flowId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/flows/{flowId}',
            path_params={'flowId': flow_id},
            headers=headers,
            timeout=timeout,
        )

    def post_flow_history(
        self,
        *,
        flow_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Generate flow history

        POST /api/v2/flows/{flowId}/history
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows--flowId--history
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/{flowId}/history',
            path_params={'flowId': flow_id},
            headers=headers,
            timeout=timeout,
        )

    def get_flow_history_history_id(
        self,
        *,
        flow_id: str,
        history_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoryListing:
        """Get generated flow history

        GET /api/v2/flows/{flowId}/history/{historyId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: pageNumber, pageSize, sortOrder, sortBy, action
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--history--historyId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/history/{historyId}',
            path_params={'flowId': flow_id, 'historyId': history_id},
            query=query,
            query_collection_formats={'action': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_flow_instances_settings_loglevels(
        self,
        *,
        flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowSettingsResponse:
        """Retrieves the log level for a flow by flow id.

        GET /api/v2/flows/{flowId}/instances/settings/loglevels
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowLogLevel:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--instances-settings-loglevels
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/instances/settings/loglevels',
            path_params={'flowId': flow_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_flow_instances_settings_loglevels(
        self,
        *,
        flow_id: str,
        body: _schemas.FlowLogLevelRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowSettingsResponse:
        """Set the logLevel for a particular flow id

        POST /api/v2/flows/{flowId}/instances/settings/loglevels
        OAuth Scopes: architect
        Permissions (ALL): architect:flowLogLevel:add
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows--flowId--instances-settings-loglevels
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/{flowId}/instances/settings/loglevels',
            path_params={'flowId': flow_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_flow_instances_settings_loglevels(
        self,
        *,
        flow_id: str,
        body: _schemas.FlowLogLevelRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowSettingsResponse:
        """Edit the logLevel for a particular flow id

        PUT /api/v2/flows/{flowId}/instances/settings/loglevels
        OAuth Scopes: architect
        Permissions (ALL): architect:flowLogLevel:edit
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows--flowId--instances-settings-loglevels
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/flows/{flowId}/instances/settings/loglevels',
            path_params={'flowId': flow_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_flow_instances_settings_loglevels(
        self,
        *,
        flow_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a log level for a flow by flow id.

        DELETE /api/v2/flows/{flowId}/instances/settings/loglevels
        OAuth Scopes: architect
        Permissions (ALL): architect:flowLogLevel:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows--flowId--instances-settings-loglevels
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/flows/{flowId}/instances/settings/loglevels',
            path_params={'flowId': flow_id},
            headers=headers,
            timeout=timeout,
        )

    def get_flow_latestconfiguration(
        self,
        *,
        flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, _t.Any]:
        """Get the latest configuration for flow

        GET /api/v2/flows/{flowId}/latestconfiguration
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: deleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--latestconfiguration
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/latestconfiguration',
            path_params={'flowId': flow_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_flow_versions(
        self,
        *,
        flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowVersionEntityListing:
        """Get flow version list

        GET /api/v2/flows/{flowId}/versions
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: pageNumber, pageSize, deleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/versions',
            path_params={'flowId': flow_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_flow_versions(
        self,
        *,
        flow_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowVersion:
        """Create flow version

        POST /api/v2/flows/{flowId}/versions
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows--flowId--versions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/flows/{flowId}/versions',
            path_params={'flowId': flow_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_flow_version(
        self,
        *,
        flow_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowVersion:
        """Get flow version

        GET /api/v2/flows/{flowId}/versions/{versionId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: deleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/versions/{versionId}',
            path_params={'flowId': flow_id, 'versionId': version_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_flow_version_configuration(
        self,
        *,
        flow_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, _t.Any]:
        """Get flow version configuration

        GET /api/v2/flows/{flowId}/versions/{versionId}/configuration
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: deleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId--configuration
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/versions/{versionId}/configuration',
            path_params={'flowId': flow_id, 'versionId': version_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_flow_version_health(
        self,
        *,
        flow_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowHealth:
        """Get overall health scores for all intents present in the NLU domain version associated with the bot flow version.

        GET /api/v2/flows/{flowId}/versions/{versionId}/health
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId--health
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/versions/{versionId}/health',
            path_params={'flowId': flow_id, 'versionId': version_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_flow_version_intent_health(
        self,
        *,
        flow_id: str,
        version_id: str,
        intent_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowHealthIntent:
        """Get health scores and other health metrics for a specific intent. This includes the health metrics for each utterance in an intent.

        GET /api/v2/flows/{flowId}/versions/{versionId}/intents/{intentId}/health
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId--intents--intentId--health
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/versions/{versionId}/intents/{intentId}/health',
            path_params={'flowId': flow_id, 'versionId': version_id, 'intentId': intent_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_flow_version_intent_utterance_health(
        self,
        *,
        flow_id: str,
        version_id: str,
        intent_id: str,
        utterance_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowHealthUtterance:
        """Get health metrics associated with a specific utterance of an intent.

        GET /api/v2/flows/{flowId}/versions/{versionId}/intents/{intentId}/utterances/{utteranceId}/health
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId--intents--intentId--utterances--utteranceId--health
        """
        return self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/versions/{versionId}/intents/{intentId}/utterances/{utteranceId}/health',
            path_params={'flowId': flow_id, 'versionId': version_id, 'intentId': intent_id, 'utteranceId': utterance_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncArchitectApi:
    """Asynchronous Architect API (150 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_architect_capabilities(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Capabilities:
        """Get Architect capabilities such as actions, data types, flow types, functions, and languages

        GET /api/v2/architect/capabilities
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:ui:view
        Query params: expand, language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-capabilities
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/capabilities',
            query=query,
            query_collection_formats={'expand': 'multi', 'language': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_dependencytracking(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyObjectEntityListing | None:
        """Get Dependency Tracking objects that have a given display name

        GET /api/v2/architect/dependencytracking
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: pageNumber, pageSize, name, objectType, consumedResources, consumingResources, consumedResourceType, consumingResourceType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking',
            query=query,
            query_collection_formats={'objectType': 'multi', 'consumedResourceType': 'multi', 'consumingResourceType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_dependencytracking_build(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyStatus:
        """Get Dependency Tracking build status for an organization

        GET /api/v2/architect/dependencytracking/build
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-build
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/build',
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_dependencytracking_build(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Rebuild Dependency Tracking data for an organization

        POST /api/v2/architect/dependencytracking/build
        OAuth Scopes: architect
        Permissions (ALL): architect:dependencyTracking:rebuild
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-dependencytracking-build
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/dependencytracking/build',
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_dependencytracking_consumedresources(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsumedResourcesEntityListing | None:
        """Get resources that are consumed by a given Dependency Tracking object

        GET /api/v2/architect/dependencytracking/consumedresources
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: id, version, objectType, resourceType, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-consumedresources
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/consumedresources',
            query=query,
            query_collection_formats={'resourceType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_dependencytracking_consumingresources(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ConsumingResourcesEntityListing | None:
        """Get resources that consume a given Dependency Tracking object

        GET /api/v2/architect/dependencytracking/consumingresources
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: id, objectType, resourceType, version, pageNumber, pageSize, flowFilter
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-consumingresources
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/consumingresources',
            query=query,
            query_collection_formats={'resourceType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_dependencytracking_deletedresourceconsumers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyObjectEntityListing | None:
        """Get Dependency Tracking objects that consume deleted resources

        GET /api/v2/architect/dependencytracking/deletedresourceconsumers
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: name, objectType, flowFilter, consumedResources, consumedResourceType, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-deletedresourceconsumers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/deletedresourceconsumers',
            query=query,
            query_collection_formats={'objectType': 'multi', 'consumedResourceType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_dependencytracking_object(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyObject | None:
        """Get a Dependency Tracking object

        GET /api/v2/architect/dependencytracking/object
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: id, version, objectType, consumedResources, consumingResources, consumedResourceType, consumingResourceType, consumedResourceRequest
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-object
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/object',
            query=query,
            query_collection_formats={'consumedResourceType': 'multi', 'consumingResourceType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_dependencytracking_types(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyTypeEntityListing:
        """Get Dependency Tracking types.

        GET /api/v2/architect/dependencytracking/types
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-types
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/types',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_dependencytracking_type(
        self,
        *,
        type_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyType:
        """Get a Dependency Tracking type.

        GET /api/v2/architect/dependencytracking/types/{typeId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-types--typeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/types/{typeId}',
            path_params={'typeId': type_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_dependencytracking_updatedresourceconsumers(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DependencyObjectEntityListing | None:
        """Get Dependency Tracking objects that depend on updated resources

        GET /api/v2/architect/dependencytracking/updatedresourceconsumers
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:dependencyTracking:view
        Query params: name, objectType, consumedResources, consumedResourceType, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-dependencytracking-updatedresourceconsumers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/dependencytracking/updatedresourceconsumers',
            query=query,
            query_collection_formats={'objectType': 'multi', 'consumedResourceType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_emergencygroups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyGroupListing:
        """Get a list of emergency groups.

        GET /api/v2/architect/emergencygroups
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:emergencyGroup:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-emergencygroups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/emergencygroups',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_emergencygroups(
        self,
        *,
        body: _schemas.EmergencyGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyGroup:
        """Creates a new emergency group

        POST /api/v2/architect/emergencygroups
        OAuth Scopes: architect
        Permissions (ALL): routing:emergencyGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-emergencygroups
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/emergencygroups',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_emergencygroups_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyGroupDivisionViewEntityListing:
        """Get a pageable list of basic emergency group objects filterable by query parameters.

        GET /api/v2/architect/emergencygroups/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:emergencyGroup:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-emergencygroups-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/emergencygroups/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_emergencygroup(
        self,
        *,
        emergency_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyGroup:
        """Gets a emergency group by ID

        GET /api/v2/architect/emergencygroups/{emergencyGroupId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:emergencyGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-emergencygroups--emergencyGroupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/emergencygroups/{emergencyGroupId}',
            path_params={'emergencyGroupId': emergency_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_architect_emergencygroup(
        self,
        *,
        emergency_group_id: str,
        body: _schemas.EmergencyGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmergencyGroup:
        """Updates a emergency group by ID

        PUT /api/v2/architect/emergencygroups/{emergencyGroupId}
        OAuth Scopes: architect
        Permissions (ALL): routing:emergencyGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-emergencygroups--emergencyGroupId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/architect/emergencygroups/{emergencyGroupId}',
            path_params={'emergencyGroupId': emergency_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_emergencygroup(
        self,
        *,
        emergency_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a emergency group by ID

        DELETE /api/v2/architect/emergencygroups/{emergencyGroupId}
        OAuth Scopes: architect
        Permissions (ALL): routing:emergencyGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-emergencygroups--emergencyGroupId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/emergencygroups/{emergencyGroupId}',
            path_params={'emergencyGroupId': emergency_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_grammars(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GrammarListing:
        """Get a pageable list of grammars, filtered by query parameters

        GET /api/v2/architect/grammars
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:grammar:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, description, nameOrDescription, includeFileUrls
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-grammars
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/grammars',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_grammars(
        self,
        *,
        body: _schemas.Grammar | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Grammar:
        """Create a new grammar

        POST /api/v2/architect/grammars
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-grammars
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/grammars',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_grammar(
        self,
        *,
        grammar_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Grammar:
        """Get a grammar

        GET /api/v2/architect/grammars/{grammarId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:grammar:view
        Query params: includeFileUrls
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-grammars--grammarId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/grammars/{grammarId}',
            path_params={'grammarId': grammar_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_architect_grammar(
        self,
        *,
        grammar_id: str,
        body: _schemas.Grammar | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Grammar:
        """Updates a grammar

        PATCH /api/v2/architect/grammars/{grammarId}
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-architect-grammars--grammarId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/architect/grammars/{grammarId}',
            path_params={'grammarId': grammar_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_grammar(
        self,
        *,
        grammar_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a grammar.

        DELETE /api/v2/architect/grammars/{grammarId}
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-grammars--grammarId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/grammars/{grammarId}',
            path_params={'grammarId': grammar_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_grammar_languages(
        self,
        *,
        grammar_id: str,
        body: _schemas.GrammarLanguage | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GrammarLanguage:
        """Create a new language for a given grammar

        POST /api/v2/architect/grammars/{grammarId}/languages
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-grammars--grammarId--languages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/grammars/{grammarId}/languages',
            path_params={'grammarId': grammar_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_grammar_language(
        self,
        *,
        grammar_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GrammarLanguage:
        """Get a grammar language.

        GET /api/v2/architect/grammars/{grammarId}/languages/{languageCode}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:grammar:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-grammars--grammarId--languages--languageCode-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    async def patch_architect_grammar_language(
        self,
        *,
        grammar_id: str,
        language_code: str,
        body: _schemas.GrammarLanguageUpdate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GrammarLanguage:
        """Updates a grammar language

        PATCH /api/v2/architect/grammars/{grammarId}/languages/{languageCode}
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-architect-grammars--grammarId--languages--languageCode-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_grammar_language(
        self,
        *,
        grammar_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete specified grammar language

        DELETE /api/v2/architect/grammars/{grammarId}/languages/{languageCode}
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-grammars--grammarId--languages--languageCode-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_grammar_language_files_dtmf(
        self,
        *,
        grammar_id: str,
        language_code: str,
        body: _schemas.GrammarFileUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates a presigned URL for uploading a grammar DTMF mode file

        POST /api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/dtmf
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-grammars--grammarId--languages--languageCode--files-dtmf
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/dtmf',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_grammar_language_files_dtmf(
        self,
        *,
        grammar_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Clear the DTMF mode file for the grammar language if there is one

        DELETE /api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/dtmf
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-grammars--grammarId--languages--languageCode--files-dtmf
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/dtmf',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_grammar_language_files_voice(
        self,
        *,
        grammar_id: str,
        language_code: str,
        body: _schemas.GrammarFileUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Creates a presigned URL for uploading a grammar voice mode file

        POST /api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/voice
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-grammars--grammarId--languages--languageCode--files-voice
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/voice',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_grammar_language_files_voice(
        self,
        *,
        grammar_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Clear the voice mode file for the grammar language if there is one

        DELETE /api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/voice
        OAuth Scopes: architect
        Permissions (ALL): architect:grammar:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-grammars--grammarId--languages--languageCode--files-voice
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/grammars/{grammarId}/languages/{languageCode}/files/voice',
            path_params={'grammarId': grammar_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_ivrs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVREntityListing:
        """Get IVR configs.

        GET /api/v2/architect/ivrs
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:callRoute:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, name, dnis, scheduleGroup, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-ivrs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/ivrs',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_ivrs(
        self,
        *,
        body: _schemas.IVR | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVR:
        """Create IVR config.

        POST /api/v2/architect/ivrs
        OAuth Scopes: architect
        Permissions (ALL): routing:callRoute:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-ivrs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/ivrs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_ivrs_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVRDivisionViewEntityListing:
        """Get a pageable list of basic ivr configuration information objects filterable by query parameters.

        GET /api/v2/architect/ivrs/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:callRoute:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-ivrs-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/ivrs/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_ivr(
        self,
        *,
        ivr_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVR:
        """Get an IVR config.

        GET /api/v2/architect/ivrs/{ivrId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:callRoute:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-ivrs--ivrId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/ivrs/{ivrId}',
            path_params={'ivrId': ivr_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_architect_ivr(
        self,
        *,
        ivr_id: str,
        body: _schemas.IVR | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVR:
        """Update an IVR Config.

        PUT /api/v2/architect/ivrs/{ivrId}
        OAuth Scopes: architect
        Permissions (ALL): routing:callRoute:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-ivrs--ivrId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/architect/ivrs/{ivrId}',
            path_params={'ivrId': ivr_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_ivr(
        self,
        *,
        ivr_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an IVR Config.

        DELETE /api/v2/architect/ivrs/{ivrId}
        OAuth Scopes: architect
        Permissions (ALL): routing:callRoute:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-ivrs--ivrId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/ivrs/{ivrId}',
            path_params={'ivrId': ivr_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_ivr_identityresolution(
        self,
        *,
        ivr_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVRIdentityResolutionConfig:
        """Get an IVR IdentityResolutionConfig.

        GET /api/v2/architect/ivrs/{ivrId}/identityresolution
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:callRoute:view, routing:identityResolutionIvr:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-ivrs--ivrId--identityresolution
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/ivrs/{ivrId}/identityresolution',
            path_params={'ivrId': ivr_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_architect_ivr_identityresolution(
        self,
        *,
        ivr_id: str,
        body: _schemas.IVRIdentityResolutionConfig | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IVRIdentityResolutionConfig:
        """Update an IVR IdentityResolutionConfig.

        PUT /api/v2/architect/ivrs/{ivrId}/identityresolution
        OAuth Scopes: architect
        Permissions (ALL): routing:callRoute:edit, routing:identityResolutionIvr:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-ivrs--ivrId--identityresolution
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/architect/ivrs/{ivrId}/identityresolution',
            path_params={'ivrId': ivr_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_prompts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PromptEntityListing:
        """Get a pageable list of user prompts

        GET /api/v2/architect/prompts
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:userPrompt:view
        Query params: pageNumber, pageSize, name, description, nameOrDescription, sortBy, sortOrder, includeMediaUris, includeResources, language, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/prompts',
            query=query,
            query_collection_formats={'name': 'multi', 'language': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_prompts(
        self,
        *,
        body: _schemas.Prompt | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Prompt:
        """Create a new user prompt

        POST /api/v2/architect/prompts
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-prompts
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/prompts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_prompts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Batch-delete a list of prompts

        DELETE /api/v2/architect/prompts
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-prompts
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/prompts',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_prompt(
        self,
        *,
        prompt_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Prompt:
        """Get specified user prompt

        GET /api/v2/architect/prompts/{promptId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:userPrompt:view
        Query params: includeMediaUris, includeResources, language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts--promptId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/prompts/{promptId}',
            path_params={'promptId': prompt_id},
            query=query,
            query_collection_formats={'language': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_architect_prompt(
        self,
        *,
        prompt_id: str,
        body: _schemas.Prompt | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Prompt:
        """Update specified user prompt

        PUT /api/v2/architect/prompts/{promptId}
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-prompts--promptId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/architect/prompts/{promptId}',
            path_params={'promptId': prompt_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_prompt(
        self,
        *,
        prompt_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete specified user prompt

        DELETE /api/v2/architect/prompts/{promptId}
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:delete
        Query params: allResources
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-prompts--promptId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/prompts/{promptId}',
            path_params={'promptId': prompt_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_prompt_history(
        self,
        *,
        prompt_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Generate prompt history

        POST /api/v2/architect/prompts/{promptId}/history
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-prompts--promptId--history
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/prompts/{promptId}/history',
            path_params={'promptId': prompt_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_prompt_history_history_id(
        self,
        *,
        prompt_id: str,
        history_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoryListing:
        """Get generated prompt history

        GET /api/v2/architect/prompts/{promptId}/history/{historyId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:userPrompt:view
        Query params: pageNumber, pageSize, sortOrder, sortBy, action
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts--promptId--history--historyId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/prompts/{promptId}/history/{historyId}',
            path_params={'promptId': prompt_id, 'historyId': history_id},
            query=query,
            query_collection_formats={'action': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_prompt_resources(
        self,
        *,
        prompt_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PromptAssetEntityListing:
        """Get a pageable list of user prompt resources

        GET /api/v2/architect/prompts/{promptId}/resources
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:userPrompt:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts--promptId--resources
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/prompts/{promptId}/resources',
            path_params={'promptId': prompt_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_prompt_resources(
        self,
        *,
        prompt_id: str,
        body: _schemas.PromptAssetCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PromptAsset:
        """Create a new user prompt resource

        POST /api/v2/architect/prompts/{promptId}/resources
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-prompts--promptId--resources
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/prompts/{promptId}/resources',
            path_params={'promptId': prompt_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_prompt_resource(
        self,
        *,
        prompt_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PromptAsset:
        """Get specified user prompt resource

        GET /api/v2/architect/prompts/{promptId}/resources/{languageCode}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:userPrompt:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-prompts--promptId--resources--languageCode-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/prompts/{promptId}/resources/{languageCode}',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    async def put_architect_prompt_resource(
        self,
        *,
        prompt_id: str,
        language_code: str,
        body: _schemas.PromptAsset | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PromptAsset:
        """Update specified user prompt resource

        PUT /api/v2/architect/prompts/{promptId}/resources/{languageCode}
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-prompts--promptId--resources--languageCode-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/architect/prompts/{promptId}/resources/{languageCode}',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_prompt_resource(
        self,
        *,
        prompt_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete specified user prompt resource

        DELETE /api/v2/architect/prompts/{promptId}/resources/{languageCode}
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-prompts--promptId--resources--languageCode-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/prompts/{promptId}/resources/{languageCode}',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_prompt_resource_audio(
        self,
        *,
        prompt_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete specified user prompt resource audio

        DELETE /api/v2/architect/prompts/{promptId}/resources/{languageCode}/audio
        OAuth Scopes: architect
        Permissions (ALL): architect:userPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-prompts--promptId--resources--languageCode--audio
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/prompts/{promptId}/resources/{languageCode}/audio',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_schedulegroups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleGroupEntityListing:
        """Get a list of schedule groups.

        GET /api/v2/architect/schedulegroups
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:scheduleGroup:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, name, scheduleIds, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedulegroups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/schedulegroups',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_schedulegroups(
        self,
        *,
        body: _schemas.ScheduleGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleGroup:
        """Creates a new schedule group

        POST /api/v2/architect/schedulegroups
        OAuth Scopes: architect
        Permissions (ALL): routing:scheduleGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-schedulegroups
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/schedulegroups',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_schedulegroups_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleGroupDivisionViewEntityListing:
        """Get a pageable list of basic schedule group configuration information objects filterable by query parameters.

        GET /api/v2/architect/schedulegroups/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:scheduleGroup:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedulegroups-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/schedulegroups/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_schedulegroup(
        self,
        *,
        schedule_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleGroup:
        """Gets a schedule group by ID

        GET /api/v2/architect/schedulegroups/{scheduleGroupId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:scheduleGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedulegroups--scheduleGroupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/schedulegroups/{scheduleGroupId}',
            path_params={'scheduleGroupId': schedule_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_architect_schedulegroup(
        self,
        *,
        schedule_group_id: str,
        body: _schemas.ScheduleGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleGroup:
        """Updates a schedule group by ID

        PUT /api/v2/architect/schedulegroups/{scheduleGroupId}
        OAuth Scopes: architect
        Permissions (ALL): routing:scheduleGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-schedulegroups--scheduleGroupId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/architect/schedulegroups/{scheduleGroupId}',
            path_params={'scheduleGroupId': schedule_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_schedulegroup(
        self,
        *,
        schedule_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a schedule group by ID

        DELETE /api/v2/architect/schedulegroups/{scheduleGroupId}
        OAuth Scopes: architect
        Permissions (ALL): routing:scheduleGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-schedulegroups--scheduleGroupId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/schedulegroups/{scheduleGroupId}',
            path_params={'scheduleGroupId': schedule_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_schedules(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleEntityListing:
        """Get a list of schedules.

        GET /api/v2/architect/schedules
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:schedule:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/schedules',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_schedules(
        self,
        *,
        body: _schemas.Schedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Schedule:
        """Create a new schedule.

        POST /api/v2/architect/schedules
        OAuth Scopes: architect
        Permissions (ALL): routing:schedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-schedules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/schedules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_schedules_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ScheduleDivisionViewEntityListing:
        """Get a pageable list of basic schedule configuration information objects filterable by query parameters.

        GET /api/v2/architect/schedules/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:schedule:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedules-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/schedules/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_schedule(
        self,
        *,
        schedule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Schedule:
        """Get a schedule by ID

        GET /api/v2/architect/schedules/{scheduleId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): routing:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-schedules--scheduleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/schedules/{scheduleId}',
            path_params={'scheduleId': schedule_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_architect_schedule(
        self,
        *,
        schedule_id: str,
        body: _schemas.Schedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Schedule:
        """Update schedule by ID

        PUT /api/v2/architect/schedules/{scheduleId}
        OAuth Scopes: architect
        Permissions (ALL): routing:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-schedules--scheduleId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/architect/schedules/{scheduleId}',
            path_params={'scheduleId': schedule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_schedule(
        self,
        *,
        schedule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schedule by id

        DELETE /api/v2/architect/schedules/{scheduleId}
        OAuth Scopes: architect
        Permissions (ALL): routing:schedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-schedules--scheduleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/schedules/{scheduleId}',
            path_params={'scheduleId': schedule_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_systemprompts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SystemPromptEntityListing:
        """Get System Prompts

        GET /api/v2/architect/systemprompts
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:systemPrompt:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, name, description, nameOrDescription, includeMediaUris, includeResources, language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/systemprompts',
            query=query,
            query_collection_formats={'language': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_systemprompt(
        self,
        *,
        prompt_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SystemPrompt:
        """Get a system prompt

        GET /api/v2/architect/systemprompts/{promptId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:systemPrompt:view
        Query params: includeMediaUris, includeResources, language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts--promptId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/systemprompts/{promptId}',
            path_params={'promptId': prompt_id},
            query=query,
            query_collection_formats={'language': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_systemprompt_history(
        self,
        *,
        prompt_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Generate system prompt history

        POST /api/v2/architect/systemprompts/{promptId}/history
        OAuth Scopes: architect
        Permissions (ALL): architect:systemPrompt:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-systemprompts--promptId--history
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/systemprompts/{promptId}/history',
            path_params={'promptId': prompt_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_systemprompt_history_history_id(
        self,
        *,
        prompt_id: str,
        history_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoryListing:
        """Get generated prompt history

        GET /api/v2/architect/systemprompts/{promptId}/history/{historyId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:systemPrompt:view
        Query params: pageNumber, pageSize, sortOrder, sortBy, action
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts--promptId--history--historyId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/systemprompts/{promptId}/history/{historyId}',
            path_params={'promptId': prompt_id, 'historyId': history_id},
            query=query,
            query_collection_formats={'action': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_systemprompt_resources(
        self,
        *,
        prompt_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SystemPromptAssetEntityListing:
        """Get system prompt resources.

        GET /api/v2/architect/systemprompts/{promptId}/resources
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:systemPrompt:view
        Query params: pageNumber, pageSize, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts--promptId--resources
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/systemprompts/{promptId}/resources',
            path_params={'promptId': prompt_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_architect_systemprompt_resources(
        self,
        *,
        prompt_id: str,
        body: _schemas.SystemPromptAsset | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SystemPromptAsset:
        """Create system prompt resource override.

        POST /api/v2/architect/systemprompts/{promptId}/resources
        OAuth Scopes: architect
        Permissions (ALL): architect:systemPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-architect-systemprompts--promptId--resources
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/architect/systemprompts/{promptId}/resources',
            path_params={'promptId': prompt_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_architect_systemprompt_resource(
        self,
        *,
        prompt_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SystemPromptAsset:
        """Get a system prompt resource.

        GET /api/v2/architect/systemprompts/{promptId}/resources/{languageCode}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:systemPrompt:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-architect-systemprompts--promptId--resources--languageCode-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/architect/systemprompts/{promptId}/resources/{languageCode}',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    async def put_architect_systemprompt_resource(
        self,
        *,
        prompt_id: str,
        language_code: str,
        body: _schemas.SystemPromptAsset | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SystemPromptAsset:
        """Updates a system prompt resource override.

        PUT /api/v2/architect/systemprompts/{promptId}/resources/{languageCode}
        OAuth Scopes: architect
        Permissions (ALL): architect:systemPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-architect-systemprompts--promptId--resources--languageCode-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/architect/systemprompts/{promptId}/resources/{languageCode}',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_architect_systemprompt_resource(
        self,
        *,
        prompt_id: str,
        language_code: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a system prompt resource override.

        DELETE /api/v2/architect/systemprompts/{promptId}/resources/{languageCode}
        OAuth Scopes: architect
        Permissions (ALL): architect:systemPrompt:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-architect-systemprompts--promptId--resources--languageCode-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/architect/systemprompts/{promptId}/resources/{languageCode}',
            path_params={'promptId': prompt_id, 'languageCode': language_code},
            headers=headers,
            timeout=timeout,
        )

    async def get_flows(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowEntityListing:
        """Get a pageable list of flows, filtered by query parameters

        GET /api/v2/flows
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: type, pageNumber, pageSize, sortBy, sortOrder, id, name, description, nameOrDescription, publishVersionId, editableBy, lockedBy, lockedByClientId, secure, deleted, includeSchemas, virtualAgentEnabled, publishedAfter, publishedBefore, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows',
            query=query,
            query_collection_formats={'type': 'multi', 'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_flows(
        self,
        *,
        body: _schemas.Flow | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Create flow

        POST /api/v2/flows
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:add
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_flows(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Batch-delete a list of flows

        DELETE /api/v2/flows
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/flows',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_actions_checkin(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Check-in flow

        POST /api/v2/flows/actions/checkin
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:edit, architect:flow:unlock
        Query params: flow
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-checkin
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/actions/checkin',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_actions_checkout(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Check-out flow

        POST /api/v2/flows/actions/checkout
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:edit
        Query params: flow
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-checkout
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/actions/checkout',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_actions_deactivate(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Deactivate flow

        POST /api/v2/flows/actions/deactivate
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:publish
        Query params: flow
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-deactivate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/actions/deactivate',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_actions_publish(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation | None:
        """Publish flow

        POST /api/v2/flows/actions/publish
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:publish, architect:flow:unlock
        Query params: flow, version
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-publish
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/actions/publish',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_actions_revert(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Revert flow

        POST /api/v2/flows/actions/revert
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:edit
        Query params: flow
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-revert
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/actions/revert',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_actions_unlock(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Unlock flow

        POST /api/v2/flows/actions/unlock
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:unlock
        Query params: flow
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-actions-unlock
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/actions/unlock',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_datatables(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTablesDomainEntityListing:
        """Retrieve a list of datatables for the org

        GET /api/v2/flows/datatables
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view
        Query params: expand, pageNumber, pageSize, sortBy, sortOrder, divisionId, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/datatables',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_datatables(
        self,
        *,
        body: _schemas.DataTable | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTable:
        """Create a new datatable with the specified json-schema definition

        POST /api/v2/flows/datatables
        OAuth Scopes: architect
        Permissions (ANY): architect:datatable:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/datatables',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_datatables_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTablesDomainEntityListing:
        """Retrieve a list of datatables for the org

        GET /api/v2/flows/datatables/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:datatable:search
        Query params: expand, pageNumber, pageSize, sortBy, sortOrder, divisionId, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/divisionviews',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_datatables_divisionview(
        self,
        *,
        datatable_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTable:
        """Returns a specific datatable by id

        GET /api/v2/flows/datatables/divisionviews/{datatableId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:datatable:search
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables-divisionviews--datatableId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/divisionviews/{datatableId}',
            path_params={'datatableId': datatable_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_datatable(
        self,
        *,
        datatable_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTable:
        """Returns a specific datatable by id

        GET /api/v2/flows/datatables/{datatableId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/{datatableId}',
            path_params={'datatableId': datatable_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_flows_datatable(
        self,
        *,
        datatable_id: str,
        body: _schemas.DataTable | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTable:
        """Updates a specific datatable by id

        PUT /api/v2/flows/datatables/{datatableId}
        OAuth Scopes: architect
        Permissions (ANY): architect:datatable:edit
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-datatables--datatableId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/flows/datatables/{datatableId}',
            path_params={'datatableId': datatable_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_flows_datatable(
        self,
        *,
        datatable_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """deletes a specific datatable by id

        DELETE /api/v2/flows/datatables/{datatableId}
        OAuth Scopes: architect
        Permissions (ANY): architect:datatable:delete
        Query params: force
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows-datatables--datatableId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/flows/datatables/{datatableId}',
            path_params={'datatableId': datatable_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_datatable_export_jobs(
        self,
        *,
        datatable_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableExportJob:
        """Begin an export process for exporting all rows from a datatable

        POST /api/v2/flows/datatables/{datatableId}/export/jobs
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view, architect:datatableRow:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables--datatableId--export-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/datatables/{datatableId}/export/jobs',
            path_params={'datatableId': datatable_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_datatable_export_job(
        self,
        *,
        datatable_id: str,
        export_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableExportJob:
        """Returns the state information about an export job

        GET /api/v2/flows/datatables/{datatableId}/export/jobs/{exportJobId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view, architect:datatableRow:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--export-jobs--exportJobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/{datatableId}/export/jobs/{exportJobId}',
            path_params={'datatableId': datatable_id, 'exportJobId': export_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_datatable_import_csv_jobs(
        self,
        *,
        datatable_id: str,
        body: _schemas.DataTableImportJob | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableImportJob:
        """Begin an import process for importing rows from a CSV file into a datatable. CSV file is uploaded by performing a PUT request against the URL in the returned 'uploadURI' field. Headers for the PUT request must contain all headers contained in the returned 'uploadHeaders' field.

        POST /api/v2/flows/datatables/{datatableId}/import/csv/jobs
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:edit, architect:datatableRow:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables--datatableId--import-csv-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/datatables/{datatableId}/import/csv/jobs',
            path_params={'datatableId': datatable_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_datatable_import_jobs(
        self,
        *,
        datatable_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableImportEntityListing:
        """Get all recent import jobs

        GET /api/v2/flows/datatables/{datatableId}/import/jobs
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:edit, architect:datatableRow:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--import-jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/{datatableId}/import/jobs',
            path_params={'datatableId': datatable_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_datatable_import_jobs(
        self,
        *,
        datatable_id: str,
        body: _schemas.DataTableImportJob | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableImportJob:
        """Begin an import process for importing rows into a datatable. Apps should migrate to use POST /api/v2/flows/datatables/{datatableId}/import/csv/jobs instead

        POST /api/v2/flows/datatables/{datatableId}/import/jobs
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:edit, architect:datatableRow:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables--datatableId--import-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/datatables/{datatableId}/import/jobs',
            path_params={'datatableId': datatable_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_datatable_import_job(
        self,
        *,
        datatable_id: str,
        import_job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableImportJob:
        """Returns the state information about an import job

        GET /api/v2/flows/datatables/{datatableId}/import/jobs/{importJobId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view, architect:datatableRow:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--import-jobs--importJobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/{datatableId}/import/jobs/{importJobId}',
            path_params={'datatableId': datatable_id, 'importJobId': import_job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_datatable_rows(
        self,
        *,
        datatable_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataTableRowEntityListing:
        """Returns the rows for the datatable with the given id

        GET /api/v2/flows/datatables/{datatableId}/rows
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view, architect:datatableRow:view
        Query params: pageNumber, pageSize, showbrief, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--rows
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/{datatableId}/rows',
            path_params={'datatableId': datatable_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_datatable_rows(
        self,
        *,
        datatable_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Create a new row entry for the datatable.

        POST /api/v2/flows/datatables/{datatableId}/rows
        OAuth Scopes: architect
        Permissions (ANY): architect:datatable:add, architect:datatableRow:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-datatables--datatableId--rows
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/datatables/{datatableId}/rows',
            path_params={'datatableId': datatable_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_datatable_row(
        self,
        *,
        datatable_id: str,
        row_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Returns a specific row for the datatable

        GET /api/v2/flows/datatables/{datatableId}/rows/{rowId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:datatable:view, architect:datatableRow:view
        Query params: showbrief
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-datatables--datatableId--rows--rowId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/datatables/{datatableId}/rows/{rowId}',
            path_params={'datatableId': datatable_id, 'rowId': row_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_flows_datatable_row(
        self,
        *,
        datatable_id: str,
        row_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Update a row entry

        PUT /api/v2/flows/datatables/{datatableId}/rows/{rowId}
        OAuth Scopes: architect
        Permissions (ANY): architect:datatable:edit, architect:datatableRow:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-datatables--datatableId--rows--rowId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/flows/datatables/{datatableId}/rows/{rowId}',
            path_params={'datatableId': datatable_id, 'rowId': row_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_flows_datatable_row(
        self,
        *,
        datatable_id: str,
        row_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a row entry

        DELETE /api/v2/flows/datatables/{datatableId}/rows/{rowId}
        OAuth Scopes: architect
        Permissions (ANY): architect:datatable:delete, architect:datatableRow:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows-datatables--datatableId--rows--rowId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/flows/datatables/{datatableId}/rows/{rowId}',
            path_params={'datatableId': datatable_id, 'rowId': row_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowDivisionViewEntityListing:
        """Get a pageable list of basic flow information objects filterable by query parameters.

        GET /api/v2/flows/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flow:search
        Query params: type, pageNumber, pageSize, sortBy, sortOrder, id, name, publishVersionId, publishedAfter, publishedBefore, divisionId, includeSchemas
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/divisionviews',
            query=query,
            query_collection_formats={'type': 'multi', 'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_executions(
        self,
        *,
        body: _schemas.FlowExecutionLaunchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowExecutionLaunchResponse:
        """Launch an instance of a flow definition, for flow types that support it such as the 'workflow' type.

        POST /api/v2/flows/executions
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:launch
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-executions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/executions',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_execution(
        self,
        *,
        flow_execution_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowRuntimeExecution:
        """Get a flow execution's details. Flow execution details are available for several days after the flow is started.

        GET /api/v2/flows/executions/{flowExecutionId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowExecution:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-executions--flowExecutionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/executions/{flowExecutionId}',
            path_params={'flowExecutionId': flow_execution_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_export_jobs(
        self,
        *,
        body: _schemas.RegisterArchitectExportJob | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RegisterArchitectExportJobResponse:
        """Register Architect Export Job

        POST /api/v2/flows/export/jobs
        OAuth Scopes: architect
        Permissions (ALL): architect:jobExport:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-export-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/export/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_export_job(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ArchitectExportJobStateResponse:
        """Fetch Architect Export Job Status

        GET /api/v2/flows/export/jobs/{jobId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:jobExport:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-export-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/export/jobs/{jobId}',
            path_params={'jobId': job_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_instances_jobs(
        self,
        *,
        body: _schemas.ExecutionDataRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetFlowExecutionDataJobResult:
        """Start a process (job) that will prepare a list of execution data IDs for download.

        POST /api/v2/flows/instances/jobs
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowInstance:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-instances-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/instances/jobs',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_instances_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetFlowExecutionDataJobResult:
        """Get the status and/or results of an asynchronous flow execution data retrieval job

        GET /api/v2/flows/instances/jobs/{jobId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowInstance:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/instances/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_instances_query(
        self,
        *,
        body: _schemas.CriteriaQuery | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowResultEntityListing:
        """Query the database of existing flow histories to look for particular flow criteria

        POST /api/v2/flows/instances/query
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowInstance:search
        Query params: indexOnly, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-instances-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/instances/query',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_instances_querycapabilities(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowsQueryCriteriaResponse:
        """Retrieve a list of capabilities that the org can use to query for execution data

        GET /api/v2/flows/instances/querycapabilities
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowInstance:search
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-querycapabilities
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/instances/querycapabilities',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_instances_settings_executiondata(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExecutionDataFlowSettingsResponse:
        """Get the execution history enabled setting.

        GET /api/v2/flows/instances/settings/executiondata
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowinstanceexecutiondata:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-settings-executiondata
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/instances/settings/executiondata',
            headers=headers,
            timeout=timeout,
        )

    async def patch_flows_instances_settings_executiondata(
        self,
        *,
        body: _schemas.ExecutionDataSettingsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExecutionDataFlowSettingsResponse:
        """Edit the execution history enabled setting.

        PATCH /api/v2/flows/instances/settings/executiondata
        OAuth Scopes: architect
        Permissions (ANY): architect:flowinstanceexecutiondata:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-flows-instances-settings-executiondata
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/flows/instances/settings/executiondata',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_instances_settings_loglevels(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowSettingsResponseEntityListing:
        """Retrieve a list of LogLevels for the organization.

        GET /api/v2/flows/instances/settings/loglevels
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flow:search, architect:flowLogLevel:view
        Query params: expand, pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-settings-loglevels
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/instances/settings/loglevels',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_instances_settings_loglevels_characteristics(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowLogLevelCharacteristicsDefinitions:
        """Gets the available flow log level characteristics for this organization.

        GET /api/v2/flows/instances/settings/loglevels/characteristics
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowLogLevel:view, architect:flowLogLevelDefault:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-settings-loglevels-characteristics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/instances/settings/loglevels/characteristics',
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_instances_settings_loglevels_default(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowSettingsResponse:
        """Returns the flow default log level.

        GET /api/v2/flows/instances/settings/loglevels/default
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowLogLevelDefault:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances-settings-loglevels-default
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/instances/settings/loglevels/default',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_flows_instances_settings_loglevels_default(
        self,
        *,
        body: _schemas.FlowLogLevelRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowSettingsResponse:
        """Edit the flow default log level.

        PUT /api/v2/flows/instances/settings/loglevels/default
        OAuth Scopes: architect
        Permissions (ANY): architect:flowLogLevelDefault:edit
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-instances-settings-loglevels-default
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/flows/instances/settings/loglevels/default',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_flows_instances_settings_loglevels_default(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Resets the org log level to default, base

        DELETE /api/v2/flows/instances/settings/loglevels/default
        OAuth Scopes: architect
        Permissions (ANY): architect:flowLogLevelDefault:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows-instances-settings-loglevels-default
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/flows/instances/settings/loglevels/default',
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_instance(
        self,
        *,
        instance_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetFlowExecutionDataJobResult:
        """Start a process (job) to prepare a download of a singular flow execution data instance by Id

        GET /api/v2/flows/instances/{instanceId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flowInstance:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-instances--instanceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/instances/{instanceId}',
            path_params={'instanceId': instance_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_jobs(
        self,
        *,
        body: _schemas.RegisterArchitectJobRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RegisterArchitectJobResponse:
        """Register Architect Job. Returns a URL where a file, such as an Architect flow YAML file, can be PUT which will then initiate the job.

        POST /api/v2/flows/jobs
        OAuth Scopes: architect
        Permissions (ALL): architect:job:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_job(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ArchitectJobStateResponse:
        """Fetch Architect Job Status

        GET /api/v2/flows/jobs/{jobId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:job:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/jobs/{jobId}',
            path_params={'jobId': job_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_lookup(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowEntityListing:
        """Look up flows by ID

        GET /api/v2/flows/lookup
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: id, pageNumber, pageSize, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-lookup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/lookup',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_milestones(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowMilestoneListing:
        """Get a pageable list of flow milestones, filtered by query parameters

        GET /api/v2/flows/milestones
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowMilestone:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, description, nameOrDescription, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-milestones
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/milestones',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_milestones(
        self,
        *,
        body: _schemas.FlowMilestone | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowMilestone:
        """Create a flow milestone

        POST /api/v2/flows/milestones
        OAuth Scopes: architect
        Permissions (ALL): architect:flowMilestone:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-milestones
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/milestones',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_milestones_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowMilestoneDivisionViewEntityListing:
        """Get a pageable list of basic flow milestone information objects filterable by query parameters.

        GET /api/v2/flows/milestones/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowMilestone:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-milestones-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/milestones/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_milestone(
        self,
        *,
        milestone_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowMilestone:
        """Get a flow milestone

        GET /api/v2/flows/milestones/{milestoneId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowMilestone:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-milestones--milestoneId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/milestones/{milestoneId}',
            path_params={'milestoneId': milestone_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_flows_milestone(
        self,
        *,
        milestone_id: str,
        body: _schemas.FlowMilestone | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowMilestone:
        """Updates a flow milestone

        PUT /api/v2/flows/milestones/{milestoneId}
        OAuth Scopes: architect
        Permissions (ALL): architect:flowMilestone:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-milestones--milestoneId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/flows/milestones/{milestoneId}',
            path_params={'milestoneId': milestone_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_flows_milestone(
        self,
        *,
        milestone_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete a flow milestone.

        DELETE /api/v2/flows/milestones/{milestoneId}
        OAuth Scopes: architect
        Permissions (ALL): architect:flowMilestone:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows-milestones--milestoneId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/flows/milestones/{milestoneId}',
            path_params={'milestoneId': milestone_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_outcomes(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowOutcomeListing:
        """Get a pageable list of flow outcomes, filtered by query parameters

        GET /api/v2/flows/outcomes
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowOutcome:view
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, description, nameOrDescription, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-outcomes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/outcomes',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_outcomes(
        self,
        *,
        body: _schemas.FlowOutcome | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowOutcome:
        """Create a flow outcome

        POST /api/v2/flows/outcomes
        OAuth Scopes: architect
        Permissions (ALL): architect:flowOutcome:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-outcomes
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/outcomes',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_outcomes_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowOutcomeDivisionViewEntityListing:
        """Get a pageable list of basic flow outcome information objects filterable by query parameters.

        GET /api/v2/flows/outcomes/divisionviews
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowOutcome:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-outcomes-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/outcomes/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_outcome(
        self,
        *,
        flow_outcome_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowOutcome:
        """Get a flow outcome

        GET /api/v2/flows/outcomes/{flowOutcomeId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowOutcome:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-outcomes--flowOutcomeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/outcomes/{flowOutcomeId}',
            path_params={'flowOutcomeId': flow_outcome_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_flows_outcome(
        self,
        *,
        flow_outcome_id: str,
        body: _schemas.FlowOutcome | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Updates a flow outcome

        PUT /api/v2/flows/outcomes/{flowOutcomeId}
        OAuth Scopes: architect
        Permissions (ALL): architect:flowOutcome:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows-outcomes--flowOutcomeId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/flows/outcomes/{flowOutcomeId}',
            path_params={'flowOutcomeId': flow_outcome_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_flows_validate_jobs(
        self,
        *,
        body: _schemas.RegisterArchitectValidateJob | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RegisterArchitectValidateJobResponse:
        """Register Architect Validate Job

        POST /api/v2/flows/validate/jobs
        OAuth Scopes: architect
        Permissions (ALL): architect:jobValidate:create
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows-validate-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/validate/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flows_validate_job(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ArchitectValidateJobStateResponse:
        """Fetch Architect Validate Job Status

        GET /api/v2/flows/validate/jobs/{jobId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:jobValidate:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows-validate-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/validate/jobs/{jobId}',
            path_params={'jobId': job_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_flow(
        self,
        *,
        flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Get flow

        GET /api/v2/flows/{flowId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: deleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}',
            path_params={'flowId': flow_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_flow(
        self,
        *,
        flow_id: str,
        body: _schemas.Flow | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Flow:
        """Update flow

        PUT /api/v2/flows/{flowId}
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows--flowId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/flows/{flowId}',
            path_params={'flowId': flow_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_flow(
        self,
        *,
        flow_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete flow

        DELETE /api/v2/flows/{flowId}
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows--flowId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/flows/{flowId}',
            path_params={'flowId': flow_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_flow_history(
        self,
        *,
        flow_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Operation:
        """Generate flow history

        POST /api/v2/flows/{flowId}/history
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows--flowId--history
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/{flowId}/history',
            path_params={'flowId': flow_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_flow_history_history_id(
        self,
        *,
        flow_id: str,
        history_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.HistoryListing:
        """Get generated flow history

        GET /api/v2/flows/{flowId}/history/{historyId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: pageNumber, pageSize, sortOrder, sortBy, action
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--history--historyId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/history/{historyId}',
            path_params={'flowId': flow_id, 'historyId': history_id},
            query=query,
            query_collection_formats={'action': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_flow_instances_settings_loglevels(
        self,
        *,
        flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowSettingsResponse:
        """Retrieves the log level for a flow by flow id.

        GET /api/v2/flows/{flowId}/instances/settings/loglevels
        OAuth Scopes: architect, architect:readonly
        Permissions (ALL): architect:flowLogLevel:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--instances-settings-loglevels
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/instances/settings/loglevels',
            path_params={'flowId': flow_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_flow_instances_settings_loglevels(
        self,
        *,
        flow_id: str,
        body: _schemas.FlowLogLevelRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowSettingsResponse:
        """Set the logLevel for a particular flow id

        POST /api/v2/flows/{flowId}/instances/settings/loglevels
        OAuth Scopes: architect
        Permissions (ALL): architect:flowLogLevel:add
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows--flowId--instances-settings-loglevels
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/{flowId}/instances/settings/loglevels',
            path_params={'flowId': flow_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_flow_instances_settings_loglevels(
        self,
        *,
        flow_id: str,
        body: _schemas.FlowLogLevelRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowSettingsResponse:
        """Edit the logLevel for a particular flow id

        PUT /api/v2/flows/{flowId}/instances/settings/loglevels
        OAuth Scopes: architect
        Permissions (ALL): architect:flowLogLevel:edit
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-flows--flowId--instances-settings-loglevels
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/flows/{flowId}/instances/settings/loglevels',
            path_params={'flowId': flow_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_flow_instances_settings_loglevels(
        self,
        *,
        flow_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a log level for a flow by flow id.

        DELETE /api/v2/flows/{flowId}/instances/settings/loglevels
        OAuth Scopes: architect
        Permissions (ALL): architect:flowLogLevel:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-flows--flowId--instances-settings-loglevels
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/flows/{flowId}/instances/settings/loglevels',
            path_params={'flowId': flow_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_flow_latestconfiguration(
        self,
        *,
        flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, _t.Any]:
        """Get the latest configuration for flow

        GET /api/v2/flows/{flowId}/latestconfiguration
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: deleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--latestconfiguration
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/latestconfiguration',
            path_params={'flowId': flow_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_flow_versions(
        self,
        *,
        flow_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowVersionEntityListing:
        """Get flow version list

        GET /api/v2/flows/{flowId}/versions
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: pageNumber, pageSize, deleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/versions',
            path_params={'flowId': flow_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_flow_versions(
        self,
        *,
        flow_id: str,
        body: dict[str, dict[str, _t.Any]] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowVersion:
        """Create flow version

        POST /api/v2/flows/{flowId}/versions
        OAuth Scopes: architect
        Permissions (ANY): architect:flow:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-flows--flowId--versions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/flows/{flowId}/versions',
            path_params={'flowId': flow_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_flow_version(
        self,
        *,
        flow_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowVersion:
        """Get flow version

        GET /api/v2/flows/{flowId}/versions/{versionId}
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: deleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/versions/{versionId}',
            path_params={'flowId': flow_id, 'versionId': version_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_flow_version_configuration(
        self,
        *,
        flow_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, _t.Any]:
        """Get flow version configuration

        GET /api/v2/flows/{flowId}/versions/{versionId}/configuration
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: deleted
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId--configuration
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/versions/{versionId}/configuration',
            path_params={'flowId': flow_id, 'versionId': version_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_flow_version_health(
        self,
        *,
        flow_id: str,
        version_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowHealth:
        """Get overall health scores for all intents present in the NLU domain version associated with the bot flow version.

        GET /api/v2/flows/{flowId}/versions/{versionId}/health
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId--health
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/versions/{versionId}/health',
            path_params={'flowId': flow_id, 'versionId': version_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_flow_version_intent_health(
        self,
        *,
        flow_id: str,
        version_id: str,
        intent_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowHealthIntent:
        """Get health scores and other health metrics for a specific intent. This includes the health metrics for each utterance in an intent.

        GET /api/v2/flows/{flowId}/versions/{versionId}/intents/{intentId}/health
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId--intents--intentId--health
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/versions/{versionId}/intents/{intentId}/health',
            path_params={'flowId': flow_id, 'versionId': version_id, 'intentId': intent_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_flow_version_intent_utterance_health(
        self,
        *,
        flow_id: str,
        version_id: str,
        intent_id: str,
        utterance_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowHealthUtterance:
        """Get health metrics associated with a specific utterance of an intent.

        GET /api/v2/flows/{flowId}/versions/{versionId}/intents/{intentId}/utterances/{utteranceId}/health
        OAuth Scopes: architect, architect:readonly
        Permissions (ANY): architect:flow:view
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-flows--flowId--versions--versionId--intents--intentId--utterances--utteranceId--health
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/flows/{flowId}/versions/{versionId}/intents/{intentId}/utterances/{utteranceId}/health',
            path_params={'flowId': flow_id, 'versionId': version_id, 'intentId': intent_id, 'utteranceId': utterance_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['ArchitectApi', 'AsyncArchitectApi']
