"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: External Contacts (external-contacts) — 145 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class ExternalContactsApi:
    """Synchronous External Contacts API (145 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_externalcontacts_bulk_contacts(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchContactsResponse:
        """Bulk fetch contacts

        POST /api/v2/externalcontacts/bulk/contacts
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_contacts_add(
        self,
        *,
        body: _schemas.BulkContactsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkContactsResponse:
        """Bulk add contacts

        POST /api/v2/externalcontacts/bulk/contacts/add
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-add
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_contacts_divisionviews(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchContactsResponse:
        """Bulk fetch contacts across divisions

        POST /api/v2/externalcontacts/bulk/contacts/divisionviews
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-divisionviews
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts/divisionviews',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_contacts_enrich(
        self,
        *,
        body: _schemas.BulkContactsEnrichRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkContactsEnrichResponse:
        """Bulk Enrich Contacts - Run up to 10 Enrich operations per request

        POST /api/v2/externalcontacts/bulk/contacts/enrich
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:enrich
        Query params: dryRun
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-enrich
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts/enrich',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_contacts_remove(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkDeleteResponse:
        """Bulk remove contacts

        POST /api/v2/externalcontacts/bulk/contacts/remove
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_contacts_unresolved(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchContactsResponse:
        """Bulk fetch unresolved ancestor contacts

        POST /api/v2/externalcontacts/bulk/contacts/unresolved
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-unresolved
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts/unresolved',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_contacts_update(
        self,
        *,
        body: _schemas.BulkContactsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkContactsResponse:
        """Bulk update contacts

        POST /api/v2/externalcontacts/bulk/contacts/update
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_notes(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchNotesResponse:
        """Bulk fetch notes

        POST /api/v2/externalcontacts/bulk/notes
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:view, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-notes
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/notes',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_notes_add(
        self,
        *,
        body: _schemas.BulkNotesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkNotesResponse:
        """Bulk add notes

        POST /api/v2/externalcontacts/bulk/notes/add
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:add, externalContacts:externalOrganization:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-notes-add
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/notes/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_notes_remove(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkDeleteResponse:
        """Bulk remove notes

        POST /api/v2/externalcontacts/bulk/notes/remove
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:delete, externalContacts:externalOrganization:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-notes-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/notes/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_notes_update(
        self,
        *,
        body: _schemas.BulkNotesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkNotesResponse:
        """Bulk update notes

        POST /api/v2/externalcontacts/bulk/notes/update
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:edit, externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-notes-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/notes/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_organizations(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchOrganizationsResponse:
        """Bulk fetch organizations

        POST /api/v2/externalcontacts/bulk/organizations
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/organizations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_organizations_add(
        self,
        *,
        body: _schemas.BulkOrganizationsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkOrganizationsResponse:
        """Bulk add organizations

        POST /api/v2/externalcontacts/bulk/organizations/add
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-add
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/organizations/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_organizations_divisionviews(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchOrganizationsResponse:
        """Bulk fetch organizations across divisions

        POST /api/v2/externalcontacts/bulk/organizations/divisionviews
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-divisionviews
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/organizations/divisionviews',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_organizations_enrich(
        self,
        *,
        body: _schemas.BulkOrganizationsEnrichRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkOrganizationsEnrichResponse:
        """Bulk enrich external organizations - Run up to 10 Enrich operations per request

        POST /api/v2/externalcontacts/bulk/organizations/enrich
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:enrich
        Query params: dryRun
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-enrich
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/organizations/enrich',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_organizations_remove(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkDeleteResponse:
        """Bulk remove organizations

        POST /api/v2/externalcontacts/bulk/organizations/remove
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/organizations/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_organizations_update(
        self,
        *,
        body: _schemas.BulkOrganizationsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkOrganizationsResponse:
        """Bulk update organizations

        POST /api/v2/externalcontacts/bulk/organizations/update
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/organizations/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_relationships(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchRelationshipsResponse:
        """Bulk fetch relationships

        POST /api/v2/externalcontacts/bulk/relationships
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:view, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-relationships
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/relationships',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_relationships_add(
        self,
        *,
        body: _schemas.BulkRelationshipsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkRelationshipsResponse:
        """Bulk add relationships

        POST /api/v2/externalcontacts/bulk/relationships/add
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:add, externalContacts:externalOrganization:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-relationships-add
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/relationships/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_relationships_remove(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkDeleteResponse:
        """Bulk remove relationships

        POST /api/v2/externalcontacts/bulk/relationships/remove
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:delete, externalContacts:externalOrganization:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-relationships-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/relationships/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_bulk_relationships_update(
        self,
        *,
        body: _schemas.BulkRelationshipsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkRelationshipsResponse:
        """Bulk update relationships

        POST /api/v2/externalcontacts/bulk/relationships/update
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:edit, externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-relationships-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/relationships/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contacts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListing:
        """Search for external contacts

        GET /api/v2/externalcontacts/contacts
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: pageSize, pageNumber, q, sortOrder, expand, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts',
            query=query,
            query_collection_formats={'expand': 'multi', 'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_contacts(
        self,
        *,
        body: _schemas.ExternalContact | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Create an external contact

        POST /api/v2/externalcontacts/contacts
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:add, relate:contact:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_contacts_enrich(
        self,
        *,
        body: _schemas.ContactEnrichRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Modify or create an External Contact, with powerful behaviors for finding and combining data with pre-existing Contacts.

        POST /api/v2/externalcontacts/contacts/enrich
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:enrich
        Query params: dryRun
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-enrich
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/enrich',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contacts_exports(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsExportListing:
        """List contact exports for organization

        GET /api/v2/externalcontacts/contacts/exports
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:view, externalContacts:export:view
        Query params: divisionIds, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-exports
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/exports',
            query=query,
            query_collection_formats={'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_contacts_exports(
        self,
        *,
        body: _schemas.ContactsExport | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsExport:
        """Create bulk export

        POST /api/v2/externalcontacts/contacts/exports
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:view, externalContacts:export:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-exports
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/exports',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contacts_export(
        self,
        *,
        export_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsExport:
        """Get export for exportId

        GET /api/v2/externalcontacts/contacts/exports/{exportId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:view, externalContacts:export:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-exports--exportId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/exports/{exportId}',
            path_params={'exportId': export_id},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_contacts_merge(
        self,
        *,
        body: _schemas.MergeContactsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Merge up to 25 contacts into a new contact record

        POST /api/v2/externalcontacts/contacts/merge
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:identity:merge
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-merge
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/merge',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contacts_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get a list of schemas.

        GET /api/v2/externalcontacts/contacts/schemas
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas',
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_contacts_schemas(
        self,
        *,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Create a schema

        POST /api/v2/externalcontacts/contacts/schemas
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customFields:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-schemas
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contacts_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the core types from which all schemas are built.

        GET /api/v2/externalcontacts/contacts/schemas/coretypes
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas-coretypes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contacts_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get a specific named core type.

        GET /api/v2/externalcontacts/contacts/schemas/coretypes/{coreTypeName}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas-coretypes--coreTypeName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contacts_schemas_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/externalcontacts/contacts/schemas/limits
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas-limits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas/limits',
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contacts_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a schema

        GET /api/v2/externalcontacts/contacts/schemas/{schemaId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas--schemaId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_contacts_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Update a schema

        PUT /api/v2/externalcontacts/contacts/schemas/{schemaId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customFields:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-contacts-schemas--schemaId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/contacts/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_externalcontacts_contacts_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schema

        DELETE /api/v2/externalcontacts/contacts/schemas/{schemaId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customFields:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-contacts-schemas--schemaId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/contacts/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contacts_schema_versions(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get all versions of an external contact's schema

        GET /api/v2/externalcontacts/contacts/schemas/{schemaId}/versions
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas--schemaId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contacts_schema_version(
        self,
        *,
        schema_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a specific version of a schema

        GET /api/v2/externalcontacts/contacts/schemas/{schemaId}/versions/{versionId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas--schemaId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas/{schemaId}/versions/{versionId}',
            path_params={'schemaId': schema_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_contacts_search(
        self,
        *,
        body: _schemas.ContactSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListing:
        """Search for external contacts

        POST /api/v2/externalcontacts/contacts/search
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contact(
        self,
        *,
        contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Fetch an external contact

        GET /api/v2/externalcontacts/contacts/{contactId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}',
            path_params={'contactId': contact_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_contact(
        self,
        *,
        contact_id: str,
        body: _schemas.ExternalContact | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Update an external contact

        PUT /api/v2/externalcontacts/contacts/{contactId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit, relate:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-contacts--contactId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/contacts/{contactId}',
            path_params={'contactId': contact_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_externalcontacts_contact(
        self,
        *,
        contact_id: str,
        body: _schemas.ExternalContactsPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Update specific fields of an external contact

        PATCH /api/v2/externalcontacts/contacts/{contactId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-contacts--contactId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/contacts/{contactId}',
            path_params={'contactId': contact_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_externalcontacts_contact(
        self,
        *,
        contact_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete an external contact

        DELETE /api/v2/externalcontacts/contacts/{contactId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:delete, relate:contact:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-contacts--contactId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/contacts/{contactId}',
            path_params={'contactId': contact_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contact_identifiers(
        self,
        *,
        contact_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactIdentifierListing:
        """List the identifiers for a contact

        GET /api/v2/externalcontacts/contacts/{contactId}/identifiers
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--identifiers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}/identifiers',
            path_params={'contactId': contact_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_externalcontacts_contact_identifiers(
        self,
        *,
        contact_id: str,
        body: _schemas.IdentifierClaimRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactIdentifier:
        """Claim or release identifiers for a contact

        PATCH /api/v2/externalcontacts/contacts/{contactId}/identifiers
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-contacts--contactId--identifiers
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/contacts/{contactId}/identifiers',
            path_params={'contactId': contact_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contact_journey_segments(
        self,
        *,
        contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SegmentAssignmentListing:
        """Retrieve segment assignments by external contact ID.

        GET /api/v2/externalcontacts/contacts/{contactId}/journey/segments
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:segmentAssignment:view
        Query params: includeMerged, limit, expand, segmentIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--journey-segments
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}/journey/segments',
            path_params={'contactId': contact_id},
            query=query,
            query_collection_formats={'expand': 'multi', 'segmentIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_contact_journey_segments(
        self,
        *,
        contact_id: str,
        body: _schemas.UpdateSegmentAssignmentRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdateSegmentAssignmentResponse:
        """Assign/Unassign up to 10 segments to/from an external contact or, if a segment is already assigned, update the expiry date of the segment assignment. Any unprocessed segment assignments are returned in the body for the client to retry, in the event of a partial success.

        POST /api/v2/externalcontacts/contacts/{contactId}/journey/segments
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:segmentAssignment:add, externalContacts:segmentAssignment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts--contactId--journey-segments
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/{contactId}/journey/segments',
            path_params={'contactId': contact_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contact_journey_sessions(
        self,
        *,
        contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SessionListing:
        """Retrieve all sessions for a given external contact.

        GET /api/v2/externalcontacts/contacts/{contactId}/journey/sessions
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:session:view
        Query params: pageSize, after, includeMerged
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--journey-sessions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}/journey/sessions',
            path_params={'contactId': contact_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contact_notes(
        self,
        *,
        contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NoteListing:
        """List notes for an external contact

        GET /api/v2/externalcontacts/contacts/{contactId}/notes
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: pageSize, pageNumber, sortOrder, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--notes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}/notes',
            path_params={'contactId': contact_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_contact_notes(
        self,
        *,
        contact_id: str,
        body: _schemas.Note | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Create a note for an external contact

        POST /api/v2/externalcontacts/contacts/{contactId}/notes
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit, relate:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts--contactId--notes
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/{contactId}/notes',
            path_params={'contactId': contact_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contact_note(
        self,
        *,
        contact_id: str,
        note_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Fetch a note for an external contact

        GET /api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--notes--noteId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}',
            path_params={'contactId': contact_id, 'noteId': note_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_contact_note(
        self,
        *,
        contact_id: str,
        note_id: str,
        body: _schemas.Note | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Update a note for an external contact

        PUT /api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit, relate:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-contacts--contactId--notes--noteId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}',
            path_params={'contactId': contact_id, 'noteId': note_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_externalcontacts_contact_note(
        self,
        *,
        contact_id: str,
        note_id: str,
        body: _schemas.ExternalContactsPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Update a Contact Note

        PATCH /api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-contacts--contactId--notes--noteId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}',
            path_params={'contactId': contact_id, 'noteId': note_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_externalcontacts_contact_note(
        self,
        *,
        contact_id: str,
        note_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete a note for an external contact

        DELETE /api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit, relate:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-contacts--contactId--notes--noteId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}',
            path_params={'contactId': contact_id, 'noteId': note_id},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_contact_promotion(
        self,
        *,
        contact_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Promote an observed contact (ephemeral or identified) to a curated contact

        POST /api/v2/externalcontacts/contacts/{contactId}/promotion
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:identity:promote
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts--contactId--promotion
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/{contactId}/promotion',
            path_params={'contactId': contact_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_contact_unresolved(
        self,
        *,
        contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Fetch an unresolved external contact

        GET /api/v2/externalcontacts/contacts/{contactId}/unresolved
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--unresolved
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}/unresolved',
            path_params={'contactId': contact_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_conversation(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationAssociation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Associate/disassociate an external contact with a conversation

        PUT /api/v2/externalcontacts/conversations/{conversationId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:conversation:associate, relate:conversation:associate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-conversations--conversationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/conversations/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_externalsources(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorExternalSourceListing:
        """Fetch a list of External Sources

        GET /api/v2/externalcontacts/externalsources
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, externalContacts:externalOrganization:view, externalContacts:externalSource:view
        Query params: cursor, limit, name, active
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-externalsources
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/externalsources',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_externalsources(
        self,
        *,
        body: _schemas.ExternalSource | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalSource:
        """Create an External Source

        POST /api/v2/externalcontacts/externalsources
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalSource:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-externalsources
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/externalsources',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_externalsource(
        self,
        *,
        external_source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalSource:
        """Fetch an External Source

        GET /api/v2/externalcontacts/externalsources/{externalSourceId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, externalContacts:externalOrganization:view, externalContacts:externalSource:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-externalsources--externalSourceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/externalsources/{externalSourceId}',
            path_params={'externalSourceId': external_source_id},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_externalsource(
        self,
        *,
        external_source_id: str,
        body: _schemas.ExternalSource | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalSource:
        """Update an External Source

        PUT /api/v2/externalcontacts/externalsources/{externalSourceId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalSource:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-externalsources--externalSourceId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/externalsources/{externalSourceId}',
            path_params={'externalSourceId': external_source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_externalcontacts_externalsource(
        self,
        *,
        external_source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete an External Source. WARNING: Any records that reference this External Source will not be automatically cleaned up. Those records will still be editable, but their External IDs may not be fully viewable.

        DELETE /api/v2/externalcontacts/externalsources/{externalSourceId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalSource:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-externalsources--externalSourceId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/externalsources/{externalSourceId}',
            path_params={'externalSourceId': external_source_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_graphs_clusterscans(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClusterScanList:
        """Returns a list of cluster scans

        GET /api/v2/externalcontacts/graphs/clusterscans
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:graphClusterScan:view
        Query params: limit, cursor, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_graphs_clusterscans_latest(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LatestClusterScan:
        """Returns the latest cluster scan

        GET /api/v2/externalcontacts/graphs/clusterscans/latest
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans-latest
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans/latest',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_graphs_clusterscans_latest_statistics(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClusterScanStatistics:
        """Returns the statistics about the latest cluster scan

        GET /api/v2/externalcontacts/graphs/clusterscans/latest/statistics
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans-latest-statistics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans/latest/statistics',
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_graphs_clusterscan(
        self,
        *,
        scan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClusterScan:
        """Returns a single cluster scan

        GET /api/v2/externalcontacts/graphs/clusterscans/{scanId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:graphClusterScan:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans--scanId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans/{scanId}',
            path_params={'scanId': scan_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_graphs_clusterscan_clusters(
        self,
        *,
        scan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClusterList:
        """Returns a list of clusters found by a scan

        GET /api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:graphCluster:view
        Query params: limit, cursor, divisionIds, mergeInfo.status
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans--scanId--clusters
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters',
            path_params={'scanId': scan_id},
            query=query,
            query_collection_formats={'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_graphs_clusterscan_cluster(
        self,
        *,
        scan_id: str,
        cluster_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Cluster:
        """Returns a single cluster found by a scan

        GET /api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters/{clusterId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:graphCluster:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans--scanId--clusters--clusterId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters/{clusterId}',
            path_params={'scanId': scan_id, 'clusterId': cluster_id},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_graphs_clusterscan_cluster_merge(
        self,
        *,
        scan_id: str,
        cluster_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Cluster:
        """Merge a single cluster found by a scan

        PUT /api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters/{clusterId}/merge
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:graphCluster:merge
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-graphs-clusterscans--scanId--clusters--clusterId--merge
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters/{clusterId}/merge',
            path_params={'scanId': scan_id, 'clusterId': cluster_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_graphs_clusterscan_statistics(
        self,
        *,
        scan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClusterScanStatistics:
        """Returns the statistics about a single cluster scan

        GET /api/v2/externalcontacts/graphs/clusterscans/{scanId}/statistics
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:graphClusterScan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans--scanId--statistics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans/{scanId}/statistics',
            path_params={'scanId': scan_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_graphs_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GraphSettings:
        """Returns the org-wide settings for ExternalContact graph operations

        GET /api/v2/externalcontacts/graphs/settings
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:graphSettingsGlobal:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_graphs_settings(
        self,
        *,
        body: _schemas.GraphSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GraphSettings:
        """Updates the org-wide settings for ExternalContact graph operations

        PUT /api/v2/externalcontacts/graphs/settings
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:graphSettingsGlobal:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-graphs-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/graphs/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_identifierlookup(
        self,
        *,
        body: _schemas.ContactIdentifier | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Fetch a contact using an identifier type and value.

        POST /api/v2/externalcontacts/identifierlookup
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: expand
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-identifierlookup
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/identifierlookup',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_identifierlookup_contacts(
        self,
        *,
        body: _schemas.ContactIdentifier | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Fetch a contact using an identifier type and value.

        POST /api/v2/externalcontacts/identifierlookup/contacts
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-identifierlookup-contacts
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/identifierlookup/contacts',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_identifierlookup_organizations(
        self,
        *,
        body: _schemas.ExternalOrganizationIdentifier | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganization:
        """Fetch an external organization using an identifier type and value.

        POST /api/v2/externalcontacts/identifierlookup/organizations
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-identifierlookup-organizations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/identifierlookup/organizations',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_import_csv_jobs(
        self,
        *,
        body: _schemas.CsvJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvJobResponse:
        """Create CSV import job

        POST /api/v2/externalcontacts/import/csv/jobs
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importCsvJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-csv-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/import/csv/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_import_csv_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Listing:
        """Retrieve all settings for organization filtered by externalSettingsId if provided

        GET /api/v2/externalcontacts/import/csv/settings
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importCsvSettings:view
        Query params: after, pageSize, externalSettingsId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-csv-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/csv/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_import_csv_settings(
        self,
        *,
        body: _schemas.CsvSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvSettings:
        """Create settings for CSV import

        POST /api/v2/externalcontacts/import/csv/settings
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importCsvSettings:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-csv-settings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/import/csv/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_import_csv_setting(
        self,
        *,
        settings_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvSettings:
        """Get settings for CSV import

        GET /api/v2/externalcontacts/import/csv/settings/{settingsId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importCsvSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-csv-settings--settingsId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/csv/settings/{settingsId}',
            path_params={'settingsId': settings_id},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_import_csv_setting(
        self,
        *,
        settings_id: str,
        body: _schemas.CsvSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvSettings:
        """Update settings for CSV import

        PUT /api/v2/externalcontacts/import/csv/settings/{settingsId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importCsvSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-import-csv-settings--settingsId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/import/csv/settings/{settingsId}',
            path_params={'settingsId': settings_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_externalcontacts_import_csv_setting(
        self,
        *,
        settings_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete settings for CSV import

        DELETE /api/v2/externalcontacts/import/csv/settings/{settingsId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importCsvSettings:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-import-csv-settings--settingsId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/import/csv/settings/{settingsId}',
            path_params={'settingsId': settings_id},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_import_csv_uploads(
        self,
        *,
        body: _schemas.CsvUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvUploadResponse:
        """Get url for CSV upload

        POST /api/v2/externalcontacts/import/csv/uploads
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importCsvUpload:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-csv-uploads
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/import/csv/uploads',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_import_csv_upload_details(
        self,
        *,
        upload_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvUploadDetailsResponse:
        """Get details for CSV upload

        GET /api/v2/externalcontacts/import/csv/uploads/{uploadId}/details
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importCsvUpload:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-csv-uploads--uploadId--details
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/csv/uploads/{uploadId}/details',
            path_params={'uploadId': upload_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_import_csv_upload_preview(
        self,
        *,
        upload_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvUploadPreviewResponse:
        """Get preview for CSV upload

        GET /api/v2/externalcontacts/import/csv/uploads/{uploadId}/preview
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importCsvUpload:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-csv-uploads--uploadId--preview
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/csv/uploads/{uploadId}/preview',
            path_params={'uploadId': upload_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_import_jobs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportJobEntityListing:
        """List jobs for organization

        GET /api/v2/externalcontacts/import/jobs
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importJob:viewAll
        Query params: expand, after, pageSize, sortOrder, jobStatus
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/jobs',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_import_jobs(
        self,
        *,
        body: _schemas.ContactImportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportJobResponse:
        """Create a new job

        POST /api/v2/externalcontacts/import/jobs
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/import/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_import_job(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportJobResponse:
        """Get job based on id

        GET /api/v2/externalcontacts/import/jobs/{jobId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importJob:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/jobs/{jobId}',
            path_params={'jobId': job_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_import_job(
        self,
        *,
        job_id: str,
        body: _schemas.ContactImportJobStatusUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportJobStatusUpdateResponse:
        """Update Job's workflow status

        PUT /api/v2/externalcontacts/import/jobs/{jobId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-import-jobs--jobId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/import/jobs/{jobId}',
            path_params={'jobId': job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_import_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportSettingsEntityListing:
        """List settings for organization

        GET /api/v2/externalcontacts/import/settings
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importSettings:viewAll
        Query params: after, pageSize, sortOrder, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_import_settings(
        self,
        *,
        body: _schemas.ContactImportSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportSettings:
        """Create a new settings

        POST /api/v2/externalcontacts/import/settings
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importSettings:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-settings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/import/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_import_setting(
        self,
        *,
        settings_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportSettings:
        """Get setting based on id

        GET /api/v2/externalcontacts/import/settings/{settingsId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-settings--settingsId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/settings/{settingsId}',
            path_params={'settingsId': settings_id},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_import_setting(
        self,
        *,
        settings_id: str,
        body: _schemas.ContactImportSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportSettings:
        """Update settings

        PUT /api/v2/externalcontacts/import/settings/{settingsId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-import-settings--settingsId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/import/settings/{settingsId}',
            path_params={'settingsId': settings_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_externalcontacts_import_setting(
        self,
        *,
        settings_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Settings

        DELETE /api/v2/externalcontacts/import/settings/{settingsId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importSettings:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-import-settings--settingsId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/import/settings/{settingsId}',
            path_params={'settingsId': settings_id},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_merge_contacts(
        self,
        *,
        body: _schemas.MergeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Merge two contacts into a new contact record

        POST /api/v2/externalcontacts/merge/contacts
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:identity:merge
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-merge-contacts
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/merge/contacts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_notes_exports(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NotesExportListing:
        """List note exports for organization

        GET /api/v2/externalcontacts/notes/exports
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:view, externalContacts:export:view, externalContacts:externalOrganization:view
        Query params: divisionIds, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-notes-exports
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/notes/exports',
            query=query,
            query_collection_formats={'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_notes_exports(
        self,
        *,
        body: _schemas.NotesExport | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NotesExport:
        """Create notes export

        POST /api/v2/externalcontacts/notes/exports
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:view, externalContacts:export:add, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-notes-exports
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/notes/exports',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_notes_export(
        self,
        *,
        export_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NotesExport:
        """Get notes export for exportId

        GET /api/v2/externalcontacts/notes/exports/{exportId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:view, externalContacts:export:view, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-notes-exports--exportId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/notes/exports/{exportId}',
            path_params={'exportId': export_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organizations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganizationListing:
        """Search for external organizations

        GET /api/v2/externalcontacts/organizations
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: pageSize, pageNumber, q, trustorId, sortOrder, expand, includeTrustors, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations',
            query=query,
            query_collection_formats={'trustorId': 'multi', 'expand': 'multi', 'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_organizations(
        self,
        *,
        body: _schemas.ExternalOrganization | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganization:
        """Create an external organization

        POST /api/v2/externalcontacts/organizations
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:add, relate:externalOrganization:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/organizations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_organizations_enrich(
        self,
        *,
        body: _schemas.ExternalOrganizationEnrichRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganization:
        """Modify or create an External Org, with powerful behaviors for finding and combining data with pre-existing External Orgs.

        POST /api/v2/externalcontacts/organizations/enrich
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:enrich
        Query params: dryRun
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations-enrich
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/organizations/enrich',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organizations_exports(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationsExportListing:
        """List organization exports for organization

        GET /api/v2/externalcontacts/organizations/exports
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:export:view, externalContacts:externalOrganization:view
        Query params: divisionIds, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-exports
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/exports',
            query=query,
            query_collection_formats={'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_organizations_exports(
        self,
        *,
        body: _schemas.OrganizationsExport | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationsExport:
        """Create organizations export

        POST /api/v2/externalcontacts/organizations/exports
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:export:add, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations-exports
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/organizations/exports',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organizations_export(
        self,
        *,
        export_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationsExport:
        """Get organizations export for exportId

        GET /api/v2/externalcontacts/organizations/exports/{exportId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:export:view, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-exports--exportId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/exports/{exportId}',
            path_params={'exportId': export_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organizations_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get a list of schemas.

        GET /api/v2/externalcontacts/organizations/schemas
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas',
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_organizations_schemas(
        self,
        *,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Create a schema

        POST /api/v2/externalcontacts/organizations/schemas
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customFields:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations-schemas
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/organizations/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organizations_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the core types from which all schemas are built.

        GET /api/v2/externalcontacts/organizations/schemas/coretypes
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas-coretypes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organizations_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get a specific named core type.

        GET /api/v2/externalcontacts/organizations/schemas/coretypes/{coreTypeName}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas-coretypes--coreTypeName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organizations_schemas_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/externalcontacts/organizations/schemas/limits
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas-limits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas/limits',
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organizations_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a schema

        GET /api/v2/externalcontacts/organizations/schemas/{schemaId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas--schemaId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_organizations_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Update a schema

        PUT /api/v2/externalcontacts/organizations/schemas/{schemaId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customFields:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-organizations-schemas--schemaId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/organizations/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organizations_schema_versions(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get all versions of an external organization's schema

        GET /api/v2/externalcontacts/organizations/schemas/{schemaId}/versions
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas--schemaId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organizations_schema_version(
        self,
        *,
        schema_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a specific version of a schema

        GET /api/v2/externalcontacts/organizations/schemas/{schemaId}/versions/{versionId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas--schemaId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas/{schemaId}/versions/{versionId}',
            path_params={'schemaId': schema_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organization(
        self,
        *,
        external_organization_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganization:
        """Fetch an external organization

        GET /api/v2/externalcontacts/organizations/{externalOrganizationId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: expand, includeTrustors
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}',
            path_params={'externalOrganizationId': external_organization_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_organization(
        self,
        *,
        external_organization_id: str,
        body: _schemas.ExternalOrganization | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganization:
        """Update an external organization

        PUT /api/v2/externalcontacts/organizations/{externalOrganizationId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-organizations--externalOrganizationId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}',
            path_params={'externalOrganizationId': external_organization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_externalcontacts_organization(
        self,
        *,
        external_organization_id: str,
        body: _schemas.ExternalContactsPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganization:
        """Update specific fields of an external organization

        PATCH /api/v2/externalcontacts/organizations/{externalOrganizationId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-organizations--externalOrganizationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}',
            path_params={'externalOrganizationId': external_organization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_externalcontacts_organization(
        self,
        *,
        external_organization_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete an external organization

        DELETE /api/v2/externalcontacts/organizations/{externalOrganizationId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:delete, relate:externalOrganization:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-organizations--externalOrganizationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}',
            path_params={'externalOrganizationId': external_organization_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organization_contacts(
        self,
        *,
        external_organization_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListing:
        """Search for external contacts in an external organization

        GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/contacts
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: pageSize, pageNumber, q, sortOrder, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--contacts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/contacts',
            path_params={'externalOrganizationId': external_organization_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organization_identifiers(
        self,
        *,
        external_organization_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganizationIdentifierListing:
        """List the identifiers for an external organization

        GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/identifiers
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--identifiers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/identifiers',
            path_params={'externalOrganizationId': external_organization_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_externalcontacts_organization_identifiers(
        self,
        *,
        external_organization_id: str,
        body: _schemas.ExternalOrganizationIdentifierClaimRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganizationIdentifier:
        """Claim or release identifiers for an external organization

        PATCH /api/v2/externalcontacts/organizations/{externalOrganizationId}/identifiers
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-organizations--externalOrganizationId--identifiers
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/identifiers',
            path_params={'externalOrganizationId': external_organization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organization_notes(
        self,
        *,
        external_organization_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NoteListing:
        """List notes for an external organization

        GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: pageSize, pageNumber, sortOrder, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--notes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes',
            path_params={'externalOrganizationId': external_organization_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_organization_notes(
        self,
        *,
        external_organization_id: str,
        body: _schemas.Note | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Create a note for an external organization

        POST /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations--externalOrganizationId--notes
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes',
            path_params={'externalOrganizationId': external_organization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organization_note(
        self,
        *,
        external_organization_id: str,
        note_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Fetch a note for an external organization

        GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--notes--noteId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}',
            path_params={'externalOrganizationId': external_organization_id, 'noteId': note_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_organization_note(
        self,
        *,
        external_organization_id: str,
        note_id: str,
        body: _schemas.Note | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Update a note for an external organization

        PUT /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-organizations--externalOrganizationId--notes--noteId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}',
            path_params={'externalOrganizationId': external_organization_id, 'noteId': note_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_externalcontacts_organization_note(
        self,
        *,
        external_organization_id: str,
        note_id: str,
        body: _schemas.ExternalContactsPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Update an External Organization Note

        PATCH /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-organizations--externalOrganizationId--notes--noteId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}',
            path_params={'externalOrganizationId': external_organization_id, 'noteId': note_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_externalcontacts_organization_note(
        self,
        *,
        external_organization_id: str,
        note_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete a note for an external organization

        DELETE /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-organizations--externalOrganizationId--notes--noteId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}',
            path_params={'externalOrganizationId': external_organization_id, 'noteId': note_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_organization_relationships(
        self,
        *,
        external_organization_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RelationshipListing:
        """Fetch a relationship for an external organization

        GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/relationships
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: pageSize, pageNumber, expand, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--relationships
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/relationships',
            path_params={'externalOrganizationId': external_organization_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def delete_externalcontacts_organization_trustor(
        self,
        *,
        external_organization_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Unlink the Trustor for this External Organization

        DELETE /api/v2/externalcontacts/organizations/{externalOrganizationId}/trustor
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-organizations--externalOrganizationId--trustor
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/trustor',
            path_params={'externalOrganizationId': external_organization_id},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_organization_trustor_trustor_id(
        self,
        *,
        external_organization_id: str,
        trustor_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganizationTrustorLink:
        """Links a Trustor with an External Organization

        PUT /api/v2/externalcontacts/organizations/{externalOrganizationId}/trustor/{trustorId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-organizations--externalOrganizationId--trustor--trustorId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/trustor/{trustorId}',
            path_params={'externalOrganizationId': external_organization_id, 'trustorId': trustor_id},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_relationships(
        self,
        *,
        body: _schemas.Relationship | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Relationship:
        """Create a relationship

        POST /api/v2/externalcontacts/relationships
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-relationships
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/relationships',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_relationships_exports(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RelationshipsExportListing:
        """List relationship exports for organization

        GET /api/v2/externalcontacts/relationships/exports
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:export:view, externalContacts:externalOrganization:view
        Query params: divisionIds, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-relationships-exports
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/relationships/exports',
            query=query,
            query_collection_formats={'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_externalcontacts_relationships_exports(
        self,
        *,
        body: _schemas.RelationshipsExport | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RelationshipsExport:
        """Create relationships export

        POST /api/v2/externalcontacts/relationships/exports
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:export:add, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-relationships-exports
        """
        return self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/relationships/exports',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_relationships_export(
        self,
        *,
        export_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RelationshipsExport:
        """Get relationships export for exportId

        GET /api/v2/externalcontacts/relationships/exports/{exportId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:export:view, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-relationships-exports--exportId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/relationships/exports/{exportId}',
            path_params={'exportId': export_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_relationship(
        self,
        *,
        relationship_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Relationship:
        """Fetch a relationship

        GET /api/v2/externalcontacts/relationships/{relationshipId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-relationships--relationshipId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/relationships/{relationshipId}',
            path_params={'relationshipId': relationship_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_externalcontacts_relationship(
        self,
        *,
        relationship_id: str,
        body: _schemas.Relationship | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Relationship:
        """Update a relationship

        PUT /api/v2/externalcontacts/relationships/{relationshipId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-relationships--relationshipId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/relationships/{relationshipId}',
            path_params={'relationshipId': relationship_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_externalcontacts_relationship(
        self,
        *,
        relationship_id: str,
        body: _schemas.ExternalContactsPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Relationship:
        """Update specific fields of a relationship

        PATCH /api/v2/externalcontacts/relationships/{relationshipId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-relationships--relationshipId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/relationships/{relationshipId}',
            path_params={'relationshipId': relationship_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_externalcontacts_relationship(
        self,
        *,
        relationship_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete a relationship

        DELETE /api/v2/externalcontacts/relationships/{relationshipId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-relationships--relationshipId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/relationships/{relationshipId}',
            path_params={'relationshipId': relationship_id},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_reversewhitepageslookup(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReverseWhitepagesLookupResult:
        """Look up contacts based on an attribute. Maximum of 25 values returned.

        GET /api/v2/externalcontacts/reversewhitepageslookup
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Query params: lookupVal, expand, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-reversewhitepageslookup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/reversewhitepageslookup',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_scan_contacts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorContactListing:
        """Scan for external contacts using paging

        GET /api/v2/externalcontacts/scan/contacts
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: limit, cursor, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-contacts
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/contacts',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_scan_contacts_divisionviews_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorContactListing:
        """Scan for external contacts using paging

        GET /api/v2/externalcontacts/scan/contacts/divisionviews/all
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:viewAll
        Query params: limit, cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-contacts-divisionviews-all
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/contacts/divisionviews/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_scan_notes(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorNoteListing:
        """Scan for notes using paging

        GET /api/v2/externalcontacts/scan/notes
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: limit, cursor, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-notes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/notes',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_scan_notes_divisionviews_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorNoteListing:
        """Scan for notes using paging

        GET /api/v2/externalcontacts/scan/notes/divisionviews/all
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:viewAll
        Query params: limit, cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-notes-divisionviews-all
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/notes/divisionviews/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_scan_organizations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorOrganizationListing:
        """Scan for external organizations using paging

        GET /api/v2/externalcontacts/scan/organizations
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: limit, cursor, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-organizations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/organizations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_scan_organizations_divisionviews_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorOrganizationListing:
        """Scan for external organizations using paging

        GET /api/v2/externalcontacts/scan/organizations/divisionviews/all
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:externalOrganization:viewAll
        Query params: limit, cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-organizations-divisionviews-all
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/organizations/divisionviews/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_scan_relationships(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorRelationshipListing:
        """Scan for relationships

        GET /api/v2/externalcontacts/scan/relationships
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: limit, cursor, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-relationships
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/relationships',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_externalcontacts_scan_relationships_divisionviews_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorRelationshipListing:
        """Scan for relationships

        GET /api/v2/externalcontacts/scan/relationships/divisionviews/all
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:viewAll
        Query params: limit, cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-relationships-divisionviews-all
        """
        return self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/relationships/divisionviews/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncExternalContactsApi:
    """Asynchronous External Contacts API (145 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_externalcontacts_bulk_contacts(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchContactsResponse:
        """Bulk fetch contacts

        POST /api/v2/externalcontacts/bulk/contacts
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_contacts_add(
        self,
        *,
        body: _schemas.BulkContactsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkContactsResponse:
        """Bulk add contacts

        POST /api/v2/externalcontacts/bulk/contacts/add
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-add
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_contacts_divisionviews(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchContactsResponse:
        """Bulk fetch contacts across divisions

        POST /api/v2/externalcontacts/bulk/contacts/divisionviews
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-divisionviews
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts/divisionviews',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_contacts_enrich(
        self,
        *,
        body: _schemas.BulkContactsEnrichRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkContactsEnrichResponse:
        """Bulk Enrich Contacts - Run up to 10 Enrich operations per request

        POST /api/v2/externalcontacts/bulk/contacts/enrich
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:enrich
        Query params: dryRun
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-enrich
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts/enrich',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_contacts_remove(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkDeleteResponse:
        """Bulk remove contacts

        POST /api/v2/externalcontacts/bulk/contacts/remove
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_contacts_unresolved(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchContactsResponse:
        """Bulk fetch unresolved ancestor contacts

        POST /api/v2/externalcontacts/bulk/contacts/unresolved
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-unresolved
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts/unresolved',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_contacts_update(
        self,
        *,
        body: _schemas.BulkContactsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkContactsResponse:
        """Bulk update contacts

        POST /api/v2/externalcontacts/bulk/contacts/update
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-contacts-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/contacts/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_notes(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchNotesResponse:
        """Bulk fetch notes

        POST /api/v2/externalcontacts/bulk/notes
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:view, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-notes
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/notes',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_notes_add(
        self,
        *,
        body: _schemas.BulkNotesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkNotesResponse:
        """Bulk add notes

        POST /api/v2/externalcontacts/bulk/notes/add
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:add, externalContacts:externalOrganization:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-notes-add
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/notes/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_notes_remove(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkDeleteResponse:
        """Bulk remove notes

        POST /api/v2/externalcontacts/bulk/notes/remove
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:delete, externalContacts:externalOrganization:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-notes-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/notes/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_notes_update(
        self,
        *,
        body: _schemas.BulkNotesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkNotesResponse:
        """Bulk update notes

        POST /api/v2/externalcontacts/bulk/notes/update
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:edit, externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-notes-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/notes/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_organizations(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchOrganizationsResponse:
        """Bulk fetch organizations

        POST /api/v2/externalcontacts/bulk/organizations
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/organizations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_organizations_add(
        self,
        *,
        body: _schemas.BulkOrganizationsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkOrganizationsResponse:
        """Bulk add organizations

        POST /api/v2/externalcontacts/bulk/organizations/add
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-add
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/organizations/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_organizations_divisionviews(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchOrganizationsResponse:
        """Bulk fetch organizations across divisions

        POST /api/v2/externalcontacts/bulk/organizations/divisionviews
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-divisionviews
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/organizations/divisionviews',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_organizations_enrich(
        self,
        *,
        body: _schemas.BulkOrganizationsEnrichRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkOrganizationsEnrichResponse:
        """Bulk enrich external organizations - Run up to 10 Enrich operations per request

        POST /api/v2/externalcontacts/bulk/organizations/enrich
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:enrich
        Query params: dryRun
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-enrich
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/organizations/enrich',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_organizations_remove(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkDeleteResponse:
        """Bulk remove organizations

        POST /api/v2/externalcontacts/bulk/organizations/remove
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/organizations/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_organizations_update(
        self,
        *,
        body: _schemas.BulkOrganizationsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkOrganizationsResponse:
        """Bulk update organizations

        POST /api/v2/externalcontacts/bulk/organizations/update
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-organizations-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/organizations/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_relationships(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkFetchRelationshipsResponse:
        """Bulk fetch relationships

        POST /api/v2/externalcontacts/bulk/relationships
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:view, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-relationships
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/relationships',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_relationships_add(
        self,
        *,
        body: _schemas.BulkRelationshipsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkRelationshipsResponse:
        """Bulk add relationships

        POST /api/v2/externalcontacts/bulk/relationships/add
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:add, externalContacts:externalOrganization:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-relationships-add
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/relationships/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_relationships_remove(
        self,
        *,
        body: _schemas.BulkIdsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkDeleteResponse:
        """Bulk remove relationships

        POST /api/v2/externalcontacts/bulk/relationships/remove
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:delete, externalContacts:externalOrganization:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-relationships-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/relationships/remove',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_bulk_relationships_update(
        self,
        *,
        body: _schemas.BulkRelationshipsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkRelationshipsResponse:
        """Bulk update relationships

        POST /api/v2/externalcontacts/bulk/relationships/update
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:edit, externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-bulk-relationships-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/bulk/relationships/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contacts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListing:
        """Search for external contacts

        GET /api/v2/externalcontacts/contacts
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: pageSize, pageNumber, q, sortOrder, expand, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts',
            query=query,
            query_collection_formats={'expand': 'multi', 'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_contacts(
        self,
        *,
        body: _schemas.ExternalContact | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Create an external contact

        POST /api/v2/externalcontacts/contacts
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:add, relate:contact:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_contacts_enrich(
        self,
        *,
        body: _schemas.ContactEnrichRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Modify or create an External Contact, with powerful behaviors for finding and combining data with pre-existing Contacts.

        POST /api/v2/externalcontacts/contacts/enrich
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:enrich
        Query params: dryRun
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-enrich
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/enrich',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contacts_exports(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsExportListing:
        """List contact exports for organization

        GET /api/v2/externalcontacts/contacts/exports
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:view, externalContacts:export:view
        Query params: divisionIds, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-exports
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/exports',
            query=query,
            query_collection_formats={'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_contacts_exports(
        self,
        *,
        body: _schemas.ContactsExport | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsExport:
        """Create bulk export

        POST /api/v2/externalcontacts/contacts/exports
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:view, externalContacts:export:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-exports
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/exports',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contacts_export(
        self,
        *,
        export_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsExport:
        """Get export for exportId

        GET /api/v2/externalcontacts/contacts/exports/{exportId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:view, externalContacts:export:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-exports--exportId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/exports/{exportId}',
            path_params={'exportId': export_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_contacts_merge(
        self,
        *,
        body: _schemas.MergeContactsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Merge up to 25 contacts into a new contact record

        POST /api/v2/externalcontacts/contacts/merge
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:identity:merge
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-merge
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/merge',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contacts_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get a list of schemas.

        GET /api/v2/externalcontacts/contacts/schemas
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas',
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_contacts_schemas(
        self,
        *,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Create a schema

        POST /api/v2/externalcontacts/contacts/schemas
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customFields:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-schemas
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contacts_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the core types from which all schemas are built.

        GET /api/v2/externalcontacts/contacts/schemas/coretypes
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas-coretypes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contacts_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get a specific named core type.

        GET /api/v2/externalcontacts/contacts/schemas/coretypes/{coreTypeName}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas-coretypes--coreTypeName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contacts_schemas_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/externalcontacts/contacts/schemas/limits
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas-limits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas/limits',
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contacts_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a schema

        GET /api/v2/externalcontacts/contacts/schemas/{schemaId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas--schemaId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_contacts_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Update a schema

        PUT /api/v2/externalcontacts/contacts/schemas/{schemaId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customFields:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-contacts-schemas--schemaId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/contacts/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_externalcontacts_contacts_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schema

        DELETE /api/v2/externalcontacts/contacts/schemas/{schemaId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customFields:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-contacts-schemas--schemaId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/contacts/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contacts_schema_versions(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get all versions of an external contact's schema

        GET /api/v2/externalcontacts/contacts/schemas/{schemaId}/versions
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas--schemaId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contacts_schema_version(
        self,
        *,
        schema_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a specific version of a schema

        GET /api/v2/externalcontacts/contacts/schemas/{schemaId}/versions/{versionId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts-schemas--schemaId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/schemas/{schemaId}/versions/{versionId}',
            path_params={'schemaId': schema_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_contacts_search(
        self,
        *,
        body: _schemas.ContactSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListing:
        """Search for external contacts

        POST /api/v2/externalcontacts/contacts/search
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contact(
        self,
        *,
        contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Fetch an external contact

        GET /api/v2/externalcontacts/contacts/{contactId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}',
            path_params={'contactId': contact_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_contact(
        self,
        *,
        contact_id: str,
        body: _schemas.ExternalContact | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Update an external contact

        PUT /api/v2/externalcontacts/contacts/{contactId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit, relate:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-contacts--contactId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/contacts/{contactId}',
            path_params={'contactId': contact_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_externalcontacts_contact(
        self,
        *,
        contact_id: str,
        body: _schemas.ExternalContactsPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Update specific fields of an external contact

        PATCH /api/v2/externalcontacts/contacts/{contactId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-contacts--contactId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/contacts/{contactId}',
            path_params={'contactId': contact_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_externalcontacts_contact(
        self,
        *,
        contact_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete an external contact

        DELETE /api/v2/externalcontacts/contacts/{contactId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:delete, relate:contact:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-contacts--contactId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/contacts/{contactId}',
            path_params={'contactId': contact_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contact_identifiers(
        self,
        *,
        contact_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactIdentifierListing:
        """List the identifiers for a contact

        GET /api/v2/externalcontacts/contacts/{contactId}/identifiers
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--identifiers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}/identifiers',
            path_params={'contactId': contact_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_externalcontacts_contact_identifiers(
        self,
        *,
        contact_id: str,
        body: _schemas.IdentifierClaimRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactIdentifier:
        """Claim or release identifiers for a contact

        PATCH /api/v2/externalcontacts/contacts/{contactId}/identifiers
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-contacts--contactId--identifiers
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/contacts/{contactId}/identifiers',
            path_params={'contactId': contact_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contact_journey_segments(
        self,
        *,
        contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SegmentAssignmentListing:
        """Retrieve segment assignments by external contact ID.

        GET /api/v2/externalcontacts/contacts/{contactId}/journey/segments
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:segmentAssignment:view
        Query params: includeMerged, limit, expand, segmentIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--journey-segments
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}/journey/segments',
            path_params={'contactId': contact_id},
            query=query,
            query_collection_formats={'expand': 'multi', 'segmentIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_contact_journey_segments(
        self,
        *,
        contact_id: str,
        body: _schemas.UpdateSegmentAssignmentRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdateSegmentAssignmentResponse:
        """Assign/Unassign up to 10 segments to/from an external contact or, if a segment is already assigned, update the expiry date of the segment assignment. Any unprocessed segment assignments are returned in the body for the client to retry, in the event of a partial success.

        POST /api/v2/externalcontacts/contacts/{contactId}/journey/segments
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:segmentAssignment:add, externalContacts:segmentAssignment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts--contactId--journey-segments
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/{contactId}/journey/segments',
            path_params={'contactId': contact_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contact_journey_sessions(
        self,
        *,
        contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SessionListing:
        """Retrieve all sessions for a given external contact.

        GET /api/v2/externalcontacts/contacts/{contactId}/journey/sessions
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:session:view
        Query params: pageSize, after, includeMerged
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--journey-sessions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}/journey/sessions',
            path_params={'contactId': contact_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contact_notes(
        self,
        *,
        contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NoteListing:
        """List notes for an external contact

        GET /api/v2/externalcontacts/contacts/{contactId}/notes
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: pageSize, pageNumber, sortOrder, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--notes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}/notes',
            path_params={'contactId': contact_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_contact_notes(
        self,
        *,
        contact_id: str,
        body: _schemas.Note | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Create a note for an external contact

        POST /api/v2/externalcontacts/contacts/{contactId}/notes
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit, relate:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts--contactId--notes
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/{contactId}/notes',
            path_params={'contactId': contact_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contact_note(
        self,
        *,
        contact_id: str,
        note_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Fetch a note for an external contact

        GET /api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--notes--noteId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}',
            path_params={'contactId': contact_id, 'noteId': note_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_contact_note(
        self,
        *,
        contact_id: str,
        note_id: str,
        body: _schemas.Note | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Update a note for an external contact

        PUT /api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit, relate:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-contacts--contactId--notes--noteId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}',
            path_params={'contactId': contact_id, 'noteId': note_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_externalcontacts_contact_note(
        self,
        *,
        contact_id: str,
        note_id: str,
        body: _schemas.ExternalContactsPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Update a Contact Note

        PATCH /api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-contacts--contactId--notes--noteId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}',
            path_params={'contactId': contact_id, 'noteId': note_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_externalcontacts_contact_note(
        self,
        *,
        contact_id: str,
        note_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete a note for an external contact

        DELETE /api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:contact:edit, relate:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-contacts--contactId--notes--noteId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/contacts/{contactId}/notes/{noteId}',
            path_params={'contactId': contact_id, 'noteId': note_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_contact_promotion(
        self,
        *,
        contact_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Promote an observed contact (ephemeral or identified) to a curated contact

        POST /api/v2/externalcontacts/contacts/{contactId}/promotion
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:identity:promote
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-contacts--contactId--promotion
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/contacts/{contactId}/promotion',
            path_params={'contactId': contact_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_contact_unresolved(
        self,
        *,
        contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Fetch an unresolved external contact

        GET /api/v2/externalcontacts/contacts/{contactId}/unresolved
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-contacts--contactId--unresolved
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/contacts/{contactId}/unresolved',
            path_params={'contactId': contact_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_conversation(
        self,
        *,
        conversation_id: str,
        body: _schemas.ConversationAssociation | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Associate/disassociate an external contact with a conversation

        PUT /api/v2/externalcontacts/conversations/{conversationId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:conversation:associate, relate:conversation:associate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-conversations--conversationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/conversations/{conversationId}',
            path_params={'conversationId': conversation_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_externalsources(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorExternalSourceListing:
        """Fetch a list of External Sources

        GET /api/v2/externalcontacts/externalsources
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, externalContacts:externalOrganization:view, externalContacts:externalSource:view
        Query params: cursor, limit, name, active
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-externalsources
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/externalsources',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_externalsources(
        self,
        *,
        body: _schemas.ExternalSource | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalSource:
        """Create an External Source

        POST /api/v2/externalcontacts/externalsources
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalSource:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-externalsources
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/externalsources',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_externalsource(
        self,
        *,
        external_source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalSource:
        """Fetch an External Source

        GET /api/v2/externalcontacts/externalsources/{externalSourceId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, externalContacts:externalOrganization:view, externalContacts:externalSource:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-externalsources--externalSourceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/externalsources/{externalSourceId}',
            path_params={'externalSourceId': external_source_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_externalsource(
        self,
        *,
        external_source_id: str,
        body: _schemas.ExternalSource | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalSource:
        """Update an External Source

        PUT /api/v2/externalcontacts/externalsources/{externalSourceId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalSource:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-externalsources--externalSourceId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/externalsources/{externalSourceId}',
            path_params={'externalSourceId': external_source_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_externalcontacts_externalsource(
        self,
        *,
        external_source_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Delete an External Source. WARNING: Any records that reference this External Source will not be automatically cleaned up. Those records will still be editable, but their External IDs may not be fully viewable.

        DELETE /api/v2/externalcontacts/externalsources/{externalSourceId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalSource:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-externalsources--externalSourceId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/externalsources/{externalSourceId}',
            path_params={'externalSourceId': external_source_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_graphs_clusterscans(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClusterScanList:
        """Returns a list of cluster scans

        GET /api/v2/externalcontacts/graphs/clusterscans
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:graphClusterScan:view
        Query params: limit, cursor, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_graphs_clusterscans_latest(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LatestClusterScan:
        """Returns the latest cluster scan

        GET /api/v2/externalcontacts/graphs/clusterscans/latest
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans-latest
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans/latest',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_graphs_clusterscans_latest_statistics(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClusterScanStatistics:
        """Returns the statistics about the latest cluster scan

        GET /api/v2/externalcontacts/graphs/clusterscans/latest/statistics
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans-latest-statistics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans/latest/statistics',
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_graphs_clusterscan(
        self,
        *,
        scan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClusterScan:
        """Returns a single cluster scan

        GET /api/v2/externalcontacts/graphs/clusterscans/{scanId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:graphClusterScan:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans--scanId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans/{scanId}',
            path_params={'scanId': scan_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_graphs_clusterscan_clusters(
        self,
        *,
        scan_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClusterList:
        """Returns a list of clusters found by a scan

        GET /api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:graphCluster:view
        Query params: limit, cursor, divisionIds, mergeInfo.status
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans--scanId--clusters
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters',
            path_params={'scanId': scan_id},
            query=query,
            query_collection_formats={'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_graphs_clusterscan_cluster(
        self,
        *,
        scan_id: str,
        cluster_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Cluster:
        """Returns a single cluster found by a scan

        GET /api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters/{clusterId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:graphCluster:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans--scanId--clusters--clusterId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters/{clusterId}',
            path_params={'scanId': scan_id, 'clusterId': cluster_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_graphs_clusterscan_cluster_merge(
        self,
        *,
        scan_id: str,
        cluster_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Cluster:
        """Merge a single cluster found by a scan

        PUT /api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters/{clusterId}/merge
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:graphCluster:merge
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-graphs-clusterscans--scanId--clusters--clusterId--merge
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/graphs/clusterscans/{scanId}/clusters/{clusterId}/merge',
            path_params={'scanId': scan_id, 'clusterId': cluster_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_graphs_clusterscan_statistics(
        self,
        *,
        scan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ClusterScanStatistics:
        """Returns the statistics about a single cluster scan

        GET /api/v2/externalcontacts/graphs/clusterscans/{scanId}/statistics
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:graphClusterScan:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-clusterscans--scanId--statistics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/clusterscans/{scanId}/statistics',
            path_params={'scanId': scan_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_graphs_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GraphSettings:
        """Returns the org-wide settings for ExternalContact graph operations

        GET /api/v2/externalcontacts/graphs/settings
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:graphSettingsGlobal:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-graphs-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/graphs/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_graphs_settings(
        self,
        *,
        body: _schemas.GraphSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GraphSettings:
        """Updates the org-wide settings for ExternalContact graph operations

        PUT /api/v2/externalcontacts/graphs/settings
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:graphSettingsGlobal:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-graphs-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/graphs/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_identifierlookup(
        self,
        *,
        body: _schemas.ContactIdentifier | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Fetch a contact using an identifier type and value.

        POST /api/v2/externalcontacts/identifierlookup
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: expand
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-identifierlookup
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/identifierlookup',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_identifierlookup_contacts(
        self,
        *,
        body: _schemas.ContactIdentifier | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Fetch a contact using an identifier type and value.

        POST /api/v2/externalcontacts/identifierlookup/contacts
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-identifierlookup-contacts
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/identifierlookup/contacts',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_identifierlookup_organizations(
        self,
        *,
        body: _schemas.ExternalOrganizationIdentifier | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganization:
        """Fetch an external organization using an identifier type and value.

        POST /api/v2/externalcontacts/identifierlookup/organizations
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-identifierlookup-organizations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/identifierlookup/organizations',
            query=query,
            query_collection_formats={'expand': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_import_csv_jobs(
        self,
        *,
        body: _schemas.CsvJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvJobResponse:
        """Create CSV import job

        POST /api/v2/externalcontacts/import/csv/jobs
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importCsvJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-csv-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/import/csv/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_import_csv_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Listing:
        """Retrieve all settings for organization filtered by externalSettingsId if provided

        GET /api/v2/externalcontacts/import/csv/settings
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importCsvSettings:view
        Query params: after, pageSize, externalSettingsId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-csv-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/csv/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_import_csv_settings(
        self,
        *,
        body: _schemas.CsvSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvSettings:
        """Create settings for CSV import

        POST /api/v2/externalcontacts/import/csv/settings
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importCsvSettings:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-csv-settings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/import/csv/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_import_csv_setting(
        self,
        *,
        settings_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvSettings:
        """Get settings for CSV import

        GET /api/v2/externalcontacts/import/csv/settings/{settingsId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importCsvSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-csv-settings--settingsId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/csv/settings/{settingsId}',
            path_params={'settingsId': settings_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_import_csv_setting(
        self,
        *,
        settings_id: str,
        body: _schemas.CsvSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvSettings:
        """Update settings for CSV import

        PUT /api/v2/externalcontacts/import/csv/settings/{settingsId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importCsvSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-import-csv-settings--settingsId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/import/csv/settings/{settingsId}',
            path_params={'settingsId': settings_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_externalcontacts_import_csv_setting(
        self,
        *,
        settings_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete settings for CSV import

        DELETE /api/v2/externalcontacts/import/csv/settings/{settingsId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importCsvSettings:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-import-csv-settings--settingsId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/import/csv/settings/{settingsId}',
            path_params={'settingsId': settings_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_import_csv_uploads(
        self,
        *,
        body: _schemas.CsvUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvUploadResponse:
        """Get url for CSV upload

        POST /api/v2/externalcontacts/import/csv/uploads
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importCsvUpload:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-csv-uploads
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/import/csv/uploads',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_import_csv_upload_details(
        self,
        *,
        upload_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvUploadDetailsResponse:
        """Get details for CSV upload

        GET /api/v2/externalcontacts/import/csv/uploads/{uploadId}/details
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importCsvUpload:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-csv-uploads--uploadId--details
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/csv/uploads/{uploadId}/details',
            path_params={'uploadId': upload_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_import_csv_upload_preview(
        self,
        *,
        upload_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CsvUploadPreviewResponse:
        """Get preview for CSV upload

        GET /api/v2/externalcontacts/import/csv/uploads/{uploadId}/preview
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importCsvUpload:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-csv-uploads--uploadId--preview
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/csv/uploads/{uploadId}/preview',
            path_params={'uploadId': upload_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_import_jobs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportJobEntityListing:
        """List jobs for organization

        GET /api/v2/externalcontacts/import/jobs
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importJob:viewAll
        Query params: expand, after, pageSize, sortOrder, jobStatus
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/jobs',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_import_jobs(
        self,
        *,
        body: _schemas.ContactImportJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportJobResponse:
        """Create a new job

        POST /api/v2/externalcontacts/import/jobs
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importJob:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/import/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_import_job(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportJobResponse:
        """Get job based on id

        GET /api/v2/externalcontacts/import/jobs/{jobId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importJob:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/jobs/{jobId}',
            path_params={'jobId': job_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_import_job(
        self,
        *,
        job_id: str,
        body: _schemas.ContactImportJobStatusUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportJobStatusUpdateResponse:
        """Update Job's workflow status

        PUT /api/v2/externalcontacts/import/jobs/{jobId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importJob:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-import-jobs--jobId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/import/jobs/{jobId}',
            path_params={'jobId': job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_import_settings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportSettingsEntityListing:
        """List settings for organization

        GET /api/v2/externalcontacts/import/settings
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importSettings:viewAll
        Query params: after, pageSize, sortOrder, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/settings',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_import_settings(
        self,
        *,
        body: _schemas.ContactImportSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportSettings:
        """Create a new settings

        POST /api/v2/externalcontacts/import/settings
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importSettings:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-import-settings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/import/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_import_setting(
        self,
        *,
        settings_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportSettings:
        """Get setting based on id

        GET /api/v2/externalcontacts/import/settings/{settingsId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:importSettings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-import-settings--settingsId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/import/settings/{settingsId}',
            path_params={'settingsId': settings_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_import_setting(
        self,
        *,
        settings_id: str,
        body: _schemas.ContactImportSettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactImportSettings:
        """Update settings

        PUT /api/v2/externalcontacts/import/settings/{settingsId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importSettings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-import-settings--settingsId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/import/settings/{settingsId}',
            path_params={'settingsId': settings_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_externalcontacts_import_setting(
        self,
        *,
        settings_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Settings

        DELETE /api/v2/externalcontacts/import/settings/{settingsId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:importSettings:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-import-settings--settingsId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/import/settings/{settingsId}',
            path_params={'settingsId': settings_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_merge_contacts(
        self,
        *,
        body: _schemas.MergeRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalContact:
        """Merge two contacts into a new contact record

        POST /api/v2/externalcontacts/merge/contacts
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:identity:merge
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-merge-contacts
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/merge/contacts',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_notes_exports(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NotesExportListing:
        """List note exports for organization

        GET /api/v2/externalcontacts/notes/exports
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:view, externalContacts:export:view, externalContacts:externalOrganization:view
        Query params: divisionIds, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-notes-exports
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/notes/exports',
            query=query,
            query_collection_formats={'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_notes_exports(
        self,
        *,
        body: _schemas.NotesExport | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NotesExport:
        """Create notes export

        POST /api/v2/externalcontacts/notes/exports
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:contact:view, externalContacts:export:add, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-notes-exports
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/notes/exports',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_notes_export(
        self,
        *,
        export_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NotesExport:
        """Get notes export for exportId

        GET /api/v2/externalcontacts/notes/exports/{exportId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:view, externalContacts:export:view, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-notes-exports--exportId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/notes/exports/{exportId}',
            path_params={'exportId': export_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organizations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganizationListing:
        """Search for external organizations

        GET /api/v2/externalcontacts/organizations
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: pageSize, pageNumber, q, trustorId, sortOrder, expand, includeTrustors, divisionIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations',
            query=query,
            query_collection_formats={'trustorId': 'multi', 'expand': 'multi', 'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_organizations(
        self,
        *,
        body: _schemas.ExternalOrganization | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganization:
        """Create an external organization

        POST /api/v2/externalcontacts/organizations
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:add, relate:externalOrganization:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/organizations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_organizations_enrich(
        self,
        *,
        body: _schemas.ExternalOrganizationEnrichRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganization:
        """Modify or create an External Org, with powerful behaviors for finding and combining data with pre-existing External Orgs.

        POST /api/v2/externalcontacts/organizations/enrich
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:enrich
        Query params: dryRun
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations-enrich
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/organizations/enrich',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organizations_exports(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationsExportListing:
        """List organization exports for organization

        GET /api/v2/externalcontacts/organizations/exports
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:export:view, externalContacts:externalOrganization:view
        Query params: divisionIds, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-exports
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/exports',
            query=query,
            query_collection_formats={'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_organizations_exports(
        self,
        *,
        body: _schemas.OrganizationsExport | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationsExport:
        """Create organizations export

        POST /api/v2/externalcontacts/organizations/exports
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:export:add, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations-exports
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/organizations/exports',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organizations_export(
        self,
        *,
        export_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationsExport:
        """Get organizations export for exportId

        GET /api/v2/externalcontacts/organizations/exports/{exportId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:export:view, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-exports--exportId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/exports/{exportId}',
            path_params={'exportId': export_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organizations_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get a list of schemas.

        GET /api/v2/externalcontacts/organizations/schemas
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas',
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_organizations_schemas(
        self,
        *,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Create a schema

        POST /api/v2/externalcontacts/organizations/schemas
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customFields:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations-schemas
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/organizations/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organizations_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the core types from which all schemas are built.

        GET /api/v2/externalcontacts/organizations/schemas/coretypes
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas-coretypes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organizations_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get a specific named core type.

        GET /api/v2/externalcontacts/organizations/schemas/coretypes/{coreTypeName}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas-coretypes--coreTypeName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organizations_schemas_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/externalcontacts/organizations/schemas/limits
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas-limits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas/limits',
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organizations_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a schema

        GET /api/v2/externalcontacts/organizations/schemas/{schemaId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas--schemaId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_organizations_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.DataSchema | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Update a schema

        PUT /api/v2/externalcontacts/organizations/schemas/{schemaId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customFields:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-organizations-schemas--schemaId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/organizations/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organizations_schema_versions(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchemaListing:
        """Get all versions of an external organization's schema

        GET /api/v2/externalcontacts/organizations/schemas/{schemaId}/versions
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas--schemaId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organizations_schema_version(
        self,
        *,
        schema_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataSchema:
        """Get a specific version of a schema

        GET /api/v2/externalcontacts/organizations/schemas/{schemaId}/versions/{versionId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customFields:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations-schemas--schemaId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/schemas/{schemaId}/versions/{versionId}',
            path_params={'schemaId': schema_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organization(
        self,
        *,
        external_organization_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganization:
        """Fetch an external organization

        GET /api/v2/externalcontacts/organizations/{externalOrganizationId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: expand, includeTrustors
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}',
            path_params={'externalOrganizationId': external_organization_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_organization(
        self,
        *,
        external_organization_id: str,
        body: _schemas.ExternalOrganization | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganization:
        """Update an external organization

        PUT /api/v2/externalcontacts/organizations/{externalOrganizationId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-organizations--externalOrganizationId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}',
            path_params={'externalOrganizationId': external_organization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_externalcontacts_organization(
        self,
        *,
        external_organization_id: str,
        body: _schemas.ExternalContactsPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganization:
        """Update specific fields of an external organization

        PATCH /api/v2/externalcontacts/organizations/{externalOrganizationId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-organizations--externalOrganizationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}',
            path_params={'externalOrganizationId': external_organization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_externalcontacts_organization(
        self,
        *,
        external_organization_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete an external organization

        DELETE /api/v2/externalcontacts/organizations/{externalOrganizationId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:delete, relate:externalOrganization:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-organizations--externalOrganizationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}',
            path_params={'externalOrganizationId': external_organization_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organization_contacts(
        self,
        *,
        external_organization_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListing:
        """Search for external contacts in an external organization

        GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/contacts
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: pageSize, pageNumber, q, sortOrder, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--contacts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/contacts',
            path_params={'externalOrganizationId': external_organization_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organization_identifiers(
        self,
        *,
        external_organization_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganizationIdentifierListing:
        """List the identifiers for an external organization

        GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/identifiers
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--identifiers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/identifiers',
            path_params={'externalOrganizationId': external_organization_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_externalcontacts_organization_identifiers(
        self,
        *,
        external_organization_id: str,
        body: _schemas.ExternalOrganizationIdentifierClaimRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganizationIdentifier:
        """Claim or release identifiers for an external organization

        PATCH /api/v2/externalcontacts/organizations/{externalOrganizationId}/identifiers
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-organizations--externalOrganizationId--identifiers
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/identifiers',
            path_params={'externalOrganizationId': external_organization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organization_notes(
        self,
        *,
        external_organization_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NoteListing:
        """List notes for an external organization

        GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: pageSize, pageNumber, sortOrder, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--notes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes',
            path_params={'externalOrganizationId': external_organization_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_organization_notes(
        self,
        *,
        external_organization_id: str,
        body: _schemas.Note | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Create a note for an external organization

        POST /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-organizations--externalOrganizationId--notes
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes',
            path_params={'externalOrganizationId': external_organization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organization_note(
        self,
        *,
        external_organization_id: str,
        note_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Fetch a note for an external organization

        GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--notes--noteId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}',
            path_params={'externalOrganizationId': external_organization_id, 'noteId': note_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_organization_note(
        self,
        *,
        external_organization_id: str,
        note_id: str,
        body: _schemas.Note | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Update a note for an external organization

        PUT /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-organizations--externalOrganizationId--notes--noteId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}',
            path_params={'externalOrganizationId': external_organization_id, 'noteId': note_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_externalcontacts_organization_note(
        self,
        *,
        external_organization_id: str,
        note_id: str,
        body: _schemas.ExternalContactsPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Note:
        """Update an External Organization Note

        PATCH /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-organizations--externalOrganizationId--notes--noteId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}',
            path_params={'externalOrganizationId': external_organization_id, 'noteId': note_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_externalcontacts_organization_note(
        self,
        *,
        external_organization_id: str,
        note_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete a note for an external organization

        DELETE /api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-organizations--externalOrganizationId--notes--noteId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/notes/{noteId}',
            path_params={'externalOrganizationId': external_organization_id, 'noteId': note_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_organization_relationships(
        self,
        *,
        external_organization_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RelationshipListing:
        """Fetch a relationship for an external organization

        GET /api/v2/externalcontacts/organizations/{externalOrganizationId}/relationships
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: pageSize, pageNumber, expand, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-organizations--externalOrganizationId--relationships
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/relationships',
            path_params={'externalOrganizationId': external_organization_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def delete_externalcontacts_organization_trustor(
        self,
        *,
        external_organization_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Unlink the Trustor for this External Organization

        DELETE /api/v2/externalcontacts/organizations/{externalOrganizationId}/trustor
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-organizations--externalOrganizationId--trustor
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/trustor',
            path_params={'externalOrganizationId': external_organization_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_organization_trustor_trustor_id(
        self,
        *,
        external_organization_id: str,
        trustor_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalOrganizationTrustorLink:
        """Links a Trustor with an External Organization

        PUT /api/v2/externalcontacts/organizations/{externalOrganizationId}/trustor/{trustorId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-organizations--externalOrganizationId--trustor--trustorId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/organizations/{externalOrganizationId}/trustor/{trustorId}',
            path_params={'externalOrganizationId': external_organization_id, 'trustorId': trustor_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_relationships(
        self,
        *,
        body: _schemas.Relationship | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Relationship:
        """Create a relationship

        POST /api/v2/externalcontacts/relationships
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-relationships
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/relationships',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_relationships_exports(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RelationshipsExportListing:
        """List relationship exports for organization

        GET /api/v2/externalcontacts/relationships/exports
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:export:view, externalContacts:externalOrganization:view
        Query params: divisionIds, after, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-relationships-exports
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/relationships/exports',
            query=query,
            query_collection_formats={'divisionIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_externalcontacts_relationships_exports(
        self,
        *,
        body: _schemas.RelationshipsExport | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RelationshipsExport:
        """Create relationships export

        POST /api/v2/externalcontacts/relationships/exports
        OAuth Scopes: external-contacts
        Permissions (ALL): externalContacts:export:add, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-externalcontacts-relationships-exports
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/externalcontacts/relationships/exports',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_relationships_export(
        self,
        *,
        export_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RelationshipsExport:
        """Get relationships export for exportId

        GET /api/v2/externalcontacts/relationships/exports/{exportId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:export:view, externalContacts:externalOrganization:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-relationships-exports--exportId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/relationships/exports/{exportId}',
            path_params={'exportId': export_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_relationship(
        self,
        *,
        relationship_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Relationship:
        """Fetch a relationship

        GET /api/v2/externalcontacts/relationships/{relationshipId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-relationships--relationshipId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/relationships/{relationshipId}',
            path_params={'relationshipId': relationship_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_externalcontacts_relationship(
        self,
        *,
        relationship_id: str,
        body: _schemas.Relationship | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Relationship:
        """Update a relationship

        PUT /api/v2/externalcontacts/relationships/{relationshipId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-externalcontacts-relationships--relationshipId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/externalcontacts/relationships/{relationshipId}',
            path_params={'relationshipId': relationship_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_externalcontacts_relationship(
        self,
        *,
        relationship_id: str,
        body: _schemas.ExternalContactsPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Relationship:
        """Update specific fields of a relationship

        PATCH /api/v2/externalcontacts/relationships/{relationshipId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-externalcontacts-relationships--relationshipId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/externalcontacts/relationships/{relationshipId}',
            path_params={'relationshipId': relationship_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_externalcontacts_relationship(
        self,
        *,
        relationship_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty:
        """Delete a relationship

        DELETE /api/v2/externalcontacts/relationships/{relationshipId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:externalOrganization:edit, relate:externalOrganization:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-externalcontacts-relationships--relationshipId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/externalcontacts/relationships/{relationshipId}',
            path_params={'relationshipId': relationship_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_reversewhitepageslookup(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ReverseWhitepagesLookupResult:
        """Look up contacts based on an attribute. Maximum of 25 values returned.

        GET /api/v2/externalcontacts/reversewhitepageslookup
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view
        Query params: lookupVal, expand, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-reversewhitepageslookup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/reversewhitepageslookup',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_scan_contacts(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorContactListing:
        """Scan for external contacts using paging

        GET /api/v2/externalcontacts/scan/contacts
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: limit, cursor, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-contacts
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/contacts',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_scan_contacts_divisionviews_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorContactListing:
        """Scan for external contacts using paging

        GET /api/v2/externalcontacts/scan/contacts/divisionviews/all
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:viewAll
        Query params: limit, cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-contacts-divisionviews-all
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/contacts/divisionviews/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_scan_notes(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorNoteListing:
        """Scan for notes using paging

        GET /api/v2/externalcontacts/scan/notes
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: limit, cursor, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-notes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/notes',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_scan_notes_divisionviews_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorNoteListing:
        """Scan for notes using paging

        GET /api/v2/externalcontacts/scan/notes/divisionviews/all
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:viewAll
        Query params: limit, cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-notes-divisionviews-all
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/notes/divisionviews/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_scan_organizations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorOrganizationListing:
        """Scan for external organizations using paging

        GET /api/v2/externalcontacts/scan/organizations
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:externalOrganization:view, relate:externalOrganization:view
        Query params: limit, cursor, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-organizations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/organizations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_scan_organizations_divisionviews_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorOrganizationListing:
        """Scan for external organizations using paging

        GET /api/v2/externalcontacts/scan/organizations/divisionviews/all
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:externalOrganization:viewAll
        Query params: limit, cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-organizations-divisionviews-all
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/organizations/divisionviews/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_scan_relationships(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorRelationshipListing:
        """Scan for relationships

        GET /api/v2/externalcontacts/scan/relationships
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:contact:view, relate:contact:view
        Query params: limit, cursor, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-relationships
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/relationships',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_externalcontacts_scan_relationships_divisionviews_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CursorRelationshipListing:
        """Scan for relationships

        GET /api/v2/externalcontacts/scan/relationships/divisionviews/all
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ALL): externalContacts:contact:viewAll
        Query params: limit, cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-externalcontacts-scan-relationships-divisionviews-all
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/externalcontacts/scan/relationships/divisionviews/all',
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['ExternalContactsApi', 'AsyncExternalContactsApi']
