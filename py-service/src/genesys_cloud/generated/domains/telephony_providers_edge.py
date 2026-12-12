"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Telephony Providers Edge (telephony-providers-edge) — 129 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class TelephonyProvidersEdgeApi:
    """Synchronous Telephony Providers Edge API (129 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_telephony_providers_edges(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeEntityListing:
        """Get the list of edges.

        GET /api/v2/telephony/providers/edges
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, name, site.id, edgeGroup.id, sortBy, managed, showCloudMedia
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges(
        self,
        *,
        body: _schemas.Edge | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Edge:
        """Create an edge.

        POST /api/v2/telephony/providers/edges
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_addressvalidation(
        self,
        *,
        body: _schemas.ValidateAddressRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ValidateAddressResponse:
        """Validates a street address

        POST /api/v2/telephony/providers/edges/addressvalidation
        OAuth Scopes: telephony
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-addressvalidation
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/addressvalidation',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_alertablepresences(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlertablePresences:
        """Get the list alertable presences. The 'type' query parameter can be used to If there are any overrides, this is the list of overrides; if there are no overrides, it is the default list.

        GET /api/v2/telephony/providers/edges/alertablepresences
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:alertablePresences:view
        Query params: type
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-alertablepresences
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/alertablepresences',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_alertablepresences(
        self,
        *,
        body: _schemas.AlertablePresences | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Creates or updates alertable presences overrides.

        PUT /api/v2/telephony/providers/edges/alertablepresences
        OAuth Scopes: telephony
        Permissions (ANY): telephony:alertablePresences:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-alertablepresences
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/alertablepresences',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edges_alertablepresences(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes alertable presences overrides.

        DELETE /api/v2/telephony/providers/edges/alertablepresences
        OAuth Scopes: telephony
        Permissions (ANY): telephony:alertablePresences:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-alertablepresences
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/alertablepresences',
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_certificateauthorities(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CertificateAuthorityEntityListing:
        """Get the list of certificate authorities.

        GET /api/v2/telephony/providers/edges/certificateauthorities
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-certificateauthorities
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/certificateauthorities',
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_certificateauthorities(
        self,
        *,
        body: _schemas.DomainCertificateAuthority | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainCertificateAuthority:
        """Create a certificate authority.

        POST /api/v2/telephony/providers/edges/certificateauthorities
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-certificateauthorities
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/certificateauthorities',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_certificateauthority(
        self,
        *,
        certificate_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainCertificateAuthority:
        """Get a certificate authority.

        GET /api/v2/telephony/providers/edges/certificateauthorities/{certificateId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-certificateauthorities--certificateId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/certificateauthorities/{certificateId}',
            path_params={'certificateId': certificate_id},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_certificateauthority(
        self,
        *,
        certificate_id: str,
        body: _schemas.DomainCertificateAuthority | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainCertificateAuthority:
        """Update a certificate authority.

        PUT /api/v2/telephony/providers/edges/certificateauthorities/{certificateId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-certificateauthorities--certificateId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/certificateauthorities/{certificateId}',
            path_params={'certificateId': certificate_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edges_certificateauthority(
        self,
        *,
        certificate_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a certificate authority.

        DELETE /api/v2/telephony/providers/edges/certificateauthorities/{certificateId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-certificateauthorities--certificateId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/certificateauthorities/{certificateId}',
            path_params={'certificateId': certificate_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_didpools(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DIDPoolEntityListing:
        """Get a listing of DID Pools

        GET /api/v2/telephony/providers/edges/didpools
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, sortBy, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-didpools
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/didpools',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_didpools(
        self,
        *,
        body: _schemas.DIDPool | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DIDPool:
        """Create a new DID pool

        POST /api/v2/telephony/providers/edges/didpools
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-didpools
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/didpools',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_didpools_dids(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DIDNumberEntityListing:
        """Get a listing of unassigned and/or assigned numbers in a set of DID Pools.

        GET /api/v2/telephony/providers/edges/didpools/dids
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: type, id, numberMatch, pageSize, pageNumber, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-didpools-dids
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/didpools/dids',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_didpool(
        self,
        *,
        did_pool_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DIDPool:
        """Get a DID Pool by ID.

        GET /api/v2/telephony/providers/edges/didpools/{didPoolId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-didpools--didPoolId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/didpools/{didPoolId}',
            path_params={'didPoolId': did_pool_id},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_didpool(
        self,
        *,
        did_pool_id: str,
        body: _schemas.DIDPool | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DIDPool:
        """Update a DID Pool by ID.

        PUT /api/v2/telephony/providers/edges/didpools/{didPoolId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-didpools--didPoolId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/didpools/{didPoolId}',
            path_params={'didPoolId': did_pool_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edges_didpool(
        self,
        *,
        did_pool_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a DID Pool by ID.

        DELETE /api/v2/telephony/providers/edges/didpools/{didPoolId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-didpools--didPoolId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/didpools/{didPoolId}',
            path_params={'didPoolId': did_pool_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_dids(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DIDEntityListing:
        """Get a listing of DIDs

        GET /api/v2/telephony/providers/edges/dids
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, sortBy, sortOrder, phoneNumber, owner.id, didPool.id, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-dids
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/dids',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_did(
        self,
        *,
        did_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DID:
        """Get a DID by ID.

        GET /api/v2/telephony/providers/edges/dids/{didId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-dids--didId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/dids/{didId}',
            path_params={'didId': did_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_edgegroups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeGroupEntityListing:
        """Get the list of edge groups.

        GET /api/v2/telephony/providers/edges/edgegroups
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, name, sortBy, managed
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-edgegroups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/edgegroups',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_edgegroups(
        self,
        *,
        body: _schemas.EdgeGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeGroup:
        """Create an edge group.

        POST /api/v2/telephony/providers/edges/edgegroups
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-edgegroups
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/edgegroups',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_edgegroup(
        self,
        *,
        edge_group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeGroup:
        """Get edge group.

        GET /api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-edgegroups--edgeGroupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}',
            path_params={'edgeGroupId': edge_group_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_edgegroup(
        self,
        *,
        edge_group_id: str,
        body: _schemas.EdgeGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeGroup:
        """Update an edge group.

        PUT /api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-edgegroups--edgeGroupId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}',
            path_params={'edgeGroupId': edge_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edges_edgegroup(
        self,
        *,
        edge_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an edge group.

        DELETE /api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-edgegroups--edgeGroupId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}',
            path_params={'edgeGroupId': edge_group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_edgegroup_edgetrunkbase(
        self,
        *,
        edgegroup_id: str,
        edgetrunkbase_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeTrunkBase:
        """Gets the edge trunk base associated with the edge group

        GET /api/v2/telephony/providers/edges/edgegroups/{edgegroupId}/edgetrunkbases/{edgetrunkbaseId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-edgegroups--edgegroupId--edgetrunkbases--edgetrunkbaseId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/edgegroups/{edgegroupId}/edgetrunkbases/{edgetrunkbaseId}',
            path_params={'edgegroupId': edgegroup_id, 'edgetrunkbaseId': edgetrunkbase_id},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_edgegroup_edgetrunkbase(
        self,
        *,
        edgegroup_id: str,
        edgetrunkbase_id: str,
        body: _schemas.EdgeTrunkBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeTrunkBase:
        """Update the edge trunk base associated with the edge group

        PUT /api/v2/telephony/providers/edges/edgegroups/{edgegroupId}/edgetrunkbases/{edgetrunkbaseId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-edgegroups--edgegroupId--edgetrunkbases--edgetrunkbaseId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/edgegroups/{edgegroupId}/edgetrunkbases/{edgetrunkbaseId}',
            path_params={'edgegroupId': edgegroup_id, 'edgetrunkbaseId': edgetrunkbase_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_edgeversionreport(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeVersionReport:
        """Get the edge version report.

        GET /api/v2/telephony/providers/edges/edgeversionreport
        OAuth Scopes: telephony, telephony:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-edgeversionreport
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/edgeversionreport',
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_expired(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExpiredEdgeListing:
        """List of edges more than 4 edge versions behind the latest software.

        GET /api/v2/telephony/providers/edges/expired
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): internal:edge:view, telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-expired
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/expired',
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_extensionpools(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExtensionPoolEntityListing:
        """Get a listing of extension pools

        GET /api/v2/telephony/providers/edges/extensionpools
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:extensionPool:view
        Query params: pageSize, pageNumber, sortBy, number, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensionpools
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/extensionpools',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_extensionpools(
        self,
        *,
        body: _schemas.ExtensionPool | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExtensionPool:
        """Create a new extension pool

        POST /api/v2/telephony/providers/edges/extensionpools
        OAuth Scopes: telephony
        Permissions (ALL): telephony:extensionPool:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-extensionpools
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/extensionpools',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_extensionpools_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExtensionPoolDivisionViewEntityListing:
        """Get a pageable list of basic extension pool objects filterable by query parameters.

        GET /api/v2/telephony/providers/edges/extensionpools/divisionviews
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:extensionPool:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensionpools-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/extensionpools/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_extensionpool(
        self,
        *,
        extension_pool_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExtensionPool:
        """Get an extension pool by ID

        GET /api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:extensionPool:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensionpools--extensionPoolId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}',
            path_params={'extensionPoolId': extension_pool_id},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_extensionpool(
        self,
        *,
        extension_pool_id: str,
        body: _schemas.ExtensionPool | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExtensionPool:
        """Update an extension pool by ID

        PUT /api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}
        OAuth Scopes: telephony
        Permissions (ALL): telephony:extensionPool:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-extensionpools--extensionPoolId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}',
            path_params={'extensionPoolId': extension_pool_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edges_extensionpool(
        self,
        *,
        extension_pool_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an extension pool by ID

        DELETE /api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}
        OAuth Scopes: telephony
        Permissions (ALL): telephony:extensionPool:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-extensionpools--extensionPoolId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}',
            path_params={'extensionPoolId': extension_pool_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_extensions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExtensionEntityListing:
        """Get a listing of extensions

        GET /api/v2/telephony/providers/edges/extensions
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:extensionPool:view
        Query params: pageSize, pageNumber, sortBy, sortOrder, number
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/extensions',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_extension(
        self,
        *,
        extension_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Extension:
        """Get an extension by ID.

        GET /api/v2/telephony/providers/edges/extensions/{extensionId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:extensionPool:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensions--extensionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/extensions/{extensionId}',
            path_params={'extensionId': extension_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_linebasesettings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LineBaseEntityListing:
        """Get a listing of line base settings objects

        GET /api/v2/telephony/providers/edges/linebasesettings
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageNumber, pageSize, sortBy, sortOrder, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-linebasesettings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/linebasesettings',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_linebasesetting(
        self,
        *,
        line_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LineBase:
        """Get a line base settings object by ID

        GET /api/v2/telephony/providers/edges/linebasesettings/{lineBaseId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-linebasesettings--lineBaseId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/linebasesettings/{lineBaseId}',
            path_params={'lineBaseId': line_base_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_lines(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LineEntityListing:
        """Get a list of Lines

        GET /api/v2/telephony/providers/edges/lines
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, name, sortBy, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-lines
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/lines',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_lines_template(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Line:
        """Get a Line instance template based on a Line Base Settings object. This object can then be modified and saved as a new Line instance

        GET /api/v2/telephony/providers/edges/lines/template
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: lineBaseSettingsId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-lines-template
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/lines/template',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_line(
        self,
        *,
        line_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Line:
        """Get a Line by ID

        GET /api/v2/telephony/providers/edges/lines/{lineId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-lines--lineId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/lines/{lineId}',
            path_params={'lineId': line_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_logicalinterfaces(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogicalInterfaceEntityListing:
        """Get edge logical interfaces.

        GET /api/v2/telephony/providers/edges/logicalinterfaces
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: edgeIds, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-logicalinterfaces
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/logicalinterfaces',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_metrics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.EdgeMetrics]:
        """Get the metrics for a list of edges.

        GET /api/v2/telephony/providers/edges/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: edgeIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-metrics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/metrics',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_outboundroutes(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundRouteEntityListing:
        """Get outbound routes

        GET /api/v2/telephony/providers/edges/outboundroutes
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, name, site.id, externalTrunkBases.ids, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-outboundroutes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/outboundroutes',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_phonebasesettings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneBaseEntityListing:
        """Get a list of Phone Base Settings objects

        GET /api/v2/telephony/providers/edges/phonebasesettings
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, sortBy, sortOrder, expand, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phonebasesettings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phonebasesettings',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_phonebasesettings(
        self,
        *,
        body: _schemas.PhoneBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneBase:
        """Create a new Phone Base Settings object

        POST /api/v2/telephony/providers/edges/phonebasesettings
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-phonebasesettings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/phonebasesettings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_phonebasesettings_availablemetabases(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneMetaBaseEntityListing:
        """Get a list of available makes and models to create a new Phone Base Settings

        GET /api/v2/telephony/providers/edges/phonebasesettings/availablemetabases
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phonebasesettings-availablemetabases
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phonebasesettings/availablemetabases',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_phonebasesettings_template(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneBase:
        """Get a Phone Base Settings instance template from a given make and model. This object can then be modified and saved as a new Phone Base Settings instance

        GET /api/v2/telephony/providers/edges/phonebasesettings/template
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: phoneMetabaseId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phonebasesettings-template
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phonebasesettings/template',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_phonebasesetting(
        self,
        *,
        phone_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneBase:
        """Get a Phone Base Settings object by ID

        GET /api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phonebasesettings--phoneBaseId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}',
            path_params={'phoneBaseId': phone_base_id},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_phonebasesetting(
        self,
        *,
        phone_base_id: str,
        body: _schemas.PhoneBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneBase:
        """Update a Phone Base Settings by ID

        PUT /api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-phonebasesettings--phoneBaseId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}',
            path_params={'phoneBaseId': phone_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edges_phonebasesetting(
        self,
        *,
        phone_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Phone Base Settings by ID

        DELETE /api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-phonebasesettings--phoneBaseId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}',
            path_params={'phoneBaseId': phone_base_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_phones(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneEntityListing:
        """Get a list of Phone Instances. A maximum of 10,000 results is returned when filtering the results or sorting by a field other than the ID. Sorting by only the ID has no result limit. Each filter supports a wildcard, *, as a value to search for partial values.

        GET /api/v2/telephony/providers/edges/phones
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageNumber, pageSize, sortBy, sortOrder, site.id, webRtcUser.id, phoneBaseSettings.id, lines.loggedInUser.id, lines.defaultForUser.id, phone_hardwareId, lines.id, lines.name, name, status.operationalStatus, secondaryStatus.operationalStatus, expand, fields
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phones
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phones',
            query=query,
            query_collection_formats={'expand': 'multi', 'fields': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_phones(
        self,
        *,
        body: _schemas.Phone | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Phone:
        """Create a new Phone

        POST /api/v2/telephony/providers/edges/phones
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-phones
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/phones',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_phones_reboot(
        self,
        *,
        body: _schemas.PhonesReboot | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Reboot Multiple Phones

        POST /api/v2/telephony/providers/edges/phones/reboot
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-phones-reboot
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/phones/reboot',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_phones_template(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Phone:
        """Get a Phone instance template based on a Phone Base Settings object. This object can then be modified and saved as a new Phone instance

        GET /api/v2/telephony/providers/edges/phones/template
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: phoneBaseSettingsId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phones-template
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phones/template',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_phone(
        self,
        *,
        phone_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Phone:
        """Get a Phone by ID

        GET /api/v2/telephony/providers/edges/phones/{phoneId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phones--phoneId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phones/{phoneId}',
            path_params={'phoneId': phone_id},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_phone(
        self,
        *,
        phone_id: str,
        body: _schemas.Phone | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Phone:
        """Update a Phone by ID

        PUT /api/v2/telephony/providers/edges/phones/{phoneId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-phones--phoneId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/phones/{phoneId}',
            path_params={'phoneId': phone_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edges_phone(
        self,
        *,
        phone_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Phone by ID

        DELETE /api/v2/telephony/providers/edges/phones/{phoneId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-phones--phoneId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/phones/{phoneId}',
            path_params={'phoneId': phone_id},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_phone_reboot(
        self,
        *,
        phone_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Reboot a Phone

        POST /api/v2/telephony/providers/edges/phones/{phoneId}/reboot
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-phones--phoneId--reboot
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/phones/{phoneId}/reboot',
            path_params={'phoneId': phone_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_physicalinterfaces(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhysicalInterfaceEntityListing:
        """Get physical interfaces for edges.

        GET /api/v2/telephony/providers/edges/physicalinterfaces
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: edgeIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-physicalinterfaces
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/physicalinterfaces',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_sites(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SiteEntityListing:
        """Get the list of Sites.

        GET /api/v2/telephony/providers/edges/sites
        OAuth Scopes: telephony, telephony:readonly
        Query params: pageSize, pageNumber, sortBy, sortOrder, name, location.id, managed, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_sites(
        self,
        *,
        body: _schemas.Site | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Site:
        """Create a Site.

        POST /api/v2/telephony/providers/edges/sites
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-sites
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/sites',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_sites_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SitesSearchResponse:
        """Search sites using the q64 value returned from a previous search

        GET /api/v2/telephony/providers/edges/sites/search
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all, telephony:sites:view
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites-search
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_sites_search(
        self,
        *,
        body: _schemas.SiteSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SitesSearchResponse:
        """Search sites

        POST /api/v2/telephony/providers/edges/sites/search
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all, telephony:sites:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-sites-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/sites/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_site(
        self,
        *,
        site_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Site:
        """Get a Site by ID.

        GET /api/v2/telephony/providers/edges/sites/{siteId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all, telephony:sites:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}',
            path_params={'siteId': site_id},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_site(
        self,
        *,
        site_id: str,
        body: _schemas.Site | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Site:
        """Update a Site by ID.

        PUT /api/v2/telephony/providers/edges/sites/{siteId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-sites--siteId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/sites/{siteId}',
            path_params={'siteId': site_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edges_site(
        self,
        *,
        site_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Site by ID

        DELETE /api/v2/telephony/providers/edges/sites/{siteId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-sites--siteId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/sites/{siteId}',
            path_params={'siteId': site_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_site_numberplans(
        self,
        *,
        site_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.NumberPlan]:
        """Get the list of Number Plans for this Site. Only fetches the first 200 records.

        GET /api/v2/telephony/providers/edges/sites/{siteId}/numberplans
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--numberplans
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/numberplans',
            path_params={'siteId': site_id},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_site_numberplans(
        self,
        *,
        site_id: str,
        body: list[_schemas.NumberPlan] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.NumberPlan]:
        """Update the list of Number Plans. A user can update maximum 200 number plans at a time.

        PUT /api/v2/telephony/providers/edges/sites/{siteId}/numberplans
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-sites--siteId--numberplans
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/numberplans',
            path_params={'siteId': site_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_site_numberplans_classifications(
        self,
        *,
        site_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[str]:
        """Get a list of Classifications for this Site

        GET /api/v2/telephony/providers/edges/sites/{siteId}/numberplans/classifications
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: classification
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--numberplans-classifications
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/numberplans/classifications',
            path_params={'siteId': site_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_site_numberplan(
        self,
        *,
        site_id: str,
        number_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NumberPlan:
        """Get a Number Plan by ID.

        GET /api/v2/telephony/providers/edges/sites/{siteId}/numberplans/{numberPlanId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--numberplans--numberPlanId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/numberplans/{numberPlanId}',
            path_params={'siteId': site_id, 'numberPlanId': number_plan_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_site_outboundroutes(
        self,
        *,
        site_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundRouteBaseEntityListing:
        """Get outbound routes

        GET /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, name, externalTrunkBases.ids, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--outboundroutes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes',
            path_params={'siteId': site_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_site_outboundroutes(
        self,
        *,
        site_id: str,
        body: _schemas.OutboundRouteBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundRouteBase:
        """Create outbound route

        POST /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-sites--siteId--outboundroutes
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes',
            path_params={'siteId': site_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_site_outboundroute(
        self,
        *,
        site_id: str,
        outbound_route_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundRouteBase:
        """Get an outbound route

        GET /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--outboundroutes--outboundRouteId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}',
            path_params={'siteId': site_id, 'outboundRouteId': outbound_route_id},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_site_outboundroute(
        self,
        *,
        site_id: str,
        outbound_route_id: str,
        body: _schemas.OutboundRouteBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundRouteBase:
        """Update outbound route

        PUT /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-sites--siteId--outboundroutes--outboundRouteId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}',
            path_params={'siteId': site_id, 'outboundRouteId': outbound_route_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edges_site_outboundroute(
        self,
        *,
        site_id: str,
        outbound_route_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Outbound Route

        DELETE /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-sites--siteId--outboundroutes--outboundRouteId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}',
            path_params={'siteId': site_id, 'outboundRouteId': outbound_route_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_site_siteconnections(
        self,
        *,
        site_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SiteConnections:
        """Get site connections for a site.

        GET /api/v2/telephony/providers/edges/sites/{siteId}/siteconnections
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all, telephony:sites:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--siteconnections
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/siteconnections',
            path_params={'siteId': site_id},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_site_siteconnections(
        self,
        *,
        site_id: str,
        body: _schemas.SiteConnections | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SiteConnections:
        """Update site connections for a site.

        PUT /api/v2/telephony/providers/edges/sites/{siteId}/siteconnections
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-sites--siteId--siteconnections
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/siteconnections',
            path_params={'siteId': site_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_telephony_providers_edges_site_siteconnections(
        self,
        *,
        site_id: str,
        body: _schemas.DisableSiteConnectionsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SiteConnections:
        """Disable site connections for a site.

        PATCH /api/v2/telephony/providers/edges/sites/{siteId}/siteconnections
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-telephony-providers-edges-sites--siteId--siteconnections
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/siteconnections',
            path_params={'siteId': site_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_timezones(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeZoneEntityListing:
        """Get a list of Edge-compatible time zones

        GET /api/v2/telephony/providers/edges/timezones
        OAuth Scopes: telephony, telephony:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-timezones
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/timezones',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_trunkbasesettings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBaseEntityListing:
        """Get Trunk Base Settings listing

        GET /api/v2/telephony/providers/edges/trunkbasesettings
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageNumber, pageSize, sortBy, sortOrder, recordingEnabled, ignoreHidden, managed, expand, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunkbasesettings',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_trunkbasesettings(
        self,
        *,
        body: _schemas.TrunkBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBase:
        """Create a Trunk Base Settings object

        POST /api/v2/telephony/providers/edges/trunkbasesettings
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-trunkbasesettings
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/trunkbasesettings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_trunkbasesettings_availablemetabases(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkMetabaseEntityListing:
        """Get a list of available makes and models to create a new Trunk Base Settings

        GET /api/v2/telephony/providers/edges/trunkbasesettings/availablemetabases
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: type, pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings-availablemetabases
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/availablemetabases',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_trunkbasesettings_search(
        self,
        *,
        body: _schemas.TelephonySearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBasesSearchResponse:
        """Search Trunk Base Settings

        POST /api/v2/telephony/providers/edges/trunkbasesettings/search
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-trunkbasesettings-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_trunkbasesettings_site_site_id(
        self,
        *,
        site_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBaseEntityListing:
        """Get Trunk Base Settings listing for site

        GET /api/v2/telephony/providers/edges/trunkbasesettings/site/{siteId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageNumber, pageSize, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings-site--siteId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/site/{siteId}',
            path_params={'siteId': site_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_trunkbasesettings_template(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBase:
        """Get a Trunk Base Settings instance template from a given make and model. This object can then be modified and saved as a new Trunk Base Settings instance

        GET /api/v2/telephony/providers/edges/trunkbasesettings/template
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: trunkMetabaseId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings-template
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/template',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_trunkbasesetting(
        self,
        *,
        trunk_base_settings_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBase:
        """Get a Trunk Base Settings object by ID

        GET /api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: ignoreHidden
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings--trunkBaseSettingsId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}',
            path_params={'trunkBaseSettingsId': trunk_base_settings_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edges_trunkbasesetting(
        self,
        *,
        trunk_base_settings_id: str,
        body: _schemas.TrunkBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBase:
        """Update a Trunk Base Settings object by ID

        PUT /api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-trunkbasesettings--trunkBaseSettingsId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}',
            path_params={'trunkBaseSettingsId': trunk_base_settings_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edges_trunkbasesetting(
        self,
        *,
        trunk_base_settings_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Trunk Base Settings object by ID

        DELETE /api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-trunkbasesettings--trunkBaseSettingsId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}',
            path_params={'trunkBaseSettingsId': trunk_base_settings_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_trunks(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkEntityListing:
        """Get the list of available trunks.

        GET /api/v2/telephony/providers/edges/trunks
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageNumber, pageSize, sortBy, sortOrder, edge.id, trunkBase.id, trunkType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunks
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunks',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_trunks_metrics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.TrunkMetrics]:
        """Get the metrics for a list of trunks.

        GET /api/v2/telephony/providers/edges/trunks/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: trunkIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunks-metrics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunks/metrics',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edges_trunks_search(
        self,
        *,
        body: _schemas.TelephonySearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkInstanceSearchResponse:
        """Search for trunks

        POST /api/v2/telephony/providers/edges/trunks/search
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-trunks-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/trunks/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_trunk(
        self,
        *,
        trunk_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trunk:
        """Get a Trunk by ID

        GET /api/v2/telephony/providers/edges/trunks/{trunkId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunks--trunkId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunks/{trunkId}',
            path_params={'trunkId': trunk_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_trunk_metrics(
        self,
        *,
        trunk_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkMetrics:
        """Get the trunk metrics.

        GET /api/v2/telephony/providers/edges/trunks/{trunkId}/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunks--trunkId--metrics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunks/{trunkId}/metrics',
            path_params={'trunkId': trunk_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edges_trunkswithrecording(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkRecordingEnabledCount:
        """Get Counts of trunks that have recording disabled or enabled

        GET /api/v2/telephony/providers/edges/trunkswithrecording
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): recording:retentionPolicy:view, telephony:plugin:all
        Query params: trunkType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkswithrecording
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunkswithrecording',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge(
        self,
        *,
        edge_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Edge:
        """Get edge.

        GET /api/v2/telephony/providers/edges/{edgeId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}',
            path_params={'edgeId': edge_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edge(
        self,
        *,
        edge_id: str,
        body: _schemas.Edge | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Edge:
        """Update a edge.

        PUT /api/v2/telephony/providers/edges/{edgeId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges--edgeId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/{edgeId}',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edge(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a edge.

        DELETE /api/v2/telephony/providers/edges/{edgeId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges--edgeId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/{edgeId}',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_diagnostic_nslookup(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnosticResponse:
        """Get networking-related information from an Edge for a target IP or host.

        GET /api/v2/telephony/providers/edges/{edgeId}/diagnostic/nslookup
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--diagnostic-nslookup
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/nslookup',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edge_diagnostic_nslookup(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeNetworkDiagnosticRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnostic:
        """Nslookup request command to collect networking-related information from an Edge for a target IP or host.

        POST /api/v2/telephony/providers/edges/{edgeId}/diagnostic/nslookup
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--diagnostic-nslookup
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/nslookup',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_diagnostic_ping(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnosticResponse:
        """Get networking-related information from an Edge for a target IP or host.

        GET /api/v2/telephony/providers/edges/{edgeId}/diagnostic/ping
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--diagnostic-ping
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/ping',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edge_diagnostic_ping(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeNetworkDiagnosticRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnostic:
        """Ping Request command to collect networking-related information from an Edge for a target IP or host.

        POST /api/v2/telephony/providers/edges/{edgeId}/diagnostic/ping
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--diagnostic-ping
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/ping',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_diagnostic_route(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnosticResponse:
        """Get networking-related information from an Edge for a target IP or host.

        GET /api/v2/telephony/providers/edges/{edgeId}/diagnostic/route
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--diagnostic-route
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/route',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edge_diagnostic_route(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeNetworkDiagnosticRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnostic:
        """Route request command to collect networking-related information from an Edge for a target IP or host.

        POST /api/v2/telephony/providers/edges/{edgeId}/diagnostic/route
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--diagnostic-route
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/route',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_diagnostic_tracepath(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnosticResponse:
        """Get networking-related information from an Edge for a target IP or host.

        GET /api/v2/telephony/providers/edges/{edgeId}/diagnostic/tracepath
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--diagnostic-tracepath
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/tracepath',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edge_diagnostic_tracepath(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeNetworkDiagnosticRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnostic:
        """Tracepath request command to collect networking-related information from an Edge for a target IP or host.

        POST /api/v2/telephony/providers/edges/{edgeId}/diagnostic/tracepath
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--diagnostic-tracepath
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/tracepath',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_logicalinterfaces(
        self,
        *,
        edge_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogicalInterfaceEntityListing:
        """Get edge logical interfaces.

        GET /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--logicalinterfaces
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces',
            path_params={'edgeId': edge_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edge_logicalinterfaces(
        self,
        *,
        edge_id: str,
        body: _schemas.DomainLogicalInterface | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainLogicalInterface:
        """Create an edge logical interface.

        POST /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--logicalinterfaces
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_logicalinterface(
        self,
        *,
        edge_id: str,
        interface_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainLogicalInterface:
        """Get an edge logical interface

        GET /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--logicalinterfaces--interfaceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}',
            path_params={'edgeId': edge_id, 'interfaceId': interface_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_providers_edge_logicalinterface(
        self,
        *,
        edge_id: str,
        interface_id: str,
        body: _schemas.DomainLogicalInterface | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainLogicalInterface:
        """Update an edge logical interface.

        PUT /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges--edgeId--logicalinterfaces--interfaceId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}',
            path_params={'edgeId': edge_id, 'interfaceId': interface_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edge_logicalinterface(
        self,
        *,
        edge_id: str,
        interface_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete an edge logical interface

        DELETE /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges--edgeId--logicalinterfaces--interfaceId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}',
            path_params={'edgeId': edge_id, 'interfaceId': interface_id},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edge_logs_jobs(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeLogsJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeLogsJobResponse:
        """Create a job to upload a list of Edge logs.

        POST /api/v2/telephony/providers/edges/{edgeId}/logs/jobs
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--logs-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/logs/jobs',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_logs_job(
        self,
        *,
        edge_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeLogsJob | None:
        """Get an Edge logs job.

        GET /api/v2/telephony/providers/edges/{edgeId}/logs/jobs/{jobId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--logs-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/logs/jobs/{jobId}',
            path_params={'edgeId': edge_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edge_logs_job_upload(
        self,
        *,
        edge_id: str,
        job_id: str,
        body: _schemas.EdgeLogsJobUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Request that the specified fileIds be uploaded from the Edge.

        POST /api/v2/telephony/providers/edges/{edgeId}/logs/jobs/{jobId}/upload
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--logs-jobs--jobId--upload
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/logs/jobs/{jobId}/upload',
            path_params={'edgeId': edge_id, 'jobId': job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_metrics(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeMetrics:
        """Get the edge metrics.

        GET /api/v2/telephony/providers/edges/{edgeId}/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--metrics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/metrics',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edge_offlineconfiguration(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeOfflineConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeOfflineConfigurationResponse:
        """Create a file that can be used to configure a hardware Edge's settings.

        POST /api/v2/telephony/providers/edges/{edgeId}/offlineconfiguration
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--offlineconfiguration
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/offlineconfiguration',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_physicalinterfaces(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhysicalInterfaceEntityListing:
        """Retrieve a list of all configured physical interfaces from a specific edge.

        GET /api/v2/telephony/providers/edges/{edgeId}/physicalinterfaces
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--physicalinterfaces
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/physicalinterfaces',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_physicalinterface(
        self,
        *,
        edge_id: str,
        interface_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainPhysicalInterface:
        """Get edge physical interface.

        GET /api/v2/telephony/providers/edges/{edgeId}/physicalinterfaces/{interfaceId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--physicalinterfaces--interfaceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/physicalinterfaces/{interfaceId}',
            path_params={'edgeId': edge_id, 'interfaceId': interface_id},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edge_reboot(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeRebootParameters | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Reboot an Edge

        POST /api/v2/telephony/providers/edges/{edgeId}/reboot
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--reboot
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/reboot',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_setuppackage(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VmPairingInfo:
        """Get the setup package for a locally deployed edge device. This is needed to complete the setup process for the virtual edge.

        GET /api/v2/telephony/providers/edges/{edgeId}/setuppackage
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--setuppackage
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/setuppackage',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_softwareupdate(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEdgeSoftwareUpdateDto:
        """Gets software update status information about any edge.

        GET /api/v2/telephony/providers/edges/{edgeId}/softwareupdate
        OAuth Scopes: telephony, telephony:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--softwareupdate
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/softwareupdate',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edge_softwareupdate(
        self,
        *,
        edge_id: str,
        body: _schemas.DomainEdgeSoftwareUpdateDto | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEdgeSoftwareUpdateDto:
        """Starts a software update for this edge.

        POST /api/v2/telephony/providers/edges/{edgeId}/softwareupdate
        OAuth Scopes: telephony
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--softwareupdate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/softwareupdate',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_providers_edge_softwareupdate(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Cancels any in-progress update for this edge.

        DELETE /api/v2/telephony/providers/edges/{edgeId}/softwareupdate
        OAuth Scopes: telephony
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges--edgeId--softwareupdate
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/{edgeId}/softwareupdate',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_softwareversions(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEdgeSoftwareVersionDtoEntityListing:
        """Gets all the available software versions for this edge.

        GET /api/v2/telephony/providers/edges/{edgeId}/softwareversions
        OAuth Scopes: telephony, telephony:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--softwareversions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/softwareversions',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edge_statuscode(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeServiceStateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Take an Edge in or out of service

        POST /api/v2/telephony/providers/edges/{edgeId}/statuscode
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--statuscode
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/statuscode',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_providers_edge_trunks(
        self,
        *,
        edge_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkEntityListing:
        """Get the list of available trunks for the given Edge.

        GET /api/v2/telephony/providers/edges/{edgeId}/trunks
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageNumber, pageSize, sortBy, sortOrder, trunkBase.id, trunkType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--trunks
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/trunks',
            path_params={'edgeId': edge_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_providers_edge_unpair(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Unpair an Edge

        POST /api/v2/telephony/providers/edges/{edgeId}/unpair
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--unpair
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/unpair',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_trunkbasesettings_metrics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBaseMetricsEntityListing:
        """Get the trunkbase metrics for the specified ids.

        GET /api/v2/telephony/trunkbasesettings/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-trunkbasesettings-metrics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/trunkbasesettings/metrics',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_trunkbasesetting_metrics(
        self,
        *,
        trunk_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBaseMetrics:
        """Get the trunkbase metrics.

        GET /api/v2/telephony/trunkbasesettings/{trunkBaseId}/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-trunkbasesettings--trunkBaseId--metrics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/trunkbasesettings/{trunkBaseId}/metrics',
            path_params={'trunkBaseId': trunk_base_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncTelephonyProvidersEdgeApi:
    """Asynchronous Telephony Providers Edge API (129 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_telephony_providers_edges(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeEntityListing:
        """Get the list of edges.

        GET /api/v2/telephony/providers/edges
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, name, site.id, edgeGroup.id, sortBy, managed, showCloudMedia
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges(
        self,
        *,
        body: _schemas.Edge | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Edge:
        """Create an edge.

        POST /api/v2/telephony/providers/edges
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_addressvalidation(
        self,
        *,
        body: _schemas.ValidateAddressRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ValidateAddressResponse:
        """Validates a street address

        POST /api/v2/telephony/providers/edges/addressvalidation
        OAuth Scopes: telephony
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-addressvalidation
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/addressvalidation',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_alertablepresences(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AlertablePresences:
        """Get the list alertable presences. The 'type' query parameter can be used to If there are any overrides, this is the list of overrides; if there are no overrides, it is the default list.

        GET /api/v2/telephony/providers/edges/alertablepresences
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:alertablePresences:view
        Query params: type
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-alertablepresences
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/alertablepresences',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_alertablepresences(
        self,
        *,
        body: _schemas.AlertablePresences | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Creates or updates alertable presences overrides.

        PUT /api/v2/telephony/providers/edges/alertablepresences
        OAuth Scopes: telephony
        Permissions (ANY): telephony:alertablePresences:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-alertablepresences
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/alertablepresences',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edges_alertablepresences(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes alertable presences overrides.

        DELETE /api/v2/telephony/providers/edges/alertablepresences
        OAuth Scopes: telephony
        Permissions (ANY): telephony:alertablePresences:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-alertablepresences
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/alertablepresences',
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_certificateauthorities(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CertificateAuthorityEntityListing:
        """Get the list of certificate authorities.

        GET /api/v2/telephony/providers/edges/certificateauthorities
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-certificateauthorities
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/certificateauthorities',
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_certificateauthorities(
        self,
        *,
        body: _schemas.DomainCertificateAuthority | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainCertificateAuthority:
        """Create a certificate authority.

        POST /api/v2/telephony/providers/edges/certificateauthorities
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-certificateauthorities
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/certificateauthorities',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_certificateauthority(
        self,
        *,
        certificate_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainCertificateAuthority:
        """Get a certificate authority.

        GET /api/v2/telephony/providers/edges/certificateauthorities/{certificateId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-certificateauthorities--certificateId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/certificateauthorities/{certificateId}',
            path_params={'certificateId': certificate_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_certificateauthority(
        self,
        *,
        certificate_id: str,
        body: _schemas.DomainCertificateAuthority | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainCertificateAuthority:
        """Update a certificate authority.

        PUT /api/v2/telephony/providers/edges/certificateauthorities/{certificateId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-certificateauthorities--certificateId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/certificateauthorities/{certificateId}',
            path_params={'certificateId': certificate_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edges_certificateauthority(
        self,
        *,
        certificate_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a certificate authority.

        DELETE /api/v2/telephony/providers/edges/certificateauthorities/{certificateId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-certificateauthorities--certificateId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/certificateauthorities/{certificateId}',
            path_params={'certificateId': certificate_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_didpools(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DIDPoolEntityListing:
        """Get a listing of DID Pools

        GET /api/v2/telephony/providers/edges/didpools
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, sortBy, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-didpools
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/didpools',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_didpools(
        self,
        *,
        body: _schemas.DIDPool | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DIDPool:
        """Create a new DID pool

        POST /api/v2/telephony/providers/edges/didpools
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-didpools
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/didpools',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_didpools_dids(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DIDNumberEntityListing:
        """Get a listing of unassigned and/or assigned numbers in a set of DID Pools.

        GET /api/v2/telephony/providers/edges/didpools/dids
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: type, id, numberMatch, pageSize, pageNumber, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-didpools-dids
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/didpools/dids',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_didpool(
        self,
        *,
        did_pool_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DIDPool:
        """Get a DID Pool by ID.

        GET /api/v2/telephony/providers/edges/didpools/{didPoolId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-didpools--didPoolId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/didpools/{didPoolId}',
            path_params={'didPoolId': did_pool_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_didpool(
        self,
        *,
        did_pool_id: str,
        body: _schemas.DIDPool | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DIDPool:
        """Update a DID Pool by ID.

        PUT /api/v2/telephony/providers/edges/didpools/{didPoolId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-didpools--didPoolId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/didpools/{didPoolId}',
            path_params={'didPoolId': did_pool_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edges_didpool(
        self,
        *,
        did_pool_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a DID Pool by ID.

        DELETE /api/v2/telephony/providers/edges/didpools/{didPoolId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-didpools--didPoolId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/didpools/{didPoolId}',
            path_params={'didPoolId': did_pool_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_dids(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DIDEntityListing:
        """Get a listing of DIDs

        GET /api/v2/telephony/providers/edges/dids
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, sortBy, sortOrder, phoneNumber, owner.id, didPool.id, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-dids
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/dids',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_did(
        self,
        *,
        did_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DID:
        """Get a DID by ID.

        GET /api/v2/telephony/providers/edges/dids/{didId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-dids--didId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/dids/{didId}',
            path_params={'didId': did_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_edgegroups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeGroupEntityListing:
        """Get the list of edge groups.

        GET /api/v2/telephony/providers/edges/edgegroups
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, name, sortBy, managed
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-edgegroups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/edgegroups',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_edgegroups(
        self,
        *,
        body: _schemas.EdgeGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeGroup:
        """Create an edge group.

        POST /api/v2/telephony/providers/edges/edgegroups
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-edgegroups
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/edgegroups',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_edgegroup(
        self,
        *,
        edge_group_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeGroup:
        """Get edge group.

        GET /api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-edgegroups--edgeGroupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}',
            path_params={'edgeGroupId': edge_group_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_edgegroup(
        self,
        *,
        edge_group_id: str,
        body: _schemas.EdgeGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeGroup:
        """Update an edge group.

        PUT /api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-edgegroups--edgeGroupId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}',
            path_params={'edgeGroupId': edge_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edges_edgegroup(
        self,
        *,
        edge_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an edge group.

        DELETE /api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-edgegroups--edgeGroupId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/edgegroups/{edgeGroupId}',
            path_params={'edgeGroupId': edge_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_edgegroup_edgetrunkbase(
        self,
        *,
        edgegroup_id: str,
        edgetrunkbase_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeTrunkBase:
        """Gets the edge trunk base associated with the edge group

        GET /api/v2/telephony/providers/edges/edgegroups/{edgegroupId}/edgetrunkbases/{edgetrunkbaseId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-edgegroups--edgegroupId--edgetrunkbases--edgetrunkbaseId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/edgegroups/{edgegroupId}/edgetrunkbases/{edgetrunkbaseId}',
            path_params={'edgegroupId': edgegroup_id, 'edgetrunkbaseId': edgetrunkbase_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_edgegroup_edgetrunkbase(
        self,
        *,
        edgegroup_id: str,
        edgetrunkbase_id: str,
        body: _schemas.EdgeTrunkBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeTrunkBase:
        """Update the edge trunk base associated with the edge group

        PUT /api/v2/telephony/providers/edges/edgegroups/{edgegroupId}/edgetrunkbases/{edgetrunkbaseId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-edgegroups--edgegroupId--edgetrunkbases--edgetrunkbaseId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/edgegroups/{edgegroupId}/edgetrunkbases/{edgetrunkbaseId}',
            path_params={'edgegroupId': edgegroup_id, 'edgetrunkbaseId': edgetrunkbase_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_edgeversionreport(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeVersionReport:
        """Get the edge version report.

        GET /api/v2/telephony/providers/edges/edgeversionreport
        OAuth Scopes: telephony, telephony:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-edgeversionreport
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/edgeversionreport',
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_expired(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExpiredEdgeListing:
        """List of edges more than 4 edge versions behind the latest software.

        GET /api/v2/telephony/providers/edges/expired
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): internal:edge:view, telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-expired
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/expired',
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_extensionpools(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExtensionPoolEntityListing:
        """Get a listing of extension pools

        GET /api/v2/telephony/providers/edges/extensionpools
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:extensionPool:view
        Query params: pageSize, pageNumber, sortBy, number, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensionpools
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/extensionpools',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_extensionpools(
        self,
        *,
        body: _schemas.ExtensionPool | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExtensionPool:
        """Create a new extension pool

        POST /api/v2/telephony/providers/edges/extensionpools
        OAuth Scopes: telephony
        Permissions (ALL): telephony:extensionPool:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-extensionpools
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/extensionpools',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_extensionpools_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExtensionPoolDivisionViewEntityListing:
        """Get a pageable list of basic extension pool objects filterable by query parameters.

        GET /api/v2/telephony/providers/edges/extensionpools/divisionviews
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:extensionPool:search
        Query params: pageNumber, pageSize, sortBy, sortOrder, id, name, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensionpools-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/extensionpools/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_extensionpool(
        self,
        *,
        extension_pool_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExtensionPool:
        """Get an extension pool by ID

        GET /api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:extensionPool:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensionpools--extensionPoolId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}',
            path_params={'extensionPoolId': extension_pool_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_extensionpool(
        self,
        *,
        extension_pool_id: str,
        body: _schemas.ExtensionPool | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExtensionPool:
        """Update an extension pool by ID

        PUT /api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}
        OAuth Scopes: telephony
        Permissions (ALL): telephony:extensionPool:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-extensionpools--extensionPoolId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}',
            path_params={'extensionPoolId': extension_pool_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edges_extensionpool(
        self,
        *,
        extension_pool_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an extension pool by ID

        DELETE /api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}
        OAuth Scopes: telephony
        Permissions (ALL): telephony:extensionPool:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-extensionpools--extensionPoolId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/extensionpools/{extensionPoolId}',
            path_params={'extensionPoolId': extension_pool_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_extensions(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExtensionEntityListing:
        """Get a listing of extensions

        GET /api/v2/telephony/providers/edges/extensions
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:extensionPool:view
        Query params: pageSize, pageNumber, sortBy, sortOrder, number
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/extensions',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_extension(
        self,
        *,
        extension_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Extension:
        """Get an extension by ID.

        GET /api/v2/telephony/providers/edges/extensions/{extensionId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:extensionPool:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-extensions--extensionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/extensions/{extensionId}',
            path_params={'extensionId': extension_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_linebasesettings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LineBaseEntityListing:
        """Get a listing of line base settings objects

        GET /api/v2/telephony/providers/edges/linebasesettings
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageNumber, pageSize, sortBy, sortOrder, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-linebasesettings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/linebasesettings',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_linebasesetting(
        self,
        *,
        line_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LineBase:
        """Get a line base settings object by ID

        GET /api/v2/telephony/providers/edges/linebasesettings/{lineBaseId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-linebasesettings--lineBaseId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/linebasesettings/{lineBaseId}',
            path_params={'lineBaseId': line_base_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_lines(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LineEntityListing:
        """Get a list of Lines

        GET /api/v2/telephony/providers/edges/lines
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, name, sortBy, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-lines
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/lines',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_lines_template(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Line:
        """Get a Line instance template based on a Line Base Settings object. This object can then be modified and saved as a new Line instance

        GET /api/v2/telephony/providers/edges/lines/template
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: lineBaseSettingsId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-lines-template
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/lines/template',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_line(
        self,
        *,
        line_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Line:
        """Get a Line by ID

        GET /api/v2/telephony/providers/edges/lines/{lineId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-lines--lineId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/lines/{lineId}',
            path_params={'lineId': line_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_logicalinterfaces(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogicalInterfaceEntityListing:
        """Get edge logical interfaces.

        GET /api/v2/telephony/providers/edges/logicalinterfaces
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: edgeIds, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-logicalinterfaces
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/logicalinterfaces',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_metrics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.EdgeMetrics]:
        """Get the metrics for a list of edges.

        GET /api/v2/telephony/providers/edges/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: edgeIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-metrics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/metrics',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_outboundroutes(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundRouteEntityListing:
        """Get outbound routes

        GET /api/v2/telephony/providers/edges/outboundroutes
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, name, site.id, externalTrunkBases.ids, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-outboundroutes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/outboundroutes',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_phonebasesettings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneBaseEntityListing:
        """Get a list of Phone Base Settings objects

        GET /api/v2/telephony/providers/edges/phonebasesettings
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, sortBy, sortOrder, expand, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phonebasesettings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phonebasesettings',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_phonebasesettings(
        self,
        *,
        body: _schemas.PhoneBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneBase:
        """Create a new Phone Base Settings object

        POST /api/v2/telephony/providers/edges/phonebasesettings
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-phonebasesettings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/phonebasesettings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_phonebasesettings_availablemetabases(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneMetaBaseEntityListing:
        """Get a list of available makes and models to create a new Phone Base Settings

        GET /api/v2/telephony/providers/edges/phonebasesettings/availablemetabases
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phonebasesettings-availablemetabases
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phonebasesettings/availablemetabases',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_phonebasesettings_template(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneBase:
        """Get a Phone Base Settings instance template from a given make and model. This object can then be modified and saved as a new Phone Base Settings instance

        GET /api/v2/telephony/providers/edges/phonebasesettings/template
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: phoneMetabaseId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phonebasesettings-template
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phonebasesettings/template',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_phonebasesetting(
        self,
        *,
        phone_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneBase:
        """Get a Phone Base Settings object by ID

        GET /api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phonebasesettings--phoneBaseId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}',
            path_params={'phoneBaseId': phone_base_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_phonebasesetting(
        self,
        *,
        phone_base_id: str,
        body: _schemas.PhoneBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneBase:
        """Update a Phone Base Settings by ID

        PUT /api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-phonebasesettings--phoneBaseId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}',
            path_params={'phoneBaseId': phone_base_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edges_phonebasesetting(
        self,
        *,
        phone_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Phone Base Settings by ID

        DELETE /api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-phonebasesettings--phoneBaseId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/phonebasesettings/{phoneBaseId}',
            path_params={'phoneBaseId': phone_base_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_phones(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhoneEntityListing:
        """Get a list of Phone Instances. A maximum of 10,000 results is returned when filtering the results or sorting by a field other than the ID. Sorting by only the ID has no result limit. Each filter supports a wildcard, *, as a value to search for partial values.

        GET /api/v2/telephony/providers/edges/phones
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageNumber, pageSize, sortBy, sortOrder, site.id, webRtcUser.id, phoneBaseSettings.id, lines.loggedInUser.id, lines.defaultForUser.id, phone_hardwareId, lines.id, lines.name, name, status.operationalStatus, secondaryStatus.operationalStatus, expand, fields
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phones
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phones',
            query=query,
            query_collection_formats={'expand': 'multi', 'fields': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_phones(
        self,
        *,
        body: _schemas.Phone | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Phone:
        """Create a new Phone

        POST /api/v2/telephony/providers/edges/phones
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-phones
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/phones',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_phones_reboot(
        self,
        *,
        body: _schemas.PhonesReboot | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Reboot Multiple Phones

        POST /api/v2/telephony/providers/edges/phones/reboot
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-phones-reboot
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/phones/reboot',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_phones_template(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Phone:
        """Get a Phone instance template based on a Phone Base Settings object. This object can then be modified and saved as a new Phone instance

        GET /api/v2/telephony/providers/edges/phones/template
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: phoneBaseSettingsId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phones-template
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phones/template',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_phone(
        self,
        *,
        phone_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Phone:
        """Get a Phone by ID

        GET /api/v2/telephony/providers/edges/phones/{phoneId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-phones--phoneId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/phones/{phoneId}',
            path_params={'phoneId': phone_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_phone(
        self,
        *,
        phone_id: str,
        body: _schemas.Phone | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Phone:
        """Update a Phone by ID

        PUT /api/v2/telephony/providers/edges/phones/{phoneId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-phones--phoneId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/phones/{phoneId}',
            path_params={'phoneId': phone_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edges_phone(
        self,
        *,
        phone_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Phone by ID

        DELETE /api/v2/telephony/providers/edges/phones/{phoneId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-phones--phoneId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/phones/{phoneId}',
            path_params={'phoneId': phone_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_phone_reboot(
        self,
        *,
        phone_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Reboot a Phone

        POST /api/v2/telephony/providers/edges/phones/{phoneId}/reboot
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-phones--phoneId--reboot
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/phones/{phoneId}/reboot',
            path_params={'phoneId': phone_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_physicalinterfaces(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhysicalInterfaceEntityListing:
        """Get physical interfaces for edges.

        GET /api/v2/telephony/providers/edges/physicalinterfaces
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: edgeIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-physicalinterfaces
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/physicalinterfaces',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_sites(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SiteEntityListing:
        """Get the list of Sites.

        GET /api/v2/telephony/providers/edges/sites
        OAuth Scopes: telephony, telephony:readonly
        Query params: pageSize, pageNumber, sortBy, sortOrder, name, location.id, managed, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_sites(
        self,
        *,
        body: _schemas.Site | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Site:
        """Create a Site.

        POST /api/v2/telephony/providers/edges/sites
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-sites
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/sites',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_sites_search(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SitesSearchResponse:
        """Search sites using the q64 value returned from a previous search

        GET /api/v2/telephony/providers/edges/sites/search
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all, telephony:sites:view
        Query params: q64, expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites-search
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/search',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_sites_search(
        self,
        *,
        body: _schemas.SiteSearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SitesSearchResponse:
        """Search sites

        POST /api/v2/telephony/providers/edges/sites/search
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all, telephony:sites:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-sites-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/sites/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_site(
        self,
        *,
        site_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Site:
        """Get a Site by ID.

        GET /api/v2/telephony/providers/edges/sites/{siteId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all, telephony:sites:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}',
            path_params={'siteId': site_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_site(
        self,
        *,
        site_id: str,
        body: _schemas.Site | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Site:
        """Update a Site by ID.

        PUT /api/v2/telephony/providers/edges/sites/{siteId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-sites--siteId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/sites/{siteId}',
            path_params={'siteId': site_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edges_site(
        self,
        *,
        site_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Site by ID

        DELETE /api/v2/telephony/providers/edges/sites/{siteId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-sites--siteId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/sites/{siteId}',
            path_params={'siteId': site_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_site_numberplans(
        self,
        *,
        site_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.NumberPlan]:
        """Get the list of Number Plans for this Site. Only fetches the first 200 records.

        GET /api/v2/telephony/providers/edges/sites/{siteId}/numberplans
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--numberplans
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/numberplans',
            path_params={'siteId': site_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_site_numberplans(
        self,
        *,
        site_id: str,
        body: list[_schemas.NumberPlan] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.NumberPlan]:
        """Update the list of Number Plans. A user can update maximum 200 number plans at a time.

        PUT /api/v2/telephony/providers/edges/sites/{siteId}/numberplans
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-sites--siteId--numberplans
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/numberplans',
            path_params={'siteId': site_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_site_numberplans_classifications(
        self,
        *,
        site_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[str]:
        """Get a list of Classifications for this Site

        GET /api/v2/telephony/providers/edges/sites/{siteId}/numberplans/classifications
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: classification
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--numberplans-classifications
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/numberplans/classifications',
            path_params={'siteId': site_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_site_numberplan(
        self,
        *,
        site_id: str,
        number_plan_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NumberPlan:
        """Get a Number Plan by ID.

        GET /api/v2/telephony/providers/edges/sites/{siteId}/numberplans/{numberPlanId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--numberplans--numberPlanId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/numberplans/{numberPlanId}',
            path_params={'siteId': site_id, 'numberPlanId': number_plan_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_site_outboundroutes(
        self,
        *,
        site_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundRouteBaseEntityListing:
        """Get outbound routes

        GET /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageSize, pageNumber, name, externalTrunkBases.ids, sortBy
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--outboundroutes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes',
            path_params={'siteId': site_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_site_outboundroutes(
        self,
        *,
        site_id: str,
        body: _schemas.OutboundRouteBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundRouteBase:
        """Create outbound route

        POST /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-sites--siteId--outboundroutes
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes',
            path_params={'siteId': site_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_site_outboundroute(
        self,
        *,
        site_id: str,
        outbound_route_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundRouteBase:
        """Get an outbound route

        GET /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--outboundroutes--outboundRouteId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}',
            path_params={'siteId': site_id, 'outboundRouteId': outbound_route_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_site_outboundroute(
        self,
        *,
        site_id: str,
        outbound_route_id: str,
        body: _schemas.OutboundRouteBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundRouteBase:
        """Update outbound route

        PUT /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-sites--siteId--outboundroutes--outboundRouteId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}',
            path_params={'siteId': site_id, 'outboundRouteId': outbound_route_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edges_site_outboundroute(
        self,
        *,
        site_id: str,
        outbound_route_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Outbound Route

        DELETE /api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-sites--siteId--outboundroutes--outboundRouteId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/outboundroutes/{outboundRouteId}',
            path_params={'siteId': site_id, 'outboundRouteId': outbound_route_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_site_siteconnections(
        self,
        *,
        site_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SiteConnections:
        """Get site connections for a site.

        GET /api/v2/telephony/providers/edges/sites/{siteId}/siteconnections
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all, telephony:sites:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-sites--siteId--siteconnections
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/siteconnections',
            path_params={'siteId': site_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_site_siteconnections(
        self,
        *,
        site_id: str,
        body: _schemas.SiteConnections | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SiteConnections:
        """Update site connections for a site.

        PUT /api/v2/telephony/providers/edges/sites/{siteId}/siteconnections
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-sites--siteId--siteconnections
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/siteconnections',
            path_params={'siteId': site_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_telephony_providers_edges_site_siteconnections(
        self,
        *,
        site_id: str,
        body: _schemas.DisableSiteConnectionsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SiteConnections:
        """Disable site connections for a site.

        PATCH /api/v2/telephony/providers/edges/sites/{siteId}/siteconnections
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-telephony-providers-edges-sites--siteId--siteconnections
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/telephony/providers/edges/sites/{siteId}/siteconnections',
            path_params={'siteId': site_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_timezones(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeZoneEntityListing:
        """Get a list of Edge-compatible time zones

        GET /api/v2/telephony/providers/edges/timezones
        OAuth Scopes: telephony, telephony:readonly
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-timezones
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/timezones',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_trunkbasesettings(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBaseEntityListing:
        """Get Trunk Base Settings listing

        GET /api/v2/telephony/providers/edges/trunkbasesettings
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageNumber, pageSize, sortBy, sortOrder, recordingEnabled, ignoreHidden, managed, expand, name
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunkbasesettings',
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_trunkbasesettings(
        self,
        *,
        body: _schemas.TrunkBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBase:
        """Create a Trunk Base Settings object

        POST /api/v2/telephony/providers/edges/trunkbasesettings
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-trunkbasesettings
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/trunkbasesettings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_trunkbasesettings_availablemetabases(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkMetabaseEntityListing:
        """Get a list of available makes and models to create a new Trunk Base Settings

        GET /api/v2/telephony/providers/edges/trunkbasesettings/availablemetabases
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: type, pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings-availablemetabases
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/availablemetabases',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_trunkbasesettings_search(
        self,
        *,
        body: _schemas.TelephonySearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBasesSearchResponse:
        """Search Trunk Base Settings

        POST /api/v2/telephony/providers/edges/trunkbasesettings/search
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-trunkbasesettings-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_trunkbasesettings_site_site_id(
        self,
        *,
        site_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBaseEntityListing:
        """Get Trunk Base Settings listing for site

        GET /api/v2/telephony/providers/edges/trunkbasesettings/site/{siteId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageNumber, pageSize, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings-site--siteId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/site/{siteId}',
            path_params={'siteId': site_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_trunkbasesettings_template(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBase:
        """Get a Trunk Base Settings instance template from a given make and model. This object can then be modified and saved as a new Trunk Base Settings instance

        GET /api/v2/telephony/providers/edges/trunkbasesettings/template
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: trunkMetabaseId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings-template
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/template',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_trunkbasesetting(
        self,
        *,
        trunk_base_settings_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBase:
        """Get a Trunk Base Settings object by ID

        GET /api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: ignoreHidden
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkbasesettings--trunkBaseSettingsId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}',
            path_params={'trunkBaseSettingsId': trunk_base_settings_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edges_trunkbasesetting(
        self,
        *,
        trunk_base_settings_id: str,
        body: _schemas.TrunkBase | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBase:
        """Update a Trunk Base Settings object by ID

        PUT /api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges-trunkbasesettings--trunkBaseSettingsId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}',
            path_params={'trunkBaseSettingsId': trunk_base_settings_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edges_trunkbasesetting(
        self,
        *,
        trunk_base_settings_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Trunk Base Settings object by ID

        DELETE /api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges-trunkbasesettings--trunkBaseSettingsId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/trunkbasesettings/{trunkBaseSettingsId}',
            path_params={'trunkBaseSettingsId': trunk_base_settings_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_trunks(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkEntityListing:
        """Get the list of available trunks.

        GET /api/v2/telephony/providers/edges/trunks
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageNumber, pageSize, sortBy, sortOrder, edge.id, trunkBase.id, trunkType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunks
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunks',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_trunks_metrics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.TrunkMetrics]:
        """Get the metrics for a list of trunks.

        GET /api/v2/telephony/providers/edges/trunks/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: trunkIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunks-metrics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunks/metrics',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edges_trunks_search(
        self,
        *,
        body: _schemas.TelephonySearchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkInstanceSearchResponse:
        """Search for trunks

        POST /api/v2/telephony/providers/edges/trunks/search
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges-trunks-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/trunks/search',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_trunk(
        self,
        *,
        trunk_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Trunk:
        """Get a Trunk by ID

        GET /api/v2/telephony/providers/edges/trunks/{trunkId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunks--trunkId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunks/{trunkId}',
            path_params={'trunkId': trunk_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_trunk_metrics(
        self,
        *,
        trunk_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkMetrics:
        """Get the trunk metrics.

        GET /api/v2/telephony/providers/edges/trunks/{trunkId}/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunks--trunkId--metrics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunks/{trunkId}/metrics',
            path_params={'trunkId': trunk_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edges_trunkswithrecording(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkRecordingEnabledCount:
        """Get Counts of trunks that have recording disabled or enabled

        GET /api/v2/telephony/providers/edges/trunkswithrecording
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): recording:retentionPolicy:view, telephony:plugin:all
        Query params: trunkType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges-trunkswithrecording
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/trunkswithrecording',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge(
        self,
        *,
        edge_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Edge:
        """Get edge.

        GET /api/v2/telephony/providers/edges/{edgeId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}',
            path_params={'edgeId': edge_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edge(
        self,
        *,
        edge_id: str,
        body: _schemas.Edge | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Edge:
        """Update a edge.

        PUT /api/v2/telephony/providers/edges/{edgeId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges--edgeId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/{edgeId}',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edge(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a edge.

        DELETE /api/v2/telephony/providers/edges/{edgeId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges--edgeId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/{edgeId}',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_diagnostic_nslookup(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnosticResponse:
        """Get networking-related information from an Edge for a target IP or host.

        GET /api/v2/telephony/providers/edges/{edgeId}/diagnostic/nslookup
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--diagnostic-nslookup
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/nslookup',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edge_diagnostic_nslookup(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeNetworkDiagnosticRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnostic:
        """Nslookup request command to collect networking-related information from an Edge for a target IP or host.

        POST /api/v2/telephony/providers/edges/{edgeId}/diagnostic/nslookup
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--diagnostic-nslookup
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/nslookup',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_diagnostic_ping(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnosticResponse:
        """Get networking-related information from an Edge for a target IP or host.

        GET /api/v2/telephony/providers/edges/{edgeId}/diagnostic/ping
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--diagnostic-ping
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/ping',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edge_diagnostic_ping(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeNetworkDiagnosticRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnostic:
        """Ping Request command to collect networking-related information from an Edge for a target IP or host.

        POST /api/v2/telephony/providers/edges/{edgeId}/diagnostic/ping
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--diagnostic-ping
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/ping',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_diagnostic_route(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnosticResponse:
        """Get networking-related information from an Edge for a target IP or host.

        GET /api/v2/telephony/providers/edges/{edgeId}/diagnostic/route
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--diagnostic-route
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/route',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edge_diagnostic_route(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeNetworkDiagnosticRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnostic:
        """Route request command to collect networking-related information from an Edge for a target IP or host.

        POST /api/v2/telephony/providers/edges/{edgeId}/diagnostic/route
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--diagnostic-route
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/route',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_diagnostic_tracepath(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnosticResponse:
        """Get networking-related information from an Edge for a target IP or host.

        GET /api/v2/telephony/providers/edges/{edgeId}/diagnostic/tracepath
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--diagnostic-tracepath
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/tracepath',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edge_diagnostic_tracepath(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeNetworkDiagnosticRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeNetworkDiagnostic:
        """Tracepath request command to collect networking-related information from an Edge for a target IP or host.

        POST /api/v2/telephony/providers/edges/{edgeId}/diagnostic/tracepath
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--diagnostic-tracepath
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/diagnostic/tracepath',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_logicalinterfaces(
        self,
        *,
        edge_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LogicalInterfaceEntityListing:
        """Get edge logical interfaces.

        GET /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--logicalinterfaces
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces',
            path_params={'edgeId': edge_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edge_logicalinterfaces(
        self,
        *,
        edge_id: str,
        body: _schemas.DomainLogicalInterface | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainLogicalInterface:
        """Create an edge logical interface.

        POST /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--logicalinterfaces
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_logicalinterface(
        self,
        *,
        edge_id: str,
        interface_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainLogicalInterface:
        """Get an edge logical interface

        GET /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: expand
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--logicalinterfaces--interfaceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}',
            path_params={'edgeId': edge_id, 'interfaceId': interface_id},
            query=query,
            query_collection_formats={'expand': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_providers_edge_logicalinterface(
        self,
        *,
        edge_id: str,
        interface_id: str,
        body: _schemas.DomainLogicalInterface | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainLogicalInterface:
        """Update an edge logical interface.

        PUT /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-providers-edges--edgeId--logicalinterfaces--interfaceId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}',
            path_params={'edgeId': edge_id, 'interfaceId': interface_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edge_logicalinterface(
        self,
        *,
        edge_id: str,
        interface_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete an edge logical interface

        DELETE /api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges--edgeId--logicalinterfaces--interfaceId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/{edgeId}/logicalinterfaces/{interfaceId}',
            path_params={'edgeId': edge_id, 'interfaceId': interface_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edge_logs_jobs(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeLogsJobRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeLogsJobResponse:
        """Create a job to upload a list of Edge logs.

        POST /api/v2/telephony/providers/edges/{edgeId}/logs/jobs
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--logs-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/logs/jobs',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_logs_job(
        self,
        *,
        edge_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeLogsJob | None:
        """Get an Edge logs job.

        GET /api/v2/telephony/providers/edges/{edgeId}/logs/jobs/{jobId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--logs-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/logs/jobs/{jobId}',
            path_params={'edgeId': edge_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edge_logs_job_upload(
        self,
        *,
        edge_id: str,
        job_id: str,
        body: _schemas.EdgeLogsJobUploadRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Request that the specified fileIds be uploaded from the Edge.

        POST /api/v2/telephony/providers/edges/{edgeId}/logs/jobs/{jobId}/upload
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--logs-jobs--jobId--upload
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/logs/jobs/{jobId}/upload',
            path_params={'edgeId': edge_id, 'jobId': job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_metrics(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeMetrics:
        """Get the edge metrics.

        GET /api/v2/telephony/providers/edges/{edgeId}/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--metrics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/metrics',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edge_offlineconfiguration(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeOfflineConfiguration | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EdgeOfflineConfigurationResponse:
        """Create a file that can be used to configure a hardware Edge's settings.

        POST /api/v2/telephony/providers/edges/{edgeId}/offlineconfiguration
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--offlineconfiguration
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/offlineconfiguration',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_physicalinterfaces(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PhysicalInterfaceEntityListing:
        """Retrieve a list of all configured physical interfaces from a specific edge.

        GET /api/v2/telephony/providers/edges/{edgeId}/physicalinterfaces
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--physicalinterfaces
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/physicalinterfaces',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_physicalinterface(
        self,
        *,
        edge_id: str,
        interface_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainPhysicalInterface:
        """Get edge physical interface.

        GET /api/v2/telephony/providers/edges/{edgeId}/physicalinterfaces/{interfaceId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--physicalinterfaces--interfaceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/physicalinterfaces/{interfaceId}',
            path_params={'edgeId': edge_id, 'interfaceId': interface_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edge_reboot(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeRebootParameters | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Reboot an Edge

        POST /api/v2/telephony/providers/edges/{edgeId}/reboot
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--reboot
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/reboot',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_setuppackage(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.VmPairingInfo:
        """Get the setup package for a locally deployed edge device. This is needed to complete the setup process for the virtual edge.

        GET /api/v2/telephony/providers/edges/{edgeId}/setuppackage
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--setuppackage
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/setuppackage',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_softwareupdate(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEdgeSoftwareUpdateDto:
        """Gets software update status information about any edge.

        GET /api/v2/telephony/providers/edges/{edgeId}/softwareupdate
        OAuth Scopes: telephony, telephony:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--softwareupdate
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/softwareupdate',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edge_softwareupdate(
        self,
        *,
        edge_id: str,
        body: _schemas.DomainEdgeSoftwareUpdateDto | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEdgeSoftwareUpdateDto:
        """Starts a software update for this edge.

        POST /api/v2/telephony/providers/edges/{edgeId}/softwareupdate
        OAuth Scopes: telephony
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--softwareupdate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/softwareupdate',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_providers_edge_softwareupdate(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Cancels any in-progress update for this edge.

        DELETE /api/v2/telephony/providers/edges/{edgeId}/softwareupdate
        OAuth Scopes: telephony
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-providers-edges--edgeId--softwareupdate
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/providers/edges/{edgeId}/softwareupdate',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_softwareversions(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEdgeSoftwareVersionDtoEntityListing:
        """Gets all the available software versions for this edge.

        GET /api/v2/telephony/providers/edges/{edgeId}/softwareversions
        OAuth Scopes: telephony, telephony:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--softwareversions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/softwareversions',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edge_statuscode(
        self,
        *,
        edge_id: str,
        body: _schemas.EdgeServiceStateRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Take an Edge in or out of service

        POST /api/v2/telephony/providers/edges/{edgeId}/statuscode
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--statuscode
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/statuscode',
            path_params={'edgeId': edge_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_providers_edge_trunks(
        self,
        *,
        edge_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkEntityListing:
        """Get the list of available trunks for the given Edge.

        GET /api/v2/telephony/providers/edges/{edgeId}/trunks
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: pageNumber, pageSize, sortBy, sortOrder, trunkBase.id, trunkType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-providers-edges--edgeId--trunks
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/providers/edges/{edgeId}/trunks',
            path_params={'edgeId': edge_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_providers_edge_unpair(
        self,
        *,
        edge_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Unpair an Edge

        POST /api/v2/telephony/providers/edges/{edgeId}/unpair
        OAuth Scopes: telephony
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-providers-edges--edgeId--unpair
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/providers/edges/{edgeId}/unpair',
            path_params={'edgeId': edge_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_trunkbasesettings_metrics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBaseMetricsEntityListing:
        """Get the trunkbase metrics for the specified ids.

        GET /api/v2/telephony/trunkbasesettings/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Query params: ids
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-trunkbasesettings-metrics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/trunkbasesettings/metrics',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_trunkbasesetting_metrics(
        self,
        *,
        trunk_base_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TrunkBaseMetrics:
        """Get the trunkbase metrics.

        GET /api/v2/telephony/trunkbasesettings/{trunkBaseId}/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-trunkbasesettings--trunkBaseId--metrics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/trunkbasesettings/{trunkBaseId}/metrics',
            path_params={'trunkBaseId': trunk_base_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['TelephonyProvidersEdgeApi', 'AsyncTelephonyProvidersEdgeApi']
