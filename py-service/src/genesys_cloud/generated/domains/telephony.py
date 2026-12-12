"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Telephony (telephony) — 32 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class TelephonyApi:
    """Synchronous Telephony API (32 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_telephony_agents_greetings_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfAgentGreeting:
        """Get the agent's own greetings.

        GET /api/v2/telephony/agents/greetings/me
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:selfAgentGreeting:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-agents-greetings-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/agents/greetings/me',
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_agents_greetings_me(
        self,
        *,
        body: _schemas.SelfAgentGreeting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfAgentGreeting:
        """Updates the agent's own greetings.

        PUT /api/v2/telephony/agents/greetings/me
        OAuth Scopes: telephony
        Permissions (ANY): telephony:selfAgentGreeting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-agents-greetings-me
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/agents/greetings/me',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_agent_greetings(
        self,
        *,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentGreeting:
        """Get an agent's greetings.

        GET /api/v2/telephony/agents/{agentId}/greetings
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:otherAgentGreeting:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-agents--agentId--greetings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/agents/{agentId}/greetings',
            path_params={'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_agent_greetings(
        self,
        *,
        agent_id: str,
        body: _schemas.AgentGreeting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentGreeting:
        """Updates an agent's greetings.

        PUT /api/v2/telephony/agents/{agentId}/greetings
        OAuth Scopes: telephony
        Permissions (ANY): telephony:otherAgentGreeting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-agents--agentId--greetings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/agents/{agentId}/greetings',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_calleridgroups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallerIdGroupEntityListing:
        """Lists caller id groups.

        GET /api/v2/telephony/calleridgroups
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:callerIdGroup:view
        Query params: pageSize, pageNumber, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-calleridgroups
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/calleridgroups',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_calleridgroups(
        self,
        *,
        body: _schemas.CallerIdGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallerIdGroup:
        """Creates a caller id group.

        POST /api/v2/telephony/calleridgroups
        OAuth Scopes: telephony
        Permissions (ANY): telephony:callerIdGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-calleridgroups
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/calleridgroups',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_calleridgroups_effective_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OwnedCallerIdPagedEntityListing:
        """Gets current user's effective list of caller ids.

        GET /api/v2/telephony/calleridgroups/effective/me
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:selfCallerIdGroup:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-calleridgroups-effective-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/calleridgroups/effective/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_calleridgroups_search(
        self,
        *,
        body: _schemas.CallerIdGroupSearchRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallerIdGroupsSearchResponse:
        """Searches caller id groups.

        POST /api/v2/telephony/calleridgroups/search
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:callerIdGroup:view
        Query params: divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-calleridgroups-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/calleridgroups/search',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_calleridgroup(
        self,
        *,
        caller_id_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallerIdGroup:
        """Gets a caller id group.

        GET /api/v2/telephony/calleridgroups/{callerIdGroupId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:callerIdGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-calleridgroups--callerIdGroupId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/calleridgroups/{callerIdGroupId}',
            path_params={'callerIdGroupId': caller_id_group_id},
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_calleridgroup(
        self,
        *,
        caller_id_group_id: str,
        body: _schemas.CallerIdGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallerIdGroup:
        """Updates a caller id group.

        PUT /api/v2/telephony/calleridgroups/{callerIdGroupId}
        OAuth Scopes: telephony
        Permissions (ALL): telephony:callerIdGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-calleridgroups--callerIdGroupId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/calleridgroups/{callerIdGroupId}',
            path_params={'callerIdGroupId': caller_id_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_calleridgroup(
        self,
        *,
        caller_id_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a caller id group.

        DELETE /api/v2/telephony/calleridgroups/{callerIdGroupId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:callerIdGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-calleridgroups--callerIdGroupId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/calleridgroups/{callerIdGroupId}',
            path_params={'callerIdGroupId': caller_id_group_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_calls_metrics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationCallMetrics:
        """Get the concurrent call metrics for a given organization.

        GET /api/v2/telephony/calls/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:callMetrics:view
        Query params: metricType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-calls-metrics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/calls/metrics',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_mediaregions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MediaRegions:
        """Retrieve the list of AWS regions media can stream through.

        GET /api/v2/telephony/mediaregions
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-mediaregions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/mediaregions',
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_numbers_routing(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NumberRoutingListing:
        """Get Number Routings by organizationId

        GET /api/v2/telephony/numbers/routing
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:numberRouting:view
        Query params: before, after, pageSize, numberId, activeRoutingOrganizationId, ownerOrganizationId, status
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-numbers-routing
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/numbers/routing',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_numbers_routing(
        self,
        *,
        body: list[_schemas.NumberRoutingRequest] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the routing of numbers for one or multiple organizations

        POST /api/v2/telephony/numbers/routing
        OAuth Scopes: telephony
        Permissions (ALL): telephony:numberRouting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-numbers-routing
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/numbers/routing',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_numbers_routing_all(
        self,
        *,
        body: _schemas.DisasterRecoveryAllRoutingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Re-route all numbers on an organization

        POST /api/v2/telephony/numbers/routing/all
        OAuth Scopes: telephony
        Permissions (ALL): telephony:numberRouting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-numbers-routing-all
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/numbers/routing/all',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_numbers_routing_reset(
        self,
        *,
        body: _schemas.NumberRoutingResetOrganizationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Reset routing for organization

        POST /api/v2/telephony/numbers/routing/reset
        OAuth Scopes: telephony
        Permissions (ALL): telephony:numberRouting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-numbers-routing-reset
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/numbers/routing/reset',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_organization_link(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.OrganizationLinkResponse]:
        """Get organization links

        GET /api/v2/telephony/organization/link
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:organizationLink:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-organization-link
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/organization/link',
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_organization_link(
        self,
        *,
        body: _schemas.CreateOrganizationLink | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationLink:
        """Create a link with an organization

        POST /api/v2/telephony/organization/link
        OAuth Scopes: telephony
        Permissions (ALL): telephony:organizationLink:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-organization-link
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/organization/link',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_telephony_organization_link_approve_requesting_organization_id(
        self,
        *,
        requesting_organization_id: str,
        body: _schemas.OrganizationLinkApprovalRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Approving a requested link

        PATCH /api/v2/telephony/organization/link/approve/{requestingOrganizationId}
        OAuth Scopes: telephony
        Permissions (ALL): telephony:organizationLink:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-telephony-organization-link-approve--requestingOrganizationId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/telephony/organization/link/approve/{requestingOrganizationId}',
            path_params={'requestingOrganizationId': requesting_organization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_organization_link_regions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.RegionResponse]:
        """Get all the replica regions by primary region

        GET /api/v2/telephony/organization/link/regions
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:organizationLink:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-organization-link-regions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/organization/link/regions',
            headers=headers,
            timeout=timeout,
        )

    def delete_telephony_organization_link_target_organization_id(
        self,
        *,
        target_organization_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a link

        DELETE /api/v2/telephony/organization/link/{targetOrganizationId}
        OAuth Scopes: telephony
        Permissions (ALL): telephony:organizationLink:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-organization-link--targetOrganizationId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/telephony/organization/link/{targetOrganizationId}',
            path_params={'targetOrganizationId': target_organization_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_prefixes(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PrefixListing:
        """Get prefixes

        GET /api/v2/telephony/prefixes
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:prefix:view
        Query params: before, after, pageSize, prefix, type
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-prefixes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/prefixes',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_prefixes_bulk(
        self,
        *,
        body: _schemas.BulkPrefixesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkPrefixesResponse:
        """Bulk save prefixes

        POST /api/v2/telephony/prefixes/bulk
        OAuth Scopes: telephony
        Permissions (ALL): telephony:prefix:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-prefixes-bulk
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/prefixes/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_prefixes_simulate_call(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallSimulationResult:
        """Simulate call to test fraud prefix functionality

        GET /api/v2/telephony/prefixes/simulate/call
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:prefix:view
        Query params: number
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-prefixes-simulate-call
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/prefixes/simulate/call',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TelephonySettings:
        """Get the global telephony configuration.

        GET /api/v2/telephony/settings
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/settings',
            headers=headers,
            timeout=timeout,
        )

    def put_telephony_settings(
        self,
        *,
        body: _schemas.TelephonySettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TelephonySettings:
        """Update the global telephony configuration.

        PUT /api/v2/telephony/settings
        OAuth Scopes: telephony
        Permissions (ANY): telephony:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-settings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/telephony/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_sipmessages_conversation(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Callmessage:
        """Get a SIP message.

        GET /api/v2/telephony/sipmessages/conversations/{conversationId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:pcap:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-sipmessages-conversations--conversationId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/sipmessages/conversations/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_sipmessages_conversation_headers(
        self,
        *,
        conversation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Callheader:
        """Get SIP headers.

        GET /api/v2/telephony/sipmessages/conversations/{conversationId}/headers
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:pcap:view
        Query params: keys
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-sipmessages-conversations--conversationId--headers
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/sipmessages/conversations/{conversationId}/headers',
            path_params={'conversationId': conversation_id},
            query=query,
            query_collection_formats={'keys': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_siptraces(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SipSearchResult:
        """Fetch SIP metadata

        GET /api/v2/telephony/siptraces
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:pcap:view
        Query params: callId, toUser, fromUser, conversationId, dateStart, dateEnd
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-siptraces
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/siptraces',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_telephony_siptraces_download(
        self,
        *,
        body: _schemas.SIPSearchPublicRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SipDownloadResponse:
        """Request a download of a pcap file to S3

        POST /api/v2/telephony/siptraces/download
        OAuth Scopes: telephony
        Permissions (ALL): telephony:pcap:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-siptraces-download
        """
        return self._http.request(
            method='POST',
            path='/api/v2/telephony/siptraces/download',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_telephony_siptraces_download_download_id(
        self,
        *,
        download_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SignedUrlResponse:
        """Get signed S3 URL for a pcap download

        GET /api/v2/telephony/siptraces/download/{downloadId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:pcap:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-siptraces-download--downloadId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/telephony/siptraces/download/{downloadId}',
            path_params={'downloadId': download_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncTelephonyApi:
    """Asynchronous Telephony API (32 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_telephony_agents_greetings_me(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfAgentGreeting:
        """Get the agent's own greetings.

        GET /api/v2/telephony/agents/greetings/me
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:selfAgentGreeting:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-agents-greetings-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/agents/greetings/me',
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_agents_greetings_me(
        self,
        *,
        body: _schemas.SelfAgentGreeting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SelfAgentGreeting:
        """Updates the agent's own greetings.

        PUT /api/v2/telephony/agents/greetings/me
        OAuth Scopes: telephony
        Permissions (ANY): telephony:selfAgentGreeting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-agents-greetings-me
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/agents/greetings/me',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_agent_greetings(
        self,
        *,
        agent_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentGreeting:
        """Get an agent's greetings.

        GET /api/v2/telephony/agents/{agentId}/greetings
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:otherAgentGreeting:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-agents--agentId--greetings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/agents/{agentId}/greetings',
            path_params={'agentId': agent_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_agent_greetings(
        self,
        *,
        agent_id: str,
        body: _schemas.AgentGreeting | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentGreeting:
        """Updates an agent's greetings.

        PUT /api/v2/telephony/agents/{agentId}/greetings
        OAuth Scopes: telephony
        Permissions (ANY): telephony:otherAgentGreeting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-agents--agentId--greetings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/agents/{agentId}/greetings',
            path_params={'agentId': agent_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_calleridgroups(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallerIdGroupEntityListing:
        """Lists caller id groups.

        GET /api/v2/telephony/calleridgroups
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:callerIdGroup:view
        Query params: pageSize, pageNumber, divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-calleridgroups
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/calleridgroups',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_calleridgroups(
        self,
        *,
        body: _schemas.CallerIdGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallerIdGroup:
        """Creates a caller id group.

        POST /api/v2/telephony/calleridgroups
        OAuth Scopes: telephony
        Permissions (ANY): telephony:callerIdGroup:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-calleridgroups
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/calleridgroups',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_calleridgroups_effective_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OwnedCallerIdPagedEntityListing:
        """Gets current user's effective list of caller ids.

        GET /api/v2/telephony/calleridgroups/effective/me
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:selfCallerIdGroup:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-calleridgroups-effective-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/calleridgroups/effective/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_calleridgroups_search(
        self,
        *,
        body: _schemas.CallerIdGroupSearchRequest | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallerIdGroupsSearchResponse:
        """Searches caller id groups.

        POST /api/v2/telephony/calleridgroups/search
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:callerIdGroup:view
        Query params: divisionId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-calleridgroups-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/calleridgroups/search',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_calleridgroup(
        self,
        *,
        caller_id_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallerIdGroup:
        """Gets a caller id group.

        GET /api/v2/telephony/calleridgroups/{callerIdGroupId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:callerIdGroup:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-calleridgroups--callerIdGroupId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/calleridgroups/{callerIdGroupId}',
            path_params={'callerIdGroupId': caller_id_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_calleridgroup(
        self,
        *,
        caller_id_group_id: str,
        body: _schemas.CallerIdGroup | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallerIdGroup:
        """Updates a caller id group.

        PUT /api/v2/telephony/calleridgroups/{callerIdGroupId}
        OAuth Scopes: telephony
        Permissions (ALL): telephony:callerIdGroup:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-calleridgroups--callerIdGroupId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/calleridgroups/{callerIdGroupId}',
            path_params={'callerIdGroupId': caller_id_group_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_calleridgroup(
        self,
        *,
        caller_id_group_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes a caller id group.

        DELETE /api/v2/telephony/calleridgroups/{callerIdGroupId}
        OAuth Scopes: telephony
        Permissions (ANY): telephony:callerIdGroup:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-calleridgroups--callerIdGroupId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/calleridgroups/{callerIdGroupId}',
            path_params={'callerIdGroupId': caller_id_group_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_calls_metrics(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationCallMetrics:
        """Get the concurrent call metrics for a given organization.

        GET /api/v2/telephony/calls/metrics
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:callMetrics:view
        Query params: metricType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-calls-metrics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/calls/metrics',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_mediaregions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MediaRegions:
        """Retrieve the list of AWS regions media can stream through.

        GET /api/v2/telephony/mediaregions
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:plugin:all
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-mediaregions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/mediaregions',
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_numbers_routing(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.NumberRoutingListing:
        """Get Number Routings by organizationId

        GET /api/v2/telephony/numbers/routing
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:numberRouting:view
        Query params: before, after, pageSize, numberId, activeRoutingOrganizationId, ownerOrganizationId, status
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-numbers-routing
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/numbers/routing',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_numbers_routing(
        self,
        *,
        body: list[_schemas.NumberRoutingRequest] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the routing of numbers for one or multiple organizations

        POST /api/v2/telephony/numbers/routing
        OAuth Scopes: telephony
        Permissions (ALL): telephony:numberRouting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-numbers-routing
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/numbers/routing',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_numbers_routing_all(
        self,
        *,
        body: _schemas.DisasterRecoveryAllRoutingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Re-route all numbers on an organization

        POST /api/v2/telephony/numbers/routing/all
        OAuth Scopes: telephony
        Permissions (ALL): telephony:numberRouting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-numbers-routing-all
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/numbers/routing/all',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_numbers_routing_reset(
        self,
        *,
        body: _schemas.NumberRoutingResetOrganizationRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Reset routing for organization

        POST /api/v2/telephony/numbers/routing/reset
        OAuth Scopes: telephony
        Permissions (ALL): telephony:numberRouting:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-numbers-routing-reset
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/numbers/routing/reset',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_organization_link(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.OrganizationLinkResponse]:
        """Get organization links

        GET /api/v2/telephony/organization/link
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:organizationLink:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-organization-link
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/organization/link',
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_organization_link(
        self,
        *,
        body: _schemas.CreateOrganizationLink | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OrganizationLink:
        """Create a link with an organization

        POST /api/v2/telephony/organization/link
        OAuth Scopes: telephony
        Permissions (ALL): telephony:organizationLink:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-organization-link
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/organization/link',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_telephony_organization_link_approve_requesting_organization_id(
        self,
        *,
        requesting_organization_id: str,
        body: _schemas.OrganizationLinkApprovalRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Approving a requested link

        PATCH /api/v2/telephony/organization/link/approve/{requestingOrganizationId}
        OAuth Scopes: telephony
        Permissions (ALL): telephony:organizationLink:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-telephony-organization-link-approve--requestingOrganizationId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/telephony/organization/link/approve/{requestingOrganizationId}',
            path_params={'requestingOrganizationId': requesting_organization_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_organization_link_regions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.RegionResponse]:
        """Get all the replica regions by primary region

        GET /api/v2/telephony/organization/link/regions
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:organizationLink:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-organization-link-regions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/organization/link/regions',
            headers=headers,
            timeout=timeout,
        )

    async def delete_telephony_organization_link_target_organization_id(
        self,
        *,
        target_organization_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a link

        DELETE /api/v2/telephony/organization/link/{targetOrganizationId}
        OAuth Scopes: telephony
        Permissions (ALL): telephony:organizationLink:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-telephony-organization-link--targetOrganizationId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/telephony/organization/link/{targetOrganizationId}',
            path_params={'targetOrganizationId': target_organization_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_prefixes(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PrefixListing:
        """Get prefixes

        GET /api/v2/telephony/prefixes
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:prefix:view
        Query params: before, after, pageSize, prefix, type
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-prefixes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/prefixes',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_prefixes_bulk(
        self,
        *,
        body: _schemas.BulkPrefixesRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.BulkPrefixesResponse:
        """Bulk save prefixes

        POST /api/v2/telephony/prefixes/bulk
        OAuth Scopes: telephony
        Permissions (ALL): telephony:prefix:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-prefixes-bulk
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/prefixes/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_prefixes_simulate_call(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallSimulationResult:
        """Simulate call to test fraud prefix functionality

        GET /api/v2/telephony/prefixes/simulate/call
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:prefix:view
        Query params: number
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-prefixes-simulate-call
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/prefixes/simulate/call',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TelephonySettings:
        """Get the global telephony configuration.

        GET /api/v2/telephony/settings
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ANY): telephony:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/settings',
            headers=headers,
            timeout=timeout,
        )

    async def put_telephony_settings(
        self,
        *,
        body: _schemas.TelephonySettings | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TelephonySettings:
        """Update the global telephony configuration.

        PUT /api/v2/telephony/settings
        OAuth Scopes: telephony
        Permissions (ANY): telephony:settings:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-telephony-settings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/telephony/settings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_sipmessages_conversation(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Callmessage:
        """Get a SIP message.

        GET /api/v2/telephony/sipmessages/conversations/{conversationId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:pcap:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-sipmessages-conversations--conversationId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/sipmessages/conversations/{conversationId}',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_sipmessages_conversation_headers(
        self,
        *,
        conversation_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Callheader:
        """Get SIP headers.

        GET /api/v2/telephony/sipmessages/conversations/{conversationId}/headers
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:pcap:view
        Query params: keys
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-sipmessages-conversations--conversationId--headers
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/sipmessages/conversations/{conversationId}/headers',
            path_params={'conversationId': conversation_id},
            query=query,
            query_collection_formats={'keys': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_siptraces(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SipSearchResult:
        """Fetch SIP metadata

        GET /api/v2/telephony/siptraces
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:pcap:view
        Query params: callId, toUser, fromUser, conversationId, dateStart, dateEnd
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-siptraces
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/siptraces',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_telephony_siptraces_download(
        self,
        *,
        body: _schemas.SIPSearchPublicRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SipDownloadResponse:
        """Request a download of a pcap file to S3

        POST /api/v2/telephony/siptraces/download
        OAuth Scopes: telephony
        Permissions (ALL): telephony:pcap:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-telephony-siptraces-download
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/telephony/siptraces/download',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_telephony_siptraces_download_download_id(
        self,
        *,
        download_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SignedUrlResponse:
        """Get signed S3 URL for a pcap download

        GET /api/v2/telephony/siptraces/download/{downloadId}
        OAuth Scopes: telephony, telephony:readonly
        Permissions (ALL): telephony:pcap:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-telephony-siptraces-download--downloadId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/telephony/siptraces/download/{downloadId}',
            path_params={'downloadId': download_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['TelephonyApi', 'AsyncTelephonyApi']
