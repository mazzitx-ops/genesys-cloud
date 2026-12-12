"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Intents (intents) — 17 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class IntentsApi:
    """Synchronous Intents API (17 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_intents_assignments_externalcontact(
        self,
        *,
        external_contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerIntentAssignmentListing:
        """Get customer intent assignments for externalContactId

        GET /api/v2/intents/assignments/externalcontacts/{externalContactId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentAssignments:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-assignments-externalcontacts--externalContactId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/intents/assignments/externalcontacts/{externalContactId}',
            path_params={'externalContactId': external_contact_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_intents_assignments_externalcontact_customerintent_assignment(
        self,
        *,
        external_contact_id: str,
        customer_intent_id: str,
        body: _schemas.CustomerIntentAssignmentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerIntentAssignmentResponse:
        """Create customer intent assignment for external contact

        POST /api/v2/intents/assignments/externalcontacts/{externalContactId}/customerintents/{customerIntentId}/assignment
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentAssignments:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-assignments-externalcontacts--externalContactId--customerintents--customerIntentId--assignment
        """
        return self._http.request(
            method='POST',
            path='/api/v2/intents/assignments/externalcontacts/{externalContactId}/customerintents/{customerIntentId}/assignment',
            path_params={'externalContactId': external_contact_id, 'customerIntentId': customer_intent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_intents_categories(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntentsCategoryListing:
        """Get categories

        GET /api/v2/intents/categories
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Query params: pageSize, pageNumber, queryValue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-categories
        """
        return self._http.request(
            method='GET',
            path='/api/v2/intents/categories',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_intents_categories(
        self,
        *,
        body: _schemas.IntentsCategory | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntentsCategory:
        """Create category

        POST /api/v2/intents/categories
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-categories
        """
        return self._http.request(
            method='POST',
            path='/api/v2/intents/categories',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_intents_category(
        self,
        *,
        category_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntentsCategory:
        """Get category for categoryId

        GET /api/v2/intents/categories/{categoryId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Query params: includeUsage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-categories--categoryId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/intents/categories/{categoryId}',
            path_params={'categoryId': category_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_intents_category(
        self,
        *,
        category_id: str,
        body: _schemas.IntentsCategoryPatch | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntentsCategory:
        """Patch category for categoryId

        PATCH /api/v2/intents/categories/{categoryId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-intents-categories--categoryId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/intents/categories/{categoryId}',
            path_params={'categoryId': category_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_intents_category(
        self,
        *,
        category_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete category for categoryId

        DELETE /api/v2/intents/categories/{categoryId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-intents-categories--categoryId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/intents/categories/{categoryId}',
            path_params={'categoryId': category_id},
            headers=headers,
            timeout=timeout,
        )

    def get_intents_customerintents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerIntentListing:
        """Get customer intents

        GET /api/v2/intents/customerintents
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Query params: pageSize, pageNumber, queryValue, categoryId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-customerintents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/intents/customerintents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_intents_customerintents(
        self,
        *,
        body: _schemas.CustomerIntent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerIntentResponse:
        """Create customer intents

        POST /api/v2/intents/customerintents
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-customerintents
        """
        return self._http.request(
            method='POST',
            path='/api/v2/intents/customerintents',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_intents_customerintents_bulk_retrieve(
        self,
        *,
        body: _schemas.BatchGetCustomerIntentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.CustomerIntentResponse]:
        """Get customer intents by IDs

        POST /api/v2/intents/customerintents/bulk/retrieve
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-customerintents-bulk-retrieve
        """
        return self._http.request(
            method='POST',
            path='/api/v2/intents/customerintents/bulk/retrieve',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_intents_customerintent(
        self,
        *,
        customer_intent_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerIntentResponse:
        """Get customer intent for customerIntentId

        GET /api/v2/intents/customerintents/{customerIntentId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Query params: includeUsage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-customerintents--customerIntentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/intents/customerintents/{customerIntentId}',
            path_params={'customerIntentId': customer_intent_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_intents_customerintent(
        self,
        *,
        customer_intent_id: str,
        body: _schemas.CustomerIntentPatch | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerIntentResponse:
        """Patch customer intent for customerIntentId

        PATCH /api/v2/intents/customerintents/{customerIntentId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-intents-customerintents--customerIntentId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/intents/customerintents/{customerIntentId}',
            path_params={'customerIntentId': customer_intent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_intents_customerintent(
        self,
        *,
        customer_intent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete customer intent for customerIntentId

        DELETE /api/v2/intents/customerintents/{customerIntentId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-intents-customerintents--customerIntentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/intents/customerintents/{customerIntentId}',
            path_params={'customerIntentId': customer_intent_id},
            headers=headers,
            timeout=timeout,
        )

    def get_intents_customerintent_sourceintents(
        self,
        *,
        customer_intent_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerSourceIntentListing:
        """Get source intents mapped to a customer intent

        GET /api/v2/intents/customerintents/{customerIntentId}/sourceintents
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Query params: pageSize, pageNumber, queryValue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-customerintents--customerIntentId--sourceintents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/intents/customerintents/{customerIntentId}/sourceintents',
            path_params={'customerIntentId': customer_intent_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_intents_customerintent_sourceintents_bulk_add(
        self,
        *,
        customer_intent_id: str,
        body: _schemas.BulkAddSourceIntentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkSourceIntentsResponse:
        """Bulk add source intents to a customer intent

        POST /api/v2/intents/customerintents/{customerIntentId}/sourceintents/bulk/add
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-customerintents--customerIntentId--sourceintents-bulk-add
        """
        return self._http.request(
            method='POST',
            path='/api/v2/intents/customerintents/{customerIntentId}/sourceintents/bulk/add',
            path_params={'customerIntentId': customer_intent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_intents_customerintent_sourceintents_bulk_remove(
        self,
        *,
        customer_intent_id: str,
        body: _schemas.BulkRemoveSourceIntentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkSourceIntentsResponse:
        """Bulk remove source intents mapped to a customer intent

        POST /api/v2/intents/customerintents/{customerIntentId}/sourceintents/bulk/remove
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-customerintents--customerIntentId--sourceintents-bulk-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/intents/customerintents/{customerIntentId}/sourceintents/bulk/remove',
            path_params={'customerIntentId': customer_intent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_intents_sourceintents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerSourceIntentListing:
        """Get all mapped source intents by type. If no type selected default is type Segment

        GET /api/v2/intents/sourceintents
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Query params: pageSize, pageNumber, type, sourceId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-sourceintents
        """
        return self._http.request(
            method='GET',
            path='/api/v2/intents/sourceintents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

class AsyncIntentsApi:
    """Asynchronous Intents API (17 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_intents_assignments_externalcontact(
        self,
        *,
        external_contact_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerIntentAssignmentListing:
        """Get customer intent assignments for externalContactId

        GET /api/v2/intents/assignments/externalcontacts/{externalContactId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentAssignments:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-assignments-externalcontacts--externalContactId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/intents/assignments/externalcontacts/{externalContactId}',
            path_params={'externalContactId': external_contact_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_intents_assignments_externalcontact_customerintent_assignment(
        self,
        *,
        external_contact_id: str,
        customer_intent_id: str,
        body: _schemas.CustomerIntentAssignmentRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerIntentAssignmentResponse:
        """Create customer intent assignment for external contact

        POST /api/v2/intents/assignments/externalcontacts/{externalContactId}/customerintents/{customerIntentId}/assignment
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentAssignments:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-assignments-externalcontacts--externalContactId--customerintents--customerIntentId--assignment
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/intents/assignments/externalcontacts/{externalContactId}/customerintents/{customerIntentId}/assignment',
            path_params={'externalContactId': external_contact_id, 'customerIntentId': customer_intent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_intents_categories(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntentsCategoryListing:
        """Get categories

        GET /api/v2/intents/categories
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Query params: pageSize, pageNumber, queryValue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-categories
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/intents/categories',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_intents_categories(
        self,
        *,
        body: _schemas.IntentsCategory | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntentsCategory:
        """Create category

        POST /api/v2/intents/categories
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-categories
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/intents/categories',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_intents_category(
        self,
        *,
        category_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntentsCategory:
        """Get category for categoryId

        GET /api/v2/intents/categories/{categoryId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Query params: includeUsage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-categories--categoryId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/intents/categories/{categoryId}',
            path_params={'categoryId': category_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_intents_category(
        self,
        *,
        category_id: str,
        body: _schemas.IntentsCategoryPatch | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.IntentsCategory:
        """Patch category for categoryId

        PATCH /api/v2/intents/categories/{categoryId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-intents-categories--categoryId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/intents/categories/{categoryId}',
            path_params={'categoryId': category_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_intents_category(
        self,
        *,
        category_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete category for categoryId

        DELETE /api/v2/intents/categories/{categoryId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-intents-categories--categoryId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/intents/categories/{categoryId}',
            path_params={'categoryId': category_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_intents_customerintents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerIntentListing:
        """Get customer intents

        GET /api/v2/intents/customerintents
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Query params: pageSize, pageNumber, queryValue, categoryId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-customerintents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/intents/customerintents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_intents_customerintents(
        self,
        *,
        body: _schemas.CustomerIntent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerIntentResponse:
        """Create customer intents

        POST /api/v2/intents/customerintents
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-customerintents
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/intents/customerintents',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_intents_customerintents_bulk_retrieve(
        self,
        *,
        body: _schemas.BatchGetCustomerIntentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.CustomerIntentResponse]:
        """Get customer intents by IDs

        POST /api/v2/intents/customerintents/bulk/retrieve
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-customerintents-bulk-retrieve
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/intents/customerintents/bulk/retrieve',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_intents_customerintent(
        self,
        *,
        customer_intent_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerIntentResponse:
        """Get customer intent for customerIntentId

        GET /api/v2/intents/customerintents/{customerIntentId}
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Query params: includeUsage
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-customerintents--customerIntentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/intents/customerintents/{customerIntentId}',
            path_params={'customerIntentId': customer_intent_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_intents_customerintent(
        self,
        *,
        customer_intent_id: str,
        body: _schemas.CustomerIntentPatch | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerIntentResponse:
        """Patch customer intent for customerIntentId

        PATCH /api/v2/intents/customerintents/{customerIntentId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-intents-customerintents--customerIntentId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/intents/customerintents/{customerIntentId}',
            path_params={'customerIntentId': customer_intent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_intents_customerintent(
        self,
        *,
        customer_intent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete customer intent for customerIntentId

        DELETE /api/v2/intents/customerintents/{customerIntentId}
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-intents-customerintents--customerIntentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/intents/customerintents/{customerIntentId}',
            path_params={'customerIntentId': customer_intent_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_intents_customerintent_sourceintents(
        self,
        *,
        customer_intent_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerSourceIntentListing:
        """Get source intents mapped to a customer intent

        GET /api/v2/intents/customerintents/{customerIntentId}/sourceintents
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Query params: pageSize, pageNumber, queryValue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-customerintents--customerIntentId--sourceintents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/intents/customerintents/{customerIntentId}/sourceintents',
            path_params={'customerIntentId': customer_intent_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_intents_customerintent_sourceintents_bulk_add(
        self,
        *,
        customer_intent_id: str,
        body: _schemas.BulkAddSourceIntentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkSourceIntentsResponse:
        """Bulk add source intents to a customer intent

        POST /api/v2/intents/customerintents/{customerIntentId}/sourceintents/bulk/add
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-customerintents--customerIntentId--sourceintents-bulk-add
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/intents/customerintents/{customerIntentId}/sourceintents/bulk/add',
            path_params={'customerIntentId': customer_intent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_intents_customerintent_sourceintents_bulk_remove(
        self,
        *,
        customer_intent_id: str,
        body: _schemas.BulkRemoveSourceIntentsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkSourceIntentsResponse:
        """Bulk remove source intents mapped to a customer intent

        POST /api/v2/intents/customerintents/{customerIntentId}/sourceintents/bulk/remove
        OAuth Scopes: external-contacts
        Permissions (ANY): externalContacts:customerIntentTaxonomy:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-intents-customerintents--customerIntentId--sourceintents-bulk-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/intents/customerintents/{customerIntentId}/sourceintents/bulk/remove',
            path_params={'customerIntentId': customer_intent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_intents_sourceintents(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CustomerSourceIntentListing:
        """Get all mapped source intents by type. If no type selected default is type Segment

        GET /api/v2/intents/sourceintents
        OAuth Scopes: external-contacts, external-contacts:readonly
        Permissions (ANY): externalContacts:customerIntentTaxonomy:view
        Query params: pageSize, pageNumber, type, sourceId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-intents-sourceintents
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/intents/sourceintents',
            query=query,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['IntentsApi', 'AsyncIntentsApi']
