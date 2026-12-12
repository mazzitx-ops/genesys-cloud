"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Outbound (outbound) — 180 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class OutboundApi:
    """Synchronous Outbound API (180 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_outbound_attemptlimits(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AttemptLimitsEntityListing:
        """Query attempt limits list

        GET /api/v2/outbound/attemptlimits
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:attemptLimits:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-attemptlimits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/attemptlimits',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_attemptlimits(
        self,
        *,
        body: _schemas.AttemptLimits | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AttemptLimits:
        """Create attempt limits

        POST /api/v2/outbound/attemptlimits
        OAuth Scopes: outbound
        Permissions (ANY): outbound:attemptLimits:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-attemptlimits
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/attemptlimits',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_attemptlimit(
        self,
        *,
        attempt_limits_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AttemptLimits:
        """Get attempt limits

        GET /api/v2/outbound/attemptlimits/{attemptLimitsId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:attemptLimits:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-attemptlimits--attemptLimitsId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/attemptlimits/{attemptLimitsId}',
            path_params={'attemptLimitsId': attempt_limits_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_attemptlimit(
        self,
        *,
        attempt_limits_id: str,
        body: _schemas.AttemptLimits | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AttemptLimits:
        """Update attempt limits

        PUT /api/v2/outbound/attemptlimits/{attemptLimitsId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:attemptLimits:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-attemptlimits--attemptLimitsId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/attemptlimits/{attemptLimitsId}',
            path_params={'attemptLimitsId': attempt_limits_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_attemptlimit(
        self,
        *,
        attempt_limits_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete attempt limits

        DELETE /api/v2/outbound/attemptlimits/{attemptLimitsId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:attemptLimits:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-attemptlimits--attemptLimitsId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/attemptlimits/{attemptLimitsId}',
            path_params={'attemptLimitsId': attempt_limits_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_callabletimesets(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallableTimeSetEntityListing:
        """Query callable time set list

        GET /api/v2/outbound/callabletimesets
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:callableTimeSet:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-callabletimesets
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/callabletimesets',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_callabletimesets(
        self,
        *,
        body: _schemas.CallableTimeSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallableTimeSet:
        """Create callable time set

        POST /api/v2/outbound/callabletimesets
        OAuth Scopes: outbound
        Permissions (ANY): outbound:callableTimeSet:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-callabletimesets
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/callabletimesets',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_callabletimeset(
        self,
        *,
        callable_time_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallableTimeSet:
        """Get callable time set

        GET /api/v2/outbound/callabletimesets/{callableTimeSetId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:callableTimeSet:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-callabletimesets--callableTimeSetId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/callabletimesets/{callableTimeSetId}',
            path_params={'callableTimeSetId': callable_time_set_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_callabletimeset(
        self,
        *,
        callable_time_set_id: str,
        body: _schemas.CallableTimeSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallableTimeSet:
        """Update callable time set

        PUT /api/v2/outbound/callabletimesets/{callableTimeSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:callableTimeSet:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-callabletimesets--callableTimeSetId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/callabletimesets/{callableTimeSetId}',
            path_params={'callableTimeSetId': callable_time_set_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_callabletimeset(
        self,
        *,
        callable_time_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete callable time set

        DELETE /api/v2/outbound/callabletimesets/{callableTimeSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:callableTimeSet:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-callabletimesets--callableTimeSetId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/callabletimesets/{callableTimeSetId}',
            path_params={'callableTimeSetId': callable_time_set_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_callanalysisresponsesets(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseSetEntityListing:
        """Query a list of dialer call analysis response sets.

        GET /api/v2/outbound/callanalysisresponsesets
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:responseSet:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-callanalysisresponsesets
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/callanalysisresponsesets',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_callanalysisresponsesets(
        self,
        *,
        body: _schemas.ResponseSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseSet:
        """Create a dialer call analysis response set.

        POST /api/v2/outbound/callanalysisresponsesets
        OAuth Scopes: outbound
        Permissions (ANY): outbound:responseSet:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-callanalysisresponsesets
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/callanalysisresponsesets',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_callanalysisresponseset(
        self,
        *,
        call_analysis_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseSet:
        """Get a dialer call analysis response set.

        GET /api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:responseSet:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-callanalysisresponsesets--callAnalysisSetId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}',
            path_params={'callAnalysisSetId': call_analysis_set_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_callanalysisresponseset(
        self,
        *,
        call_analysis_set_id: str,
        body: _schemas.ResponseSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseSet:
        """Update a dialer call analysis response set.

        PUT /api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:responseSet:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-callanalysisresponsesets--callAnalysisSetId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}',
            path_params={'callAnalysisSetId': call_analysis_set_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_callanalysisresponseset(
        self,
        *,
        call_analysis_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a dialer call analysis response set.

        DELETE /api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:responseSet:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-callanalysisresponsesets--callAnalysisSetId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}',
            path_params={'callAnalysisSetId': call_analysis_set_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaignrules(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignRuleEntityListing:
        """Query Campaign Rule list

        GET /api/v2/outbound/campaignrules
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignRule:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaignrules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaignrules',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_campaignrules(
        self,
        *,
        body: _schemas.CampaignRule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignRule:
        """Create Campaign Rule

        POST /api/v2/outbound/campaignrules
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaignrules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/campaignrules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaignrule(
        self,
        *,
        campaign_rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignRule:
        """Get Campaign Rule

        GET /api/v2/outbound/campaignrules/{campaignRuleId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignRule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaignrules--campaignRuleId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaignrules/{campaignRuleId}',
            path_params={'campaignRuleId': campaign_rule_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_campaignrule(
        self,
        *,
        campaign_rule_id: str,
        body: _schemas.CampaignRule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignRule:
        """Update Campaign Rule

        PUT /api/v2/outbound/campaignrules/{campaignRuleId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-campaignrules--campaignRuleId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/campaignrules/{campaignRuleId}',
            path_params={'campaignRuleId': campaign_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_campaignrule(
        self,
        *,
        campaign_rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Campaign Rule

        DELETE /api/v2/outbound/campaignrules/{campaignRuleId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignRule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-campaignrules--campaignRuleId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/campaignrules/{campaignRuleId}',
            path_params={'campaignRuleId': campaign_rule_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaigns(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignEntityListing:
        """Query a list of dialer campaigns.

        GET /api/v2/outbound/campaigns
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Query params: pageSize, pageNumber, filterType, name, id, contactListId, dncListIds, distributionQueueId, edgeGroupId, callAnalysisResponseSetId, divisionId, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_campaigns(
        self,
        *,
        body: _schemas.Campaign | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Campaign:
        """Create a campaign.

        POST /api/v2/outbound/campaigns
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:add
        Query params: useMaxCallsPerAgentDecimal
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaigns_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonCampaignEntityListing:
        """Query across all types of campaigns by division

        GET /api/v2/outbound/campaigns/all
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view, outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
        Query params: pageSize, pageNumber, id, name, divisionId, mediaType, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns-all
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/all',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi', 'mediaType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaigns_all_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonCampaignDivisionViewEntityListing:
        """Query across all types of campaigns

        GET /api/v2/outbound/campaigns/all/divisionviews
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:search, outbound:emailCampaign:search, outbound:messagingCampaign:search, outbound:whatsAppCampaign:search
        Query params: pageSize, pageNumber, id, name, divisionId, mediaType, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns-all-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/all/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi', 'mediaType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaigns_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignDivisionViewListing:
        """Query a list of basic Campaign information objects

        GET /api/v2/outbound/campaigns/divisionviews
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:campaign:search
        Query params: pageSize, pageNumber, filterType, name, id, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaigns_divisionview(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignDivisionView:
        """Get a basic Campaign information object

        GET /api/v2/outbound/campaigns/divisionviews/{campaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:campaign:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns-divisionviews--campaignId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/divisionviews/{campaignId}',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_campaigns_performance_query(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignPerformanceDataListing:
        """Get performance data for a list of campaigns

        POST /api/v2/outbound/campaigns/performance/query
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view, outbound:performance:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns-performance-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns/performance/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_campaigns_progress(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.CampaignProgress]:
        """Get progress for a list of campaigns

        POST /api/v2/outbound/campaigns/progress
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns-progress
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns/progress',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaign(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Campaign:
        """Get dialer campaign.

        GET /api/v2/outbound/campaigns/{campaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_campaign(
        self,
        *,
        campaign_id: str,
        body: _schemas.Campaign | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Campaign:
        """Update a campaign.

        PUT /api/v2/outbound/campaigns/{campaignId}
        OAuth Scopes: outbound
        Permissions (ALL): outbound:campaign:edit
        Query params: useMaxCallsPerAgentDecimal
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-campaigns--campaignId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_outbound_campaign(
        self,
        *,
        campaign_id: str,
        body: _schemas.CampaignPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update a campaign.

        PATCH /api/v2/outbound/campaigns/{campaignId}
        OAuth Scopes: outbound
        Permissions (ALL): outbound:campaign:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-campaigns--campaignId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/outbound/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_campaign(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Campaign:
        """Delete a campaign.

        DELETE /api/v2/outbound/campaigns/{campaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-campaigns--campaignId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_campaign_agentownedmappingpreview(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Initiate request for a preview of how agents will be mapped to this campaign's contact list.

        POST /api/v2/outbound/campaigns/{campaignId}/agentownedmappingpreview
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): directory:user:view, outbound:campaign:view, outbound:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns--campaignId--agentownedmappingpreview
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns/{campaignId}/agentownedmappingpreview',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaign_agentownedmappingpreview_results(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentOwnedMappingPreviewListing | None:
        """Get a preview of how agents will be mapped to this campaign's contact list.

        GET /api/v2/outbound/campaigns/{campaignId}/agentownedmappingpreview/results
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:campaign:view, outbound:contact:view, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--agentownedmappingpreview-results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/agentownedmappingpreview/results',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_campaign_agent(
        self,
        *,
        campaign_id: str,
        user_id: str,
        body: _schemas.Agent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Send notification that an agent's state changed

        PUT /api/v2/outbound/campaigns/{campaignId}/agents/{userId}
        OAuth Scopes: outbound
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-campaigns--campaignId--agents--userId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/campaigns/{campaignId}/agents/{userId}',
            path_params={'campaignId': campaign_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_campaign_callback_schedule(
        self,
        *,
        campaign_id: str,
        body: _schemas.ContactCallbackRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactCallbackRequest:
        """Schedule a Callback for a Dialer Campaign (Deprecated)

        POST /api/v2/outbound/campaigns/{campaignId}/callback/schedule
        OAuth Scopes: outbound
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns--campaignId--callback-schedule
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns/{campaignId}/callback/schedule',
            path_params={'campaignId': campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaign_diagnostics(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignDiagnostics:
        """Get campaign diagnostics

        GET /api/v2/outbound/campaigns/{campaignId}/diagnostics
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--diagnostics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/diagnostics',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaign_interactions(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignInteractions:
        """Get dialer campaign interactions.

        GET /api/v2/outbound/campaigns/{campaignId}/interactions
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--interactions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/interactions',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaign_linedistribution(
        self,
        *,
        campaign_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignOutboundLinesDistribution:
        """Get line distribution information for campaigns using same Edge Group or Site as given campaign

        GET /api/v2/outbound/campaigns/{campaignId}/linedistribution
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:lineDistribution:view
        Query params: includeOnlyActiveCampaigns, edgeGroupId, siteId, useWeight, relativeWeight, outboundLineCount
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--linedistribution
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/linedistribution',
            path_params={'campaignId': campaign_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaign_progress(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignProgress:
        """Get campaign progress

        GET /api/v2/outbound/campaigns/{campaignId}/progress
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--progress
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/progress',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_campaign_progress(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Reset campaign progress and recycle the campaign

        DELETE /api/v2/outbound/campaigns/{campaignId}/progress
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:edit, outbound:campaign:recycle
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-campaigns--campaignId--progress
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/campaigns/{campaignId}/progress',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaign_skillcombinations(
        self,
        *,
        campaign_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PagedSkillCombinationListing:
        """Get the remaining and total contact count for each skill combination in a skills campaign

        GET /api/v2/outbound/campaigns/{campaignId}/skillcombinations
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--skillcombinations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/skillcombinations',
            path_params={'campaignId': campaign_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_campaign_start(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Start the campaign

        POST /api/v2/outbound/campaigns/{campaignId}/start
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:start
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns--campaignId--start
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns/{campaignId}/start',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_campaign_stats(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignStats:
        """Get statistics about a Dialer Campaign

        GET /api/v2/outbound/campaigns/{campaignId}/stats
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--stats
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/stats',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_campaign_stop(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Stop the campaign

        POST /api/v2/outbound/campaigns/{campaignId}/stop
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:stop
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns--campaignId--stop
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns/{campaignId}/stop',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlistfilters(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListFilterEntityListing:
        """Query Contact list filters

        GET /api/v2/outbound/contactlistfilters
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactListFilter:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder, contactListId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlistfilters
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlistfilters',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlistfilters(
        self,
        *,
        body: _schemas.ContactListFilter | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListFilter:
        """Create Contact List Filter

        POST /api/v2/outbound/contactlistfilters
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListFilter:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlistfilters
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlistfilters',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlistfilters_bulk_retrieve(
        self,
        *,
        body: _schemas.ContactListFilterBulkRetrieveBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListFilterEntityListing:
        """Retrieve multiple contact list filters

        POST /api/v2/outbound/contactlistfilters/bulk/retrieve
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactListFilter:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlistfilters-bulk-retrieve
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlistfilters/bulk/retrieve',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlistfilters_preview(
        self,
        *,
        body: _schemas.ContactListFilter | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FilterPreviewResponse:
        """Get a preview of the output of a contact list filter

        POST /api/v2/outbound/contactlistfilters/preview
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlistfilters-preview
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlistfilters/preview',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlistfilter(
        self,
        *,
        contact_list_filter_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListFilter:
        """Get Contact list filter

        GET /api/v2/outbound/contactlistfilters/{contactListFilterId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactListFilter:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlistfilters--contactListFilterId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlistfilters/{contactListFilterId}',
            path_params={'contactListFilterId': contact_list_filter_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_contactlistfilter(
        self,
        *,
        contact_list_filter_id: str,
        body: _schemas.ContactListFilter | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListFilter:
        """Update Contact List Filter

        PUT /api/v2/outbound/contactlistfilters/{contactListFilterId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListFilter:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-contactlistfilters--contactListFilterId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/contactlistfilters/{contactListFilterId}',
            path_params={'contactListFilterId': contact_list_filter_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_contactlistfilter(
        self,
        *,
        contact_list_filter_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Contact List Filter

        DELETE /api/v2/outbound/contactlistfilters/{contactListFilterId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListFilter:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlistfilters--contactListFilterId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlistfilters/{contactListFilterId}',
            path_params={'contactListFilterId': contact_list_filter_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlists(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListEntityListing:
        """Query a list of contact lists.

        GET /api/v2/outbound/contactlists
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactList:view
        Query params: includeImportStatus, includeSize, pageSize, pageNumber, allowEmptyResult, filterType, name, id, divisionId, timeZone, dateExpiration, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi', 'dateExpiration': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlists(
        self,
        *,
        body: _schemas.ContactList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactList:
        """Create a contact List.

        POST /api/v2/outbound/contactlists
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactList:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_contactlists(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete multiple contact lists.

        DELETE /api/v2/outbound/contactlists
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactList:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlists
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlists',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlists_bulk_update(
        self,
        *,
        body: _schemas.ContactListsBulkEditRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListsBulkEditResponse:
        """Bulk update contact lists.

        POST /api/v2/outbound/contactlists/bulk/update
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactList:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists-bulk-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/bulk/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlists_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListDivisionViewListing:
        """Query a list of simplified contact list objects.

        GET /api/v2/outbound/contactlists/divisionviews
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:contactList:search
        Query params: includeImportStatus, includeSize, pageSize, pageNumber, filterType, name, id, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlists_divisionview(
        self,
        *,
        contact_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListDivisionView:
        """Get a basic ContactList information object

        GET /api/v2/outbound/contactlists/divisionviews/{contactListId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:contactList:search
        Query params: includeImportStatus, includeSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists-divisionviews--contactListId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/divisionviews/{contactListId}',
            path_params={'contactListId': contact_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlists_uploads(
        self,
        *,
        body: _schemas.ContactListUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Generate presigned upload URL for contact list.

        POST /api/v2/outbound/contactlists/uploads
        OAuth Scopes: upload
        Permissions (ANY): outbound:contactList:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists-uploads
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/uploads',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlist(
        self,
        *,
        contact_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactList:
        """Get a dialer contact list.

        GET /api/v2/outbound/contactlists/{contactListId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactList:view
        Query params: includeImportStatus, includeSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}',
            path_params={'contactListId': contact_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_contactlist(
        self,
        *,
        contact_list_id: str,
        body: _schemas.ContactList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactList:
        """Update a contact list.

        PUT /api/v2/outbound/contactlists/{contactListId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactList:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-contactlists--contactListId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/contactlists/{contactListId}',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_contactlist(
        self,
        *,
        contact_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a contact list.

        DELETE /api/v2/outbound/contactlists/{contactListId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactList:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlists--contactListId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlists/{contactListId}',
            path_params={'contactListId': contact_list_id},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlist_clear(
        self,
        *,
        contact_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes all contacts out of a list. All outstanding recalls or rule-scheduled callbacks for non-preview campaigns configured with the contactlist will be cancelled.

        POST /api/v2/outbound/contactlists/{contactListId}/clear
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--clear
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/clear',
            path_params={'contactListId': contact_list_id},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlist_contacts(
        self,
        *,
        contact_list_id: str,
        body: list[_schemas.WritableDialerContact] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.DialerContact]:
        """Add contacts to a contact list.

        POST /api/v2/outbound/contactlists/{contactListId}/contacts
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:add
        Query params: priority, clearSystemData, doNotQueue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts',
            path_params={'contactListId': contact_list_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_contactlist_contacts(
        self,
        *,
        contact_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete contacts from a contact list. Only contacts that are not in use by any campaign will be deleted

        DELETE /api/v2/outbound/contactlists/{contactListId}/contacts
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:delete
        Query params: contactIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlists--contactListId--contacts
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts',
            path_params={'contactListId': contact_list_id},
            query=query,
            query_collection_formats={'contactIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlist_contacts_bulk(
        self,
        *,
        contact_list_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.DialerContact]:
        """Get contacts from a contact list.

        POST /api/v2/outbound/contactlists/{contactListId}/contacts/bulk
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-bulk
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/bulk',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlist_contacts_bulk_jobs(
        self,
        *,
        contact_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsBulkOperationJobListing:
        """Get 10 most recent bulk operation jobs associated with contact list.

        GET /api/v2/outbound/contactlists/{contactListId}/contacts/bulk/jobs
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--contacts-bulk-jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/bulk/jobs',
            path_params={'contactListId': contact_list_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlist_contacts_bulk_job(
        self,
        *,
        contact_list_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsBulkOperationJob:
        """Get bulk operation job.

        GET /api/v2/outbound/contactlists/{contactListId}/contacts/bulk/jobs/{jobId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--contacts-bulk-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/bulk/jobs/{jobId}',
            path_params={'contactListId': contact_list_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlist_contacts_bulk_remove(
        self,
        *,
        contact_list_id: str,
        body: _schemas.ContactBulkSearchParameters | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsBulkOperationJob:
        """Start an async job to delete contacts using a filter.

        POST /api/v2/outbound/contactlists/{contactListId}/contacts/bulk/remove
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-bulk-remove
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/bulk/remove',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlist_contacts_bulk_update(
        self,
        *,
        contact_list_id: str,
        body: _schemas.ContactBulkEditRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsBulkOperationJob:
        """Start an async job to bulk edit contacts.

        POST /api/v2/outbound/contactlists/{contactListId}/contacts/bulk/update
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-bulk-update
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/bulk/update',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlist_contacts_search(
        self,
        *,
        contact_list_id: str,
        body: _schemas.ContactListingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListingResponse:
        """Query contacts from a contact list.

        POST /api/v2/outbound/contactlists/{contactListId}/contacts/search
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-search
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/search',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlist_contacts_search_counts(
        self,
        *,
        contact_list_id: str,
        body: _schemas.ContactSearchCountRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactSearchCountResponse:
        """Count contacts from a contact list matching filter criteria.

        POST /api/v2/outbound/contactlists/{contactListId}/contacts/search/counts
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-search-counts
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/search/counts',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlist_contact(
        self,
        *,
        contact_list_id: str,
        contact_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialerContact:
        """Get a contact.

        GET /api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--contacts--contactId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}',
            path_params={'contactListId': contact_list_id, 'contactId': contact_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_contactlist_contact(
        self,
        *,
        contact_list_id: str,
        contact_id: str,
        body: _schemas.DialerContact | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialerContact:
        """Update a contact.

        PUT /api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-contactlists--contactListId--contacts--contactId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}',
            path_params={'contactListId': contact_list_id, 'contactId': contact_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_contactlist_contact(
        self,
        *,
        contact_list_id: str,
        contact_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a contact.

        DELETE /api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlists--contactListId--contacts--contactId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}',
            path_params={'contactListId': contact_list_id, 'contactId': contact_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlist_export(
        self,
        *,
        contact_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExportUri:
        """Get the URI of a contact list export.

        GET /api/v2/outbound/contactlists/{contactListId}/export
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:contact:view, outbound:contactList:view
        Query params: download
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--export
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}/export',
            path_params={'contactListId': contact_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlist_export(
        self,
        *,
        contact_list_id: str,
        body: _schemas.ContactsExportRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEntityRef:
        """Initiate the export of a contact list.

        POST /api/v2/outbound/contactlists/{contactListId}/export
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:contact:view, outbound:contactList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--export
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/export',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlist_importstatus(
        self,
        *,
        contact_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportStatus:
        """Get dialer contactList import status.

        GET /api/v2/outbound/contactlists/{contactListId}/importstatus
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--importstatus
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}/importstatus',
            path_params={'contactListId': contact_list_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlist_timezonemappingpreview(
        self,
        *,
        contact_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeZoneMappingPreview:
        """Preview the result of applying Automatic Time Zone Mapping to a contact list

        GET /api/v2/outbound/contactlists/{contactListId}/timezonemappingpreview
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--timezonemappingpreview
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}/timezonemappingpreview',
            path_params={'contactListId': contact_list_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlisttemplates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListTemplateEntityListing:
        """Query a list of contact list templates

        GET /api/v2/outbound/contactlisttemplates
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactListTemplate:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, timeZone, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlisttemplates
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlisttemplates',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlisttemplates(
        self,
        *,
        body: _schemas.ContactListTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListTemplate:
        """Create Contact List Template

        POST /api/v2/outbound/contactlisttemplates
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListTemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlisttemplates
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlisttemplates',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_contactlisttemplates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete multiple contact list templates.

        DELETE /api/v2/outbound/contactlisttemplates
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListTemplate:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlisttemplates
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlisttemplates',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlisttemplates_bulk_add(
        self,
        *,
        body: list[_schemas.ContactListTemplate] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListTemplateEntityListing:
        """Add multiple contact list templates

        POST /api/v2/outbound/contactlisttemplates/bulk/add
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListTemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlisttemplates-bulk-add
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlisttemplates/bulk/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_contactlisttemplates_bulk_retrieve(
        self,
        *,
        body: _schemas.ContactListTemplateBulkRetrieveBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListTemplateEntityListing:
        """Get multiple contact list templates

        POST /api/v2/outbound/contactlisttemplates/bulk/retrieve
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactListTemplate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlisttemplates-bulk-retrieve
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlisttemplates/bulk/retrieve',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_contactlisttemplate(
        self,
        *,
        contact_list_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListTemplate:
        """Get Contact List Template

        GET /api/v2/outbound/contactlisttemplates/{contactListTemplateId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactListTemplate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlisttemplates--contactListTemplateId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlisttemplates/{contactListTemplateId}',
            path_params={'contactListTemplateId': contact_list_template_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_contactlisttemplate(
        self,
        *,
        contact_list_template_id: str,
        body: _schemas.ContactListTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListTemplate:
        """Update a contact list template.

        PUT /api/v2/outbound/contactlisttemplates/{contactListTemplateId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListTemplate:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-contactlisttemplates--contactListTemplateId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/contactlisttemplates/{contactListTemplateId}',
            path_params={'contactListTemplateId': contact_list_template_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_contactlisttemplate(
        self,
        *,
        contact_list_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Contact List Template

        DELETE /api/v2/outbound/contactlisttemplates/{contactListTemplateId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListTemplate:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlisttemplates--contactListTemplateId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlisttemplates/{contactListTemplateId}',
            path_params={'contactListTemplateId': contact_list_template_id},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_conversation_dnc(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Add phone numbers to a Dialer DNC list.

        POST /api/v2/outbound/conversations/{conversationId}/dnc
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-conversations--conversationId--dnc
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/conversations/{conversationId}/dnc',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_diagnostics_campaigns_currentstate_bulk(
        self,
        *,
        body: _schemas.CampaignDiagnosticCurrentStateBulkRetrieveBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignDiagnosticCurrentStateEntityListing:
        """Get current state for multiple campaigns

        POST /api/v2/outbound/diagnostics/campaigns/currentstate/bulk
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignDiagnosticCurrentState:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-diagnostics-campaigns-currentstate-bulk
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/diagnostics/campaigns/currentstate/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_diagnostics_campaign_currentstate(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignDiagnosticCurrentState:
        """Get current state for a campaign

        GET /api/v2/outbound/diagnostics/campaigns/{campaignId}/currentstate
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignDiagnosticCurrentState:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-diagnostics-campaigns--campaignId--currentstate
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/diagnostics/campaigns/{campaignId}/currentstate',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_diagnostics_campaign_summary(
        self,
        *,
        campaign_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignDiagnosticSummary:
        """Get diagnostic summary for a single campaign

        GET /api/v2/outbound/diagnostics/campaigns/{campaignId}/summary
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignDiagnostic:view
        Query params: start, end
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-diagnostics-campaigns--campaignId--summary
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/diagnostics/campaigns/{campaignId}/summary',
            path_params={'campaignId': campaign_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_digitalrulesets(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DigitalRuleSetEntityListing:
        """Query a list of Outbound Digital Rule Sets

        GET /api/v2/outbound/digitalrulesets
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:digitalRuleSet:view
        Query params: pageSize, pageNumber, sortBy, sortOrder, name, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-digitalrulesets
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/digitalrulesets',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_digitalrulesets(
        self,
        *,
        body: _schemas.DigitalRuleSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DigitalRuleSet:
        """Create an Outbound Digital Rule Set

        POST /api/v2/outbound/digitalrulesets
        OAuth Scopes: outbound
        Permissions (ANY): outbound:digitalRuleSet:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-digitalrulesets
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/digitalrulesets',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_digitalruleset(
        self,
        *,
        digital_rule_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DigitalRuleSet:
        """Get an Outbound Digital Rule Set

        GET /api/v2/outbound/digitalrulesets/{digitalRuleSetId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:digitalRuleSet:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-digitalrulesets--digitalRuleSetId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/digitalrulesets/{digitalRuleSetId}',
            path_params={'digitalRuleSetId': digital_rule_set_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_digitalruleset(
        self,
        *,
        digital_rule_set_id: str,
        body: _schemas.DigitalRuleSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DigitalRuleSet:
        """Update an Outbound Digital Rule Set

        PUT /api/v2/outbound/digitalrulesets/{digitalRuleSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:digitalRuleSet:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-digitalrulesets--digitalRuleSetId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/digitalrulesets/{digitalRuleSetId}',
            path_params={'digitalRuleSetId': digital_rule_set_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_digitalruleset(
        self,
        *,
        digital_rule_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an Outbound Digital Rule Set

        DELETE /api/v2/outbound/digitalrulesets/{digitalRuleSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:digitalRuleSet:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-digitalrulesets--digitalRuleSetId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/digitalrulesets/{digitalRuleSetId}',
            path_params={'digitalRuleSetId': digital_rule_set_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_dnclists(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DncListEntityListing:
        """Query dialer DNC lists

        GET /api/v2/outbound/dnclists
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:dncList:view
        Query params: includeImportStatus, includeSize, pageSize, pageNumber, allowEmptyResult, filterType, name, dncSourceType, divisionId, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/dnclists',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_dnclists(
        self,
        *,
        body: _schemas.DncListCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DncList:
        """Create dialer DNC list

        POST /api/v2/outbound/dnclists
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dncList:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/dnclists',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_dnclists_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DncListDivisionViewListing:
        """Query a list of simplified dnc list objects.

        GET /api/v2/outbound/dnclists/divisionviews
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:dncList:search
        Query params: includeImportStatus, includeSize, pageSize, pageNumber, filterType, name, dncSourceType, id, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/dnclists/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_dnclists_divisionview(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DncListDivisionView:
        """Get a basic DncList information object

        GET /api/v2/outbound/dnclists/divisionviews/{dncListId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:dncList:search
        Query params: includeImportStatus, includeSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists-divisionviews--dncListId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/dnclists/divisionviews/{dncListId}',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_dnclists_uploads(
        self,
        *,
        body: _schemas.DNCListUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Generate presigned upload URL for dnc list.

        POST /api/v2/outbound/dnclists/uploads
        OAuth Scopes: upload
        Permissions (ANY): outbound:dncList:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists-uploads
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/dnclists/uploads',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_dnclist(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DncList:
        """Get dialer DNC list

        GET /api/v2/outbound/dnclists/{dncListId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:dncList:view
        Query params: includeImportStatus, includeSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists--dncListId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/dnclists/{dncListId}',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_dnclist(
        self,
        *,
        dnc_list_id: str,
        body: _schemas.DncList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DncList:
        """Update dialer DNC list

        PUT /api/v2/outbound/dnclists/{dncListId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dncList:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-dnclists--dncListId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/dnclists/{dncListId}',
            path_params={'dncListId': dnc_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_dnclist(
        self,
        *,
        dnc_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete dialer DNC list

        DELETE /api/v2/outbound/dnclists/{dncListId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dncList:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/dnclists/{dncListId}',
            path_params={'dncListId': dnc_list_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_outbound_dnclist_customexclusioncolumns(
        self,
        *,
        dnc_list_id: str,
        body: _schemas.DncPatchCustomExclusionColumnsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add entries to or delete entries from a DNC list.

        PATCH /api/v2/outbound/dnclists/{dncListId}/customexclusioncolumns
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-dnclists--dncListId--customexclusioncolumns
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/outbound/dnclists/{dncListId}/customexclusioncolumns',
            path_params={'dncListId': dnc_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_dnclist_customexclusioncolumns(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes all or expired custom exclusion column entries from a DNC list.

        DELETE /api/v2/outbound/dnclists/{dncListId}/customexclusioncolumns
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:delete
        Query params: expiredOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId--customexclusioncolumns
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/dnclists/{dncListId}/customexclusioncolumns',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_dnclist_emailaddresses(
        self,
        *,
        dnc_list_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add email addresses to a DNC list.

        POST /api/v2/outbound/dnclists/{dncListId}/emailaddresses
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists--dncListId--emailaddresses
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/dnclists/{dncListId}/emailaddresses',
            path_params={'dncListId': dnc_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_outbound_dnclist_emailaddresses(
        self,
        *,
        dnc_list_id: str,
        body: _schemas.DncPatchEmailsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add emails to or Delete emails from a DNC list.

        PATCH /api/v2/outbound/dnclists/{dncListId}/emailaddresses
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-dnclists--dncListId--emailaddresses
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/outbound/dnclists/{dncListId}/emailaddresses',
            path_params={'dncListId': dnc_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_dnclist_emailaddresses(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes all or expired email addresses from a DNC list.

        DELETE /api/v2/outbound/dnclists/{dncListId}/emailaddresses
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:delete
        Query params: expiredOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId--emailaddresses
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/dnclists/{dncListId}/emailaddresses',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_dnclist_export(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExportUri:
        """Get the URI of a DNC list export.

        GET /api/v2/outbound/dnclists/{dncListId}/export
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:dnc:view, outbound:dncList:view
        Query params: download
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists--dncListId--export
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/dnclists/{dncListId}/export',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_dnclist_export(
        self,
        *,
        dnc_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEntityRef:
        """Initiate the export of a dnc list.

        POST /api/v2/outbound/dnclists/{dncListId}/export
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:dnc:view, outbound:dncList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists--dncListId--export
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/dnclists/{dncListId}/export',
            path_params={'dncListId': dnc_list_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_dnclist_importstatus(
        self,
        *,
        dnc_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportStatus:
        """Get dialer dncList import status.

        GET /api/v2/outbound/dnclists/{dncListId}/importstatus
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:dncList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists--dncListId--importstatus
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/dnclists/{dncListId}/importstatus',
            path_params={'dncListId': dnc_list_id},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_dnclist_phonenumbers(
        self,
        *,
        dnc_list_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Add phone numbers to a DNC list.

        POST /api/v2/outbound/dnclists/{dncListId}/phonenumbers
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:add
        Query params: expirationDateTime
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists--dncListId--phonenumbers
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/dnclists/{dncListId}/phonenumbers',
            path_params={'dncListId': dnc_list_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def patch_outbound_dnclist_phonenumbers(
        self,
        *,
        dnc_list_id: str,
        body: _schemas.DncPatchPhoneNumbersRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add numbers to or delete numbers from a DNC list.

        PATCH /api/v2/outbound/dnclists/{dncListId}/phonenumbers
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-dnclists--dncListId--phonenumbers
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/outbound/dnclists/{dncListId}/phonenumbers',
            path_params={'dncListId': dnc_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_dnclist_phonenumbers(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes all or expired phone numbers from a DNC list.

        DELETE /api/v2/outbound/dnclists/{dncListId}/phonenumbers
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:delete
        Query params: expiredOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId--phonenumbers
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/dnclists/{dncListId}/phonenumbers',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def patch_outbound_dnclist_whatsappnumbers(
        self,
        *,
        dnc_list_id: str,
        body: _schemas.DncPatchWhatsAppNumbersRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add entries to or delete entries from a DNC list.

        PATCH /api/v2/outbound/dnclists/{dncListId}/whatsappnumbers
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-dnclists--dncListId--whatsappnumbers
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/outbound/dnclists/{dncListId}/whatsappnumbers',
            path_params={'dncListId': dnc_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_dnclist_whatsappnumbers(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes all or expired whatsApp numbers from a DNC list.

        DELETE /api/v2/outbound/dnclists/{dncListId}/whatsappnumbers
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:delete
        Query params: expiredOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId--whatsappnumbers
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/dnclists/{dncListId}/whatsappnumbers',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_events(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialerEventEntityListing:
        """Query Event Logs

        GET /api/v2/outbound/events
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:eventLog:view
        Query params: pageSize, pageNumber, filterType, category, level, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-events
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/events',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_event(
        self,
        *,
        event_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EventLog:
        """Get Dialer Event

        GET /api/v2/outbound/events/{eventId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:eventLog:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-events--eventId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/events/{eventId}',
            path_params={'eventId': event_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_filespecificationtemplates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FileSpecificationTemplateEntityListing:
        """Query File Specification Templates

        GET /api/v2/outbound/filespecificationtemplates
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:fileSpecificationTemplate:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-filespecificationtemplates
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/filespecificationtemplates',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_filespecificationtemplates(
        self,
        *,
        body: _schemas.FileSpecificationTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FileSpecificationTemplate:
        """Create File Specification Template

        POST /api/v2/outbound/filespecificationtemplates
        OAuth Scopes: outbound
        Permissions (ANY): outbound:fileSpecificationTemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-filespecificationtemplates
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/filespecificationtemplates',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_filespecificationtemplates_bulk(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete multiple file specification templates.

        DELETE /api/v2/outbound/filespecificationtemplates/bulk
        OAuth Scopes: outbound
        Permissions (ANY): outbound:fileSpecificationTemplate:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-filespecificationtemplates-bulk
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/filespecificationtemplates/bulk',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_filespecificationtemplate(
        self,
        *,
        file_specification_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FileSpecificationTemplate:
        """Get File Specification Template

        GET /api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:fileSpecificationTemplate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-filespecificationtemplates--fileSpecificationTemplateId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}',
            path_params={'fileSpecificationTemplateId': file_specification_template_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_filespecificationtemplate(
        self,
        *,
        file_specification_template_id: str,
        body: _schemas.FileSpecificationTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FileSpecificationTemplate:
        """Update File Specification Template

        PUT /api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:fileSpecificationTemplate:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-filespecificationtemplates--fileSpecificationTemplateId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}',
            path_params={'fileSpecificationTemplateId': file_specification_template_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_filespecificationtemplate(
        self,
        *,
        file_specification_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete File Specification Template

        DELETE /api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:fileSpecificationTemplate:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-filespecificationtemplates--fileSpecificationTemplateId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}',
            path_params={'fileSpecificationTemplateId': file_specification_template_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_importtemplates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportTemplateEntityListing:
        """Query Import Templates

        GET /api/v2/outbound/importtemplates
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:importTemplate:view
        Query params: includeImportStatus, pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder, contactListTemplateId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-importtemplates
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/importtemplates',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_importtemplates(
        self,
        *,
        body: _schemas.ImportTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportTemplate:
        """Create Import Template

        POST /api/v2/outbound/importtemplates
        OAuth Scopes: outbound
        Permissions (ANY): outbound:importTemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-importtemplates
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/importtemplates',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_importtemplates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete multiple import templates.

        DELETE /api/v2/outbound/importtemplates
        OAuth Scopes: outbound
        Permissions (ANY): outbound:importTemplate:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-importtemplates
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/importtemplates',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_importtemplates_bulk_add(
        self,
        *,
        body: list[_schemas.ImportTemplate] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportTemplateEntityListing:
        """Add multiple import templates

        POST /api/v2/outbound/importtemplates/bulk/add
        OAuth Scopes: outbound
        Permissions (ANY): outbound:importTemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-importtemplates-bulk-add
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/importtemplates/bulk/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_importtemplate(
        self,
        *,
        import_template_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportTemplate:
        """Get Import Template

        GET /api/v2/outbound/importtemplates/{importTemplateId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:importTemplate:view
        Query params: includeImportStatus
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-importtemplates--importTemplateId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/importtemplates/{importTemplateId}',
            path_params={'importTemplateId': import_template_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_importtemplate(
        self,
        *,
        import_template_id: str,
        body: _schemas.ImportTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportTemplate:
        """Update Import Template

        PUT /api/v2/outbound/importtemplates/{importTemplateId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:importTemplate:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-importtemplates--importTemplateId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/importtemplates/{importTemplateId}',
            path_params={'importTemplateId': import_template_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_importtemplate(
        self,
        *,
        import_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Import Template

        DELETE /api/v2/outbound/importtemplates/{importTemplateId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:importTemplate:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-importtemplates--importTemplateId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/importtemplates/{importTemplateId}',
            path_params={'importTemplateId': import_template_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_importtemplate_importstatus(
        self,
        *,
        import_template_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportStatus:
        """Get the import status for an import template.

        GET /api/v2/outbound/importtemplates/{importTemplateId}/importstatus
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:importTemplate:view
        Query params: listNamePrefix
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-importtemplates--importTemplateId--importstatus
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/importtemplates/{importTemplateId}/importstatus',
            path_params={'importTemplateId': import_template_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_messagingcampaigns(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignEntityListing:
        """Query a list of Messaging Campaigns

        GET /api/v2/outbound/messagingcampaigns
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
        Query params: pageSize, pageNumber, sortBy, sortOrder, name, contactListId, divisionId, type, senderSmsPhoneNumber, id, contentTemplateId, campaignStatus, ruleSetIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/messagingcampaigns',
            query=query,
            query_collection_formats={'divisionId': 'multi', 'id': 'multi', 'ruleSetIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_messagingcampaigns(
        self,
        *,
        body: _schemas.MessagingCampaign | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaign:
        """Create a Messaging Campaign

        POST /api/v2/outbound/messagingcampaigns
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:add, outbound:messagingCampaign:add, outbound:whatsAppCampaign:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-messagingcampaigns
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/messagingcampaigns',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_messagingcampaigns_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignDivisionViewEntityListing:
        """Query a list of basic Messaging Campaign information objects

        GET /api/v2/outbound/messagingcampaigns/divisionviews
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:search, outbound:messagingCampaign:search, outbound:whatsAppCampaign:search
        Query params: pageSize, pageNumber, sortOrder, name, type, id, senderSmsPhoneNumber, contentTemplateId, campaignStatus
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns-divisionviews
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/messagingcampaigns/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_messagingcampaigns_divisionview(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignDivisionView:
        """Get a basic Messaging Campaign information object

        GET /api/v2/outbound/messagingcampaigns/divisionviews/{messagingCampaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:search, outbound:messagingCampaign:search, outbound:whatsAppCampaign:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns-divisionviews--messagingCampaignId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/messagingcampaigns/divisionviews/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_messagingcampaigns_progress(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.CampaignProgress]:
        """Get progress for a list of messaging campaigns

        POST /api/v2/outbound/messagingcampaigns/progress
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-messagingcampaigns-progress
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/messagingcampaigns/progress',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_messagingcampaign(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaign:
        """Get an Outbound Messaging Campaign

        GET /api/v2/outbound/messagingcampaigns/{messagingCampaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns--messagingCampaignId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_messagingcampaign(
        self,
        *,
        messaging_campaign_id: str,
        body: _schemas.MessagingCampaign | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaign:
        """Update an Outbound Messaging Campaign

        PUT /api/v2/outbound/messagingcampaigns/{messagingCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:edit, outbound:messagingCampaign:edit, outbound:whatsAppCampaign:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-messagingcampaigns--messagingCampaignId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_messagingcampaign(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaign | None:
        """Delete an Outbound Messaging Campaign

        DELETE /api/v2/outbound/messagingcampaigns/{messagingCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:delete, outbound:messagingCampaign:delete, outbound:whatsAppCampaign:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-messagingcampaigns--messagingCampaignId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_messagingcampaign_diagnostics(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignDiagnostics:
        """Get messaging campaign diagnostics

        GET /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/diagnostics
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns--messagingCampaignId--diagnostics
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/diagnostics',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_messagingcampaign_progress(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignProgress:
        """Get messaging campaign's progress

        GET /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/progress
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns--messagingCampaignId--progress
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/progress',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_messagingcampaign_progress(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Reset messaging campaign progress and recycle the messaging campaign

        DELETE /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/progress
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:edit, outbound:emailCampaign:recycle, outbound:messagingCampaign:edit, outbound:messagingCampaign:recycle, outbound:whatsAppCampaign:edit, outbound:whatsAppCampaign:recycle
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-messagingcampaigns--messagingCampaignId--progress
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/progress',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_messagingcampaign_start(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Start the campaign

        POST /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/start
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:start, outbound:messagingCampaign:start, outbound:whatsAppCampaign:start
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-messagingcampaigns--messagingCampaignId--start
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/start',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_messagingcampaign_stop(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Stop the campaign

        POST /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/stop
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:stop, outbound:messagingCampaign:stop, outbound:whatsAppCampaign:stop
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-messagingcampaigns--messagingCampaignId--stop
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/stop',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_rulesets(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RuleSetEntityListing:
        """Query a list of Rule Sets.

        GET /api/v2/outbound/rulesets
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:ruleSet:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-rulesets
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/rulesets',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_rulesets(
        self,
        *,
        body: _schemas.RuleSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RuleSet:
        """Create a Rule Set.

        POST /api/v2/outbound/rulesets
        OAuth Scopes: outbound
        Permissions (ANY): outbound:ruleSet:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-rulesets
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/rulesets',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_ruleset(
        self,
        *,
        rule_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RuleSet:
        """Get a Rule Set by ID.

        GET /api/v2/outbound/rulesets/{ruleSetId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:ruleSet:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-rulesets--ruleSetId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/rulesets/{ruleSetId}',
            path_params={'ruleSetId': rule_set_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_ruleset(
        self,
        *,
        rule_set_id: str,
        body: _schemas.RuleSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RuleSet:
        """Update a Rule Set.

        PUT /api/v2/outbound/rulesets/{ruleSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:ruleSet:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-rulesets--ruleSetId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/rulesets/{ruleSetId}',
            path_params={'ruleSetId': rule_set_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_ruleset(
        self,
        *,
        rule_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Rule Set.

        DELETE /api/v2/outbound/rulesets/{ruleSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:ruleSet:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-rulesets--ruleSetId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/rulesets/{ruleSetId}',
            path_params={'ruleSetId': rule_set_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_schedules_campaigns(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.CampaignSchedule]:
        """Query for a list of dialer campaign schedules.

        GET /api/v2/outbound/schedules/campaigns
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:viewSchedule, outbound:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-campaigns
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/campaigns',
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_schedules_campaign(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignSchedule:
        """Get a dialer campaign schedule.

        GET /api/v2/outbound/schedules/campaigns/{campaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:viewSchedule, outbound:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-campaigns--campaignId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_schedules_campaign(
        self,
        *,
        campaign_id: str,
        body: _schemas.CampaignSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignSchedule:
        """Update a new campaign schedule.

        PUT /api/v2/outbound/schedules/campaigns/{campaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:editSchedule, outbound:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-campaigns--campaignId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/schedules/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_schedules_campaign(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a dialer campaign schedule.

        DELETE /api/v2/outbound/schedules/campaigns/{campaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:deleteSchedule, outbound:schedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-campaigns--campaignId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/schedules/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_schedules_emailcampaigns(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailCampaignScheduleEntityListing:
        """Query for a list of email campaign schedules.

        GET /api/v2/outbound/schedules/emailcampaigns
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:viewSchedule, outbound:emailCampaignSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-emailcampaigns
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/emailcampaigns',
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_schedules_emailcampaign(
        self,
        *,
        email_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailCampaignSchedule:
        """Get an email campaign schedule.

        GET /api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:viewSchedule, outbound:emailCampaignSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-emailcampaigns--emailCampaignId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}',
            path_params={'emailCampaignId': email_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_schedules_emailcampaign(
        self,
        *,
        email_campaign_id: str,
        body: _schemas.EmailCampaignSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailCampaignSchedule:
        """Update an email campaign schedule.

        PUT /api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:editSchedule, outbound:emailCampaignSchedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-emailcampaigns--emailCampaignId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}',
            path_params={'emailCampaignId': email_campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_schedules_emailcampaign(
        self,
        *,
        email_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an email campaign schedule.

        DELETE /api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:deleteSchedule, outbound:emailCampaignSchedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-emailcampaigns--emailCampaignId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}',
            path_params={'emailCampaignId': email_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_schedules_messagingcampaigns(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignScheduleEntityListing:
        """Query for a list of messaging campaign schedules.

        GET /api/v2/outbound/schedules/messagingcampaigns
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:messagingCampaign:viewSchedule, outbound:messagingCampaignSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-messagingcampaigns
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/messagingcampaigns',
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_schedules_messagingcampaign(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignSchedule:
        """Get a messaging campaign schedule.

        GET /api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:messagingCampaign:viewSchedule, outbound:messagingCampaignSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-messagingcampaigns--messagingCampaignId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_schedules_messagingcampaign(
        self,
        *,
        messaging_campaign_id: str,
        body: _schemas.MessagingCampaignSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignSchedule:
        """Update a new messaging campaign schedule.

        PUT /api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:messagingCampaign:editSchedule, outbound:messagingCampaignSchedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-messagingcampaigns--messagingCampaignId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_schedules_messagingcampaign(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a messaging campaign schedule.

        DELETE /api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:messagingCampaign:deleteSchedule, outbound:messagingCampaignSchedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-messagingcampaigns--messagingCampaignId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_schedules_sequences(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.SequenceSchedule]:
        """Query for a list of dialer sequence schedules.

        GET /api/v2/outbound/schedules/sequences
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignSequenceSchedule:view, outbound:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-sequences
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/sequences',
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_schedules_sequence(
        self,
        *,
        sequence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SequenceSchedule:
        """Get a dialer sequence schedule.

        GET /api/v2/outbound/schedules/sequences/{sequenceId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignSequenceSchedule:view, outbound:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-sequences--sequenceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/sequences/{sequenceId}',
            path_params={'sequenceId': sequence_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_schedules_sequence(
        self,
        *,
        sequence_id: str,
        body: _schemas.SequenceSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SequenceSchedule:
        """Update a new sequence schedule.

        PUT /api/v2/outbound/schedules/sequences/{sequenceId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignSequenceSchedule:edit, outbound:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-sequences--sequenceId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/schedules/sequences/{sequenceId}',
            path_params={'sequenceId': sequence_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_schedules_sequence(
        self,
        *,
        sequence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a dialer sequence schedule.

        DELETE /api/v2/outbound/schedules/sequences/{sequenceId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignSequenceSchedule:delete, outbound:schedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-sequences--sequenceId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/schedules/sequences/{sequenceId}',
            path_params={'sequenceId': sequence_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_schedules_whatsappcampaigns(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppCampaignScheduleEntityListing:
        """Query for a list of WhatsApp campaign schedules.

        GET /api/v2/outbound/schedules/whatsappcampaigns
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:whatsAppCampaign:viewSchedule, outbound:whatsAppCampaignSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-whatsappcampaigns
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/whatsappcampaigns',
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_schedules_whatsappcampaign(
        self,
        *,
        whats_app_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppCampaignSchedule:
        """Get a WhatsApp campaign schedule.

        GET /api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:whatsAppCampaign:viewSchedule, outbound:whatsAppCampaignSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-whatsappcampaigns--whatsAppCampaignId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}',
            path_params={'whatsAppCampaignId': whats_app_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_schedules_whatsappcampaign(
        self,
        *,
        whats_app_campaign_id: str,
        body: _schemas.WhatsAppCampaignSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppCampaignSchedule:
        """Update a WhatsApp campaign schedule.

        PUT /api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:whatsAppCampaign:editSchedule, outbound:whatsAppCampaignSchedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-whatsappcampaigns--whatsAppCampaignId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}',
            path_params={'whatsAppCampaignId': whats_app_campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_schedules_whatsappcampaign(
        self,
        *,
        whats_app_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a WhatsApp campaign schedule.

        DELETE /api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:whatsAppCampaign:deleteSchedule, outbound:whatsAppCampaignSchedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-whatsappcampaigns--whatsAppCampaignId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}',
            path_params={'whatsAppCampaignId': whats_app_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_sequences(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignSequenceEntityListing:
        """Query a list of dialer campaign sequences.

        GET /api/v2/outbound/sequences
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignSequence:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-sequences
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/sequences',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_outbound_sequences(
        self,
        *,
        body: _schemas.CampaignSequence | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignSequence:
        """Create a new campaign sequence.

        POST /api/v2/outbound/sequences
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignSequence:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-sequences
        """
        return self._http.request(
            method='POST',
            path='/api/v2/outbound/sequences',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_sequence(
        self,
        *,
        sequence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignSequence:
        """Get a dialer campaign sequence.

        GET /api/v2/outbound/sequences/{sequenceId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignSequence:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-sequences--sequenceId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/sequences/{sequenceId}',
            path_params={'sequenceId': sequence_id},
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_sequence(
        self,
        *,
        sequence_id: str,
        body: _schemas.CampaignSequence | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignSequence:
        """Update a new campaign sequence.

        PUT /api/v2/outbound/sequences/{sequenceId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignSequence:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-sequences--sequenceId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/sequences/{sequenceId}',
            path_params={'sequenceId': sequence_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_outbound_sequence(
        self,
        *,
        sequence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a dialer campaign sequence.

        DELETE /api/v2/outbound/sequences/{sequenceId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignSequence:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-sequences--sequenceId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/outbound/sequences/{sequenceId}',
            path_params={'sequenceId': sequence_id},
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundSettings:
        """Get the outbound settings for this organization

        GET /api/v2/outbound/settings
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-settings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/settings',
            headers=headers,
            timeout=timeout,
        )

    def patch_outbound_settings(
        self,
        *,
        body: _schemas.OutboundSettings | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the outbound settings for this organization

        PATCH /api/v2/outbound/settings
        OAuth Scopes: outbound
        Permissions (ANY): outbound:settings:edit
        Query params: useMaxCallsPerAgentDecimal
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-settings
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/outbound/settings',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_outbound_wrapupcodemappings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapUpCodeMapping:
        """Get the Dialer wrap up code mapping.

        GET /api/v2/outbound/wrapupcodemappings
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:wrapUpCodeMapping:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-wrapupcodemappings
        """
        return self._http.request(
            method='GET',
            path='/api/v2/outbound/wrapupcodemappings',
            headers=headers,
            timeout=timeout,
        )

    def put_outbound_wrapupcodemappings(
        self,
        *,
        body: _schemas.WrapUpCodeMapping | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapUpCodeMapping:
        """Update the Dialer wrap up code mapping.

        PUT /api/v2/outbound/wrapupcodemappings
        OAuth Scopes: outbound
        Permissions (ANY): outbound:wrapUpCodeMapping:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-wrapupcodemappings
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/outbound/wrapupcodemappings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncOutboundApi:
    """Asynchronous Outbound API (180 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_outbound_attemptlimits(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AttemptLimitsEntityListing:
        """Query attempt limits list

        GET /api/v2/outbound/attemptlimits
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:attemptLimits:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-attemptlimits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/attemptlimits',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_attemptlimits(
        self,
        *,
        body: _schemas.AttemptLimits | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AttemptLimits:
        """Create attempt limits

        POST /api/v2/outbound/attemptlimits
        OAuth Scopes: outbound
        Permissions (ANY): outbound:attemptLimits:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-attemptlimits
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/attemptlimits',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_attemptlimit(
        self,
        *,
        attempt_limits_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AttemptLimits:
        """Get attempt limits

        GET /api/v2/outbound/attemptlimits/{attemptLimitsId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:attemptLimits:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-attemptlimits--attemptLimitsId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/attemptlimits/{attemptLimitsId}',
            path_params={'attemptLimitsId': attempt_limits_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_attemptlimit(
        self,
        *,
        attempt_limits_id: str,
        body: _schemas.AttemptLimits | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AttemptLimits:
        """Update attempt limits

        PUT /api/v2/outbound/attemptlimits/{attemptLimitsId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:attemptLimits:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-attemptlimits--attemptLimitsId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/attemptlimits/{attemptLimitsId}',
            path_params={'attemptLimitsId': attempt_limits_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_attemptlimit(
        self,
        *,
        attempt_limits_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete attempt limits

        DELETE /api/v2/outbound/attemptlimits/{attemptLimitsId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:attemptLimits:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-attemptlimits--attemptLimitsId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/attemptlimits/{attemptLimitsId}',
            path_params={'attemptLimitsId': attempt_limits_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_callabletimesets(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallableTimeSetEntityListing:
        """Query callable time set list

        GET /api/v2/outbound/callabletimesets
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:callableTimeSet:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-callabletimesets
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/callabletimesets',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_callabletimesets(
        self,
        *,
        body: _schemas.CallableTimeSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallableTimeSet:
        """Create callable time set

        POST /api/v2/outbound/callabletimesets
        OAuth Scopes: outbound
        Permissions (ANY): outbound:callableTimeSet:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-callabletimesets
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/callabletimesets',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_callabletimeset(
        self,
        *,
        callable_time_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallableTimeSet:
        """Get callable time set

        GET /api/v2/outbound/callabletimesets/{callableTimeSetId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:callableTimeSet:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-callabletimesets--callableTimeSetId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/callabletimesets/{callableTimeSetId}',
            path_params={'callableTimeSetId': callable_time_set_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_callabletimeset(
        self,
        *,
        callable_time_set_id: str,
        body: _schemas.CallableTimeSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CallableTimeSet:
        """Update callable time set

        PUT /api/v2/outbound/callabletimesets/{callableTimeSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:callableTimeSet:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-callabletimesets--callableTimeSetId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/callabletimesets/{callableTimeSetId}',
            path_params={'callableTimeSetId': callable_time_set_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_callabletimeset(
        self,
        *,
        callable_time_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete callable time set

        DELETE /api/v2/outbound/callabletimesets/{callableTimeSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:callableTimeSet:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-callabletimesets--callableTimeSetId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/callabletimesets/{callableTimeSetId}',
            path_params={'callableTimeSetId': callable_time_set_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_callanalysisresponsesets(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseSetEntityListing:
        """Query a list of dialer call analysis response sets.

        GET /api/v2/outbound/callanalysisresponsesets
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:responseSet:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-callanalysisresponsesets
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/callanalysisresponsesets',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_callanalysisresponsesets(
        self,
        *,
        body: _schemas.ResponseSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseSet:
        """Create a dialer call analysis response set.

        POST /api/v2/outbound/callanalysisresponsesets
        OAuth Scopes: outbound
        Permissions (ANY): outbound:responseSet:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-callanalysisresponsesets
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/callanalysisresponsesets',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_callanalysisresponseset(
        self,
        *,
        call_analysis_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseSet:
        """Get a dialer call analysis response set.

        GET /api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:responseSet:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-callanalysisresponsesets--callAnalysisSetId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}',
            path_params={'callAnalysisSetId': call_analysis_set_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_callanalysisresponseset(
        self,
        *,
        call_analysis_set_id: str,
        body: _schemas.ResponseSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ResponseSet:
        """Update a dialer call analysis response set.

        PUT /api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:responseSet:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-callanalysisresponsesets--callAnalysisSetId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}',
            path_params={'callAnalysisSetId': call_analysis_set_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_callanalysisresponseset(
        self,
        *,
        call_analysis_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a dialer call analysis response set.

        DELETE /api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:responseSet:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-callanalysisresponsesets--callAnalysisSetId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/callanalysisresponsesets/{callAnalysisSetId}',
            path_params={'callAnalysisSetId': call_analysis_set_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaignrules(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignRuleEntityListing:
        """Query Campaign Rule list

        GET /api/v2/outbound/campaignrules
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignRule:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaignrules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaignrules',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_campaignrules(
        self,
        *,
        body: _schemas.CampaignRule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignRule:
        """Create Campaign Rule

        POST /api/v2/outbound/campaignrules
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignRule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaignrules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/campaignrules',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaignrule(
        self,
        *,
        campaign_rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignRule:
        """Get Campaign Rule

        GET /api/v2/outbound/campaignrules/{campaignRuleId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignRule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaignrules--campaignRuleId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaignrules/{campaignRuleId}',
            path_params={'campaignRuleId': campaign_rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_campaignrule(
        self,
        *,
        campaign_rule_id: str,
        body: _schemas.CampaignRule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignRule:
        """Update Campaign Rule

        PUT /api/v2/outbound/campaignrules/{campaignRuleId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignRule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-campaignrules--campaignRuleId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/campaignrules/{campaignRuleId}',
            path_params={'campaignRuleId': campaign_rule_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_campaignrule(
        self,
        *,
        campaign_rule_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Campaign Rule

        DELETE /api/v2/outbound/campaignrules/{campaignRuleId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignRule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-campaignrules--campaignRuleId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/campaignrules/{campaignRuleId}',
            path_params={'campaignRuleId': campaign_rule_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaigns(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignEntityListing:
        """Query a list of dialer campaigns.

        GET /api/v2/outbound/campaigns
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Query params: pageSize, pageNumber, filterType, name, id, contactListId, dncListIds, distributionQueueId, edgeGroupId, callAnalysisResponseSetId, divisionId, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_campaigns(
        self,
        *,
        body: _schemas.Campaign | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Campaign:
        """Create a campaign.

        POST /api/v2/outbound/campaigns
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:add
        Query params: useMaxCallsPerAgentDecimal
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaigns_all(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonCampaignEntityListing:
        """Query across all types of campaigns by division

        GET /api/v2/outbound/campaigns/all
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view, outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
        Query params: pageSize, pageNumber, id, name, divisionId, mediaType, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns-all
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/all',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi', 'mediaType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaigns_all_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CommonCampaignDivisionViewEntityListing:
        """Query across all types of campaigns

        GET /api/v2/outbound/campaigns/all/divisionviews
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:search, outbound:emailCampaign:search, outbound:messagingCampaign:search, outbound:whatsAppCampaign:search
        Query params: pageSize, pageNumber, id, name, divisionId, mediaType, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns-all-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/all/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi', 'mediaType': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaigns_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignDivisionViewListing:
        """Query a list of basic Campaign information objects

        GET /api/v2/outbound/campaigns/divisionviews
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:campaign:search
        Query params: pageSize, pageNumber, filterType, name, id, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaigns_divisionview(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignDivisionView:
        """Get a basic Campaign information object

        GET /api/v2/outbound/campaigns/divisionviews/{campaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:campaign:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns-divisionviews--campaignId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/divisionviews/{campaignId}',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_campaigns_performance_query(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignPerformanceDataListing:
        """Get performance data for a list of campaigns

        POST /api/v2/outbound/campaigns/performance/query
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view, outbound:performance:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns-performance-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns/performance/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_campaigns_progress(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.CampaignProgress]:
        """Get progress for a list of campaigns

        POST /api/v2/outbound/campaigns/progress
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns-progress
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns/progress',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaign(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Campaign:
        """Get dialer campaign.

        GET /api/v2/outbound/campaigns/{campaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_campaign(
        self,
        *,
        campaign_id: str,
        body: _schemas.Campaign | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Campaign:
        """Update a campaign.

        PUT /api/v2/outbound/campaigns/{campaignId}
        OAuth Scopes: outbound
        Permissions (ALL): outbound:campaign:edit
        Query params: useMaxCallsPerAgentDecimal
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-campaigns--campaignId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_outbound_campaign(
        self,
        *,
        campaign_id: str,
        body: _schemas.CampaignPatchRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update a campaign.

        PATCH /api/v2/outbound/campaigns/{campaignId}
        OAuth Scopes: outbound
        Permissions (ALL): outbound:campaign:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-campaigns--campaignId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/outbound/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_campaign(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Campaign:
        """Delete a campaign.

        DELETE /api/v2/outbound/campaigns/{campaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-campaigns--campaignId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_campaign_agentownedmappingpreview(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Empty | None:
        """Initiate request for a preview of how agents will be mapped to this campaign's contact list.

        POST /api/v2/outbound/campaigns/{campaignId}/agentownedmappingpreview
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): directory:user:view, outbound:campaign:view, outbound:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns--campaignId--agentownedmappingpreview
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns/{campaignId}/agentownedmappingpreview',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaign_agentownedmappingpreview_results(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AgentOwnedMappingPreviewListing | None:
        """Get a preview of how agents will be mapped to this campaign's contact list.

        GET /api/v2/outbound/campaigns/{campaignId}/agentownedmappingpreview/results
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:campaign:view, outbound:contact:view, routing:queue:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--agentownedmappingpreview-results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/agentownedmappingpreview/results',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_campaign_agent(
        self,
        *,
        campaign_id: str,
        user_id: str,
        body: _schemas.Agent | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> str:
        """Send notification that an agent's state changed

        PUT /api/v2/outbound/campaigns/{campaignId}/agents/{userId}
        OAuth Scopes: outbound
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-campaigns--campaignId--agents--userId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/campaigns/{campaignId}/agents/{userId}',
            path_params={'campaignId': campaign_id, 'userId': user_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_campaign_callback_schedule(
        self,
        *,
        campaign_id: str,
        body: _schemas.ContactCallbackRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactCallbackRequest:
        """Schedule a Callback for a Dialer Campaign (Deprecated)

        POST /api/v2/outbound/campaigns/{campaignId}/callback/schedule
        OAuth Scopes: outbound
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns--campaignId--callback-schedule
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns/{campaignId}/callback/schedule',
            path_params={'campaignId': campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaign_diagnostics(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignDiagnostics:
        """Get campaign diagnostics

        GET /api/v2/outbound/campaigns/{campaignId}/diagnostics
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--diagnostics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/diagnostics',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaign_interactions(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignInteractions:
        """Get dialer campaign interactions.

        GET /api/v2/outbound/campaigns/{campaignId}/interactions
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--interactions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/interactions',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaign_linedistribution(
        self,
        *,
        campaign_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignOutboundLinesDistribution:
        """Get line distribution information for campaigns using same Edge Group or Site as given campaign

        GET /api/v2/outbound/campaigns/{campaignId}/linedistribution
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:lineDistribution:view
        Query params: includeOnlyActiveCampaigns, edgeGroupId, siteId, useWeight, relativeWeight, outboundLineCount
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--linedistribution
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/linedistribution',
            path_params={'campaignId': campaign_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaign_progress(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignProgress:
        """Get campaign progress

        GET /api/v2/outbound/campaigns/{campaignId}/progress
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--progress
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/progress',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_campaign_progress(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Reset campaign progress and recycle the campaign

        DELETE /api/v2/outbound/campaigns/{campaignId}/progress
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:edit, outbound:campaign:recycle
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-campaigns--campaignId--progress
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/campaigns/{campaignId}/progress',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaign_skillcombinations(
        self,
        *,
        campaign_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.PagedSkillCombinationListing:
        """Get the remaining and total contact count for each skill combination in a skills campaign

        GET /api/v2/outbound/campaigns/{campaignId}/skillcombinations
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--skillcombinations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/skillcombinations',
            path_params={'campaignId': campaign_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_campaign_start(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Start the campaign

        POST /api/v2/outbound/campaigns/{campaignId}/start
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:start
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns--campaignId--start
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns/{campaignId}/start',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_campaign_stats(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignStats:
        """Get statistics about a Dialer Campaign

        GET /api/v2/outbound/campaigns/{campaignId}/stats
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-campaigns--campaignId--stats
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/campaigns/{campaignId}/stats',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_campaign_stop(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Stop the campaign

        POST /api/v2/outbound/campaigns/{campaignId}/stop
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:stop
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-campaigns--campaignId--stop
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/campaigns/{campaignId}/stop',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlistfilters(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListFilterEntityListing:
        """Query Contact list filters

        GET /api/v2/outbound/contactlistfilters
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactListFilter:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder, contactListId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlistfilters
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlistfilters',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlistfilters(
        self,
        *,
        body: _schemas.ContactListFilter | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListFilter:
        """Create Contact List Filter

        POST /api/v2/outbound/contactlistfilters
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListFilter:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlistfilters
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlistfilters',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlistfilters_bulk_retrieve(
        self,
        *,
        body: _schemas.ContactListFilterBulkRetrieveBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListFilterEntityListing:
        """Retrieve multiple contact list filters

        POST /api/v2/outbound/contactlistfilters/bulk/retrieve
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactListFilter:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlistfilters-bulk-retrieve
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlistfilters/bulk/retrieve',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlistfilters_preview(
        self,
        *,
        body: _schemas.ContactListFilter | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FilterPreviewResponse:
        """Get a preview of the output of a contact list filter

        POST /api/v2/outbound/contactlistfilters/preview
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlistfilters-preview
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlistfilters/preview',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlistfilter(
        self,
        *,
        contact_list_filter_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListFilter:
        """Get Contact list filter

        GET /api/v2/outbound/contactlistfilters/{contactListFilterId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactListFilter:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlistfilters--contactListFilterId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlistfilters/{contactListFilterId}',
            path_params={'contactListFilterId': contact_list_filter_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_contactlistfilter(
        self,
        *,
        contact_list_filter_id: str,
        body: _schemas.ContactListFilter | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListFilter:
        """Update Contact List Filter

        PUT /api/v2/outbound/contactlistfilters/{contactListFilterId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListFilter:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-contactlistfilters--contactListFilterId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/contactlistfilters/{contactListFilterId}',
            path_params={'contactListFilterId': contact_list_filter_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_contactlistfilter(
        self,
        *,
        contact_list_filter_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Contact List Filter

        DELETE /api/v2/outbound/contactlistfilters/{contactListFilterId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListFilter:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlistfilters--contactListFilterId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlistfilters/{contactListFilterId}',
            path_params={'contactListFilterId': contact_list_filter_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlists(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListEntityListing:
        """Query a list of contact lists.

        GET /api/v2/outbound/contactlists
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactList:view
        Query params: includeImportStatus, includeSize, pageSize, pageNumber, allowEmptyResult, filterType, name, id, divisionId, timeZone, dateExpiration, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists',
            query=query,
            query_collection_formats={'id': 'multi', 'divisionId': 'multi', 'dateExpiration': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlists(
        self,
        *,
        body: _schemas.ContactList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactList:
        """Create a contact List.

        POST /api/v2/outbound/contactlists
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactList:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_contactlists(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete multiple contact lists.

        DELETE /api/v2/outbound/contactlists
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactList:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlists
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlists',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlists_bulk_update(
        self,
        *,
        body: _schemas.ContactListsBulkEditRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListsBulkEditResponse:
        """Bulk update contact lists.

        POST /api/v2/outbound/contactlists/bulk/update
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactList:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists-bulk-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/bulk/update',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlists_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListDivisionViewListing:
        """Query a list of simplified contact list objects.

        GET /api/v2/outbound/contactlists/divisionviews
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:contactList:search
        Query params: includeImportStatus, includeSize, pageSize, pageNumber, filterType, name, id, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlists_divisionview(
        self,
        *,
        contact_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListDivisionView:
        """Get a basic ContactList information object

        GET /api/v2/outbound/contactlists/divisionviews/{contactListId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:contactList:search
        Query params: includeImportStatus, includeSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists-divisionviews--contactListId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/divisionviews/{contactListId}',
            path_params={'contactListId': contact_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlists_uploads(
        self,
        *,
        body: _schemas.ContactListUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Generate presigned upload URL for contact list.

        POST /api/v2/outbound/contactlists/uploads
        OAuth Scopes: upload
        Permissions (ANY): outbound:contactList:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists-uploads
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/uploads',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlist(
        self,
        *,
        contact_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactList:
        """Get a dialer contact list.

        GET /api/v2/outbound/contactlists/{contactListId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactList:view
        Query params: includeImportStatus, includeSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}',
            path_params={'contactListId': contact_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_contactlist(
        self,
        *,
        contact_list_id: str,
        body: _schemas.ContactList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactList:
        """Update a contact list.

        PUT /api/v2/outbound/contactlists/{contactListId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactList:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-contactlists--contactListId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/contactlists/{contactListId}',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_contactlist(
        self,
        *,
        contact_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a contact list.

        DELETE /api/v2/outbound/contactlists/{contactListId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactList:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlists--contactListId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlists/{contactListId}',
            path_params={'contactListId': contact_list_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlist_clear(
        self,
        *,
        contact_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes all contacts out of a list. All outstanding recalls or rule-scheduled callbacks for non-preview campaigns configured with the contactlist will be cancelled.

        POST /api/v2/outbound/contactlists/{contactListId}/clear
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--clear
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/clear',
            path_params={'contactListId': contact_list_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlist_contacts(
        self,
        *,
        contact_list_id: str,
        body: list[_schemas.WritableDialerContact] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.DialerContact]:
        """Add contacts to a contact list.

        POST /api/v2/outbound/contactlists/{contactListId}/contacts
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:add
        Query params: priority, clearSystemData, doNotQueue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts',
            path_params={'contactListId': contact_list_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_contactlist_contacts(
        self,
        *,
        contact_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete contacts from a contact list. Only contacts that are not in use by any campaign will be deleted

        DELETE /api/v2/outbound/contactlists/{contactListId}/contacts
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:delete
        Query params: contactIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlists--contactListId--contacts
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts',
            path_params={'contactListId': contact_list_id},
            query=query,
            query_collection_formats={'contactIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlist_contacts_bulk(
        self,
        *,
        contact_list_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.DialerContact]:
        """Get contacts from a contact list.

        POST /api/v2/outbound/contactlists/{contactListId}/contacts/bulk
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-bulk
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/bulk',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlist_contacts_bulk_jobs(
        self,
        *,
        contact_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsBulkOperationJobListing:
        """Get 10 most recent bulk operation jobs associated with contact list.

        GET /api/v2/outbound/contactlists/{contactListId}/contacts/bulk/jobs
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--contacts-bulk-jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/bulk/jobs',
            path_params={'contactListId': contact_list_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlist_contacts_bulk_job(
        self,
        *,
        contact_list_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsBulkOperationJob:
        """Get bulk operation job.

        GET /api/v2/outbound/contactlists/{contactListId}/contacts/bulk/jobs/{jobId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--contacts-bulk-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/bulk/jobs/{jobId}',
            path_params={'contactListId': contact_list_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlist_contacts_bulk_remove(
        self,
        *,
        contact_list_id: str,
        body: _schemas.ContactBulkSearchParameters | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsBulkOperationJob:
        """Start an async job to delete contacts using a filter.

        POST /api/v2/outbound/contactlists/{contactListId}/contacts/bulk/remove
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-bulk-remove
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/bulk/remove',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlist_contacts_bulk_update(
        self,
        *,
        contact_list_id: str,
        body: _schemas.ContactBulkEditRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactsBulkOperationJob:
        """Start an async job to bulk edit contacts.

        POST /api/v2/outbound/contactlists/{contactListId}/contacts/bulk/update
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-bulk-update
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/bulk/update',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlist_contacts_search(
        self,
        *,
        contact_list_id: str,
        body: _schemas.ContactListingRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListingResponse:
        """Query contacts from a contact list.

        POST /api/v2/outbound/contactlists/{contactListId}/contacts/search
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-search
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/search',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlist_contacts_search_counts(
        self,
        *,
        contact_list_id: str,
        body: _schemas.ContactSearchCountRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactSearchCountResponse:
        """Count contacts from a contact list matching filter criteria.

        POST /api/v2/outbound/contactlists/{contactListId}/contacts/search/counts
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--contacts-search-counts
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/search/counts',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlist_contact(
        self,
        *,
        contact_list_id: str,
        contact_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialerContact:
        """Get a contact.

        GET /api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contact:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--contacts--contactId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}',
            path_params={'contactListId': contact_list_id, 'contactId': contact_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_contactlist_contact(
        self,
        *,
        contact_list_id: str,
        contact_id: str,
        body: _schemas.DialerContact | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialerContact:
        """Update a contact.

        PUT /api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-contactlists--contactListId--contacts--contactId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}',
            path_params={'contactListId': contact_list_id, 'contactId': contact_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_contactlist_contact(
        self,
        *,
        contact_list_id: str,
        contact_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a contact.

        DELETE /api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contact:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlists--contactListId--contacts--contactId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlists/{contactListId}/contacts/{contactId}',
            path_params={'contactListId': contact_list_id, 'contactId': contact_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlist_export(
        self,
        *,
        contact_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExportUri:
        """Get the URI of a contact list export.

        GET /api/v2/outbound/contactlists/{contactListId}/export
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:contact:view, outbound:contactList:view
        Query params: download
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--export
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}/export',
            path_params={'contactListId': contact_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlist_export(
        self,
        *,
        contact_list_id: str,
        body: _schemas.ContactsExportRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEntityRef:
        """Initiate the export of a contact list.

        POST /api/v2/outbound/contactlists/{contactListId}/export
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:contact:view, outbound:contactList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlists--contactListId--export
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlists/{contactListId}/export',
            path_params={'contactListId': contact_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlist_importstatus(
        self,
        *,
        contact_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportStatus:
        """Get dialer contactList import status.

        GET /api/v2/outbound/contactlists/{contactListId}/importstatus
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--importstatus
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}/importstatus',
            path_params={'contactListId': contact_list_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlist_timezonemappingpreview(
        self,
        *,
        contact_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.TimeZoneMappingPreview:
        """Preview the result of applying Automatic Time Zone Mapping to a contact list

        GET /api/v2/outbound/contactlists/{contactListId}/timezonemappingpreview
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlists--contactListId--timezonemappingpreview
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlists/{contactListId}/timezonemappingpreview',
            path_params={'contactListId': contact_list_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlisttemplates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListTemplateEntityListing:
        """Query a list of contact list templates

        GET /api/v2/outbound/contactlisttemplates
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactListTemplate:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, timeZone, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlisttemplates
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlisttemplates',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlisttemplates(
        self,
        *,
        body: _schemas.ContactListTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListTemplate:
        """Create Contact List Template

        POST /api/v2/outbound/contactlisttemplates
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListTemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlisttemplates
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlisttemplates',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_contactlisttemplates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete multiple contact list templates.

        DELETE /api/v2/outbound/contactlisttemplates
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListTemplate:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlisttemplates
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlisttemplates',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlisttemplates_bulk_add(
        self,
        *,
        body: list[_schemas.ContactListTemplate] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListTemplateEntityListing:
        """Add multiple contact list templates

        POST /api/v2/outbound/contactlisttemplates/bulk/add
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListTemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlisttemplates-bulk-add
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlisttemplates/bulk/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_contactlisttemplates_bulk_retrieve(
        self,
        *,
        body: _schemas.ContactListTemplateBulkRetrieveBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListTemplateEntityListing:
        """Get multiple contact list templates

        POST /api/v2/outbound/contactlisttemplates/bulk/retrieve
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactListTemplate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-contactlisttemplates-bulk-retrieve
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/contactlisttemplates/bulk/retrieve',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_contactlisttemplate(
        self,
        *,
        contact_list_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListTemplate:
        """Get Contact List Template

        GET /api/v2/outbound/contactlisttemplates/{contactListTemplateId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:contactListTemplate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-contactlisttemplates--contactListTemplateId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/contactlisttemplates/{contactListTemplateId}',
            path_params={'contactListTemplateId': contact_list_template_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_contactlisttemplate(
        self,
        *,
        contact_list_template_id: str,
        body: _schemas.ContactListTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ContactListTemplate:
        """Update a contact list template.

        PUT /api/v2/outbound/contactlisttemplates/{contactListTemplateId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListTemplate:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-contactlisttemplates--contactListTemplateId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/contactlisttemplates/{contactListTemplateId}',
            path_params={'contactListTemplateId': contact_list_template_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_contactlisttemplate(
        self,
        *,
        contact_list_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Contact List Template

        DELETE /api/v2/outbound/contactlisttemplates/{contactListTemplateId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:contactListTemplate:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-contactlisttemplates--contactListTemplateId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/contactlisttemplates/{contactListTemplateId}',
            path_params={'contactListTemplateId': contact_list_template_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_conversation_dnc(
        self,
        *,
        conversation_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Add phone numbers to a Dialer DNC list.

        POST /api/v2/outbound/conversations/{conversationId}/dnc
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-conversations--conversationId--dnc
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/conversations/{conversationId}/dnc',
            path_params={'conversationId': conversation_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_diagnostics_campaigns_currentstate_bulk(
        self,
        *,
        body: _schemas.CampaignDiagnosticCurrentStateBulkRetrieveBody | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignDiagnosticCurrentStateEntityListing:
        """Get current state for multiple campaigns

        POST /api/v2/outbound/diagnostics/campaigns/currentstate/bulk
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignDiagnosticCurrentState:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-diagnostics-campaigns-currentstate-bulk
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/diagnostics/campaigns/currentstate/bulk',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_diagnostics_campaign_currentstate(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignDiagnosticCurrentState:
        """Get current state for a campaign

        GET /api/v2/outbound/diagnostics/campaigns/{campaignId}/currentstate
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignDiagnosticCurrentState:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-diagnostics-campaigns--campaignId--currentstate
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/diagnostics/campaigns/{campaignId}/currentstate',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_diagnostics_campaign_summary(
        self,
        *,
        campaign_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignDiagnosticSummary:
        """Get diagnostic summary for a single campaign

        GET /api/v2/outbound/diagnostics/campaigns/{campaignId}/summary
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignDiagnostic:view
        Query params: start, end
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-diagnostics-campaigns--campaignId--summary
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/diagnostics/campaigns/{campaignId}/summary',
            path_params={'campaignId': campaign_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_digitalrulesets(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DigitalRuleSetEntityListing:
        """Query a list of Outbound Digital Rule Sets

        GET /api/v2/outbound/digitalrulesets
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:digitalRuleSet:view
        Query params: pageSize, pageNumber, sortBy, sortOrder, name, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-digitalrulesets
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/digitalrulesets',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_digitalrulesets(
        self,
        *,
        body: _schemas.DigitalRuleSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DigitalRuleSet:
        """Create an Outbound Digital Rule Set

        POST /api/v2/outbound/digitalrulesets
        OAuth Scopes: outbound
        Permissions (ANY): outbound:digitalRuleSet:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-digitalrulesets
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/digitalrulesets',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_digitalruleset(
        self,
        *,
        digital_rule_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DigitalRuleSet:
        """Get an Outbound Digital Rule Set

        GET /api/v2/outbound/digitalrulesets/{digitalRuleSetId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:digitalRuleSet:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-digitalrulesets--digitalRuleSetId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/digitalrulesets/{digitalRuleSetId}',
            path_params={'digitalRuleSetId': digital_rule_set_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_digitalruleset(
        self,
        *,
        digital_rule_set_id: str,
        body: _schemas.DigitalRuleSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DigitalRuleSet:
        """Update an Outbound Digital Rule Set

        PUT /api/v2/outbound/digitalrulesets/{digitalRuleSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:digitalRuleSet:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-digitalrulesets--digitalRuleSetId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/digitalrulesets/{digitalRuleSetId}',
            path_params={'digitalRuleSetId': digital_rule_set_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_digitalruleset(
        self,
        *,
        digital_rule_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an Outbound Digital Rule Set

        DELETE /api/v2/outbound/digitalrulesets/{digitalRuleSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:digitalRuleSet:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-digitalrulesets--digitalRuleSetId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/digitalrulesets/{digitalRuleSetId}',
            path_params={'digitalRuleSetId': digital_rule_set_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_dnclists(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DncListEntityListing:
        """Query dialer DNC lists

        GET /api/v2/outbound/dnclists
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:dncList:view
        Query params: includeImportStatus, includeSize, pageSize, pageNumber, allowEmptyResult, filterType, name, dncSourceType, divisionId, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/dnclists',
            query=query,
            query_collection_formats={'divisionId': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_dnclists(
        self,
        *,
        body: _schemas.DncListCreate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DncList:
        """Create dialer DNC list

        POST /api/v2/outbound/dnclists
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dncList:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/dnclists',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_dnclists_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DncListDivisionViewListing:
        """Query a list of simplified dnc list objects.

        GET /api/v2/outbound/dnclists/divisionviews
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:dncList:search
        Query params: includeImportStatus, includeSize, pageSize, pageNumber, filterType, name, dncSourceType, id, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/dnclists/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_dnclists_divisionview(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DncListDivisionView:
        """Get a basic DncList information object

        GET /api/v2/outbound/dnclists/divisionviews/{dncListId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:dncList:search
        Query params: includeImportStatus, includeSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists-divisionviews--dncListId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/dnclists/divisionviews/{dncListId}',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_dnclists_uploads(
        self,
        *,
        body: _schemas.DNCListUploadUrlRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UploadUrlResponse:
        """Generate presigned upload URL for dnc list.

        POST /api/v2/outbound/dnclists/uploads
        OAuth Scopes: upload
        Permissions (ANY): outbound:dncList:upload
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists-uploads
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/dnclists/uploads',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_dnclist(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DncList:
        """Get dialer DNC list

        GET /api/v2/outbound/dnclists/{dncListId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:dncList:view
        Query params: includeImportStatus, includeSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists--dncListId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/dnclists/{dncListId}',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_dnclist(
        self,
        *,
        dnc_list_id: str,
        body: _schemas.DncList | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DncList:
        """Update dialer DNC list

        PUT /api/v2/outbound/dnclists/{dncListId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dncList:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-dnclists--dncListId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/dnclists/{dncListId}',
            path_params={'dncListId': dnc_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_dnclist(
        self,
        *,
        dnc_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete dialer DNC list

        DELETE /api/v2/outbound/dnclists/{dncListId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dncList:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/dnclists/{dncListId}',
            path_params={'dncListId': dnc_list_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_outbound_dnclist_customexclusioncolumns(
        self,
        *,
        dnc_list_id: str,
        body: _schemas.DncPatchCustomExclusionColumnsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add entries to or delete entries from a DNC list.

        PATCH /api/v2/outbound/dnclists/{dncListId}/customexclusioncolumns
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-dnclists--dncListId--customexclusioncolumns
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/outbound/dnclists/{dncListId}/customexclusioncolumns',
            path_params={'dncListId': dnc_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_dnclist_customexclusioncolumns(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes all or expired custom exclusion column entries from a DNC list.

        DELETE /api/v2/outbound/dnclists/{dncListId}/customexclusioncolumns
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:delete
        Query params: expiredOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId--customexclusioncolumns
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/dnclists/{dncListId}/customexclusioncolumns',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_dnclist_emailaddresses(
        self,
        *,
        dnc_list_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add email addresses to a DNC list.

        POST /api/v2/outbound/dnclists/{dncListId}/emailaddresses
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists--dncListId--emailaddresses
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/dnclists/{dncListId}/emailaddresses',
            path_params={'dncListId': dnc_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_outbound_dnclist_emailaddresses(
        self,
        *,
        dnc_list_id: str,
        body: _schemas.DncPatchEmailsRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add emails to or Delete emails from a DNC list.

        PATCH /api/v2/outbound/dnclists/{dncListId}/emailaddresses
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-dnclists--dncListId--emailaddresses
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/outbound/dnclists/{dncListId}/emailaddresses',
            path_params={'dncListId': dnc_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_dnclist_emailaddresses(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes all or expired email addresses from a DNC list.

        DELETE /api/v2/outbound/dnclists/{dncListId}/emailaddresses
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:delete
        Query params: expiredOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId--emailaddresses
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/dnclists/{dncListId}/emailaddresses',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_dnclist_export(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExportUri:
        """Get the URI of a DNC list export.

        GET /api/v2/outbound/dnclists/{dncListId}/export
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:dnc:view, outbound:dncList:view
        Query params: download
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists--dncListId--export
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/dnclists/{dncListId}/export',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_dnclist_export(
        self,
        *,
        dnc_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DomainEntityRef:
        """Initiate the export of a dnc list.

        POST /api/v2/outbound/dnclists/{dncListId}/export
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ALL): outbound:dnc:view, outbound:dncList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists--dncListId--export
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/dnclists/{dncListId}/export',
            path_params={'dncListId': dnc_list_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_dnclist_importstatus(
        self,
        *,
        dnc_list_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportStatus:
        """Get dialer dncList import status.

        GET /api/v2/outbound/dnclists/{dncListId}/importstatus
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:dncList:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-dnclists--dncListId--importstatus
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/dnclists/{dncListId}/importstatus',
            path_params={'dncListId': dnc_list_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_dnclist_phonenumbers(
        self,
        *,
        dnc_list_id: str,
        body: list[str] | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Add phone numbers to a DNC list.

        POST /api/v2/outbound/dnclists/{dncListId}/phonenumbers
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:add
        Query params: expirationDateTime
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-dnclists--dncListId--phonenumbers
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/dnclists/{dncListId}/phonenumbers',
            path_params={'dncListId': dnc_list_id},
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def patch_outbound_dnclist_phonenumbers(
        self,
        *,
        dnc_list_id: str,
        body: _schemas.DncPatchPhoneNumbersRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add numbers to or delete numbers from a DNC list.

        PATCH /api/v2/outbound/dnclists/{dncListId}/phonenumbers
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-dnclists--dncListId--phonenumbers
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/outbound/dnclists/{dncListId}/phonenumbers',
            path_params={'dncListId': dnc_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_dnclist_phonenumbers(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes all or expired phone numbers from a DNC list.

        DELETE /api/v2/outbound/dnclists/{dncListId}/phonenumbers
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:delete
        Query params: expiredOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId--phonenumbers
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/dnclists/{dncListId}/phonenumbers',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def patch_outbound_dnclist_whatsappnumbers(
        self,
        *,
        dnc_list_id: str,
        body: _schemas.DncPatchWhatsAppNumbersRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Add entries to or delete entries from a DNC list.

        PATCH /api/v2/outbound/dnclists/{dncListId}/whatsappnumbers
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-dnclists--dncListId--whatsappnumbers
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/outbound/dnclists/{dncListId}/whatsappnumbers',
            path_params={'dncListId': dnc_list_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_dnclist_whatsappnumbers(
        self,
        *,
        dnc_list_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deletes all or expired whatsApp numbers from a DNC list.

        DELETE /api/v2/outbound/dnclists/{dncListId}/whatsappnumbers
        OAuth Scopes: outbound
        Permissions (ANY): outbound:dnc:delete
        Query params: expiredOnly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-dnclists--dncListId--whatsappnumbers
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/dnclists/{dncListId}/whatsappnumbers',
            path_params={'dncListId': dnc_list_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_events(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DialerEventEntityListing:
        """Query Event Logs

        GET /api/v2/outbound/events
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:eventLog:view
        Query params: pageSize, pageNumber, filterType, category, level, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-events
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/events',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_event(
        self,
        *,
        event_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EventLog:
        """Get Dialer Event

        GET /api/v2/outbound/events/{eventId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:eventLog:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-events--eventId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/events/{eventId}',
            path_params={'eventId': event_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_filespecificationtemplates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FileSpecificationTemplateEntityListing:
        """Query File Specification Templates

        GET /api/v2/outbound/filespecificationtemplates
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:fileSpecificationTemplate:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-filespecificationtemplates
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/filespecificationtemplates',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_filespecificationtemplates(
        self,
        *,
        body: _schemas.FileSpecificationTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FileSpecificationTemplate:
        """Create File Specification Template

        POST /api/v2/outbound/filespecificationtemplates
        OAuth Scopes: outbound
        Permissions (ANY): outbound:fileSpecificationTemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-filespecificationtemplates
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/filespecificationtemplates',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_filespecificationtemplates_bulk(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete multiple file specification templates.

        DELETE /api/v2/outbound/filespecificationtemplates/bulk
        OAuth Scopes: outbound
        Permissions (ANY): outbound:fileSpecificationTemplate:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-filespecificationtemplates-bulk
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/filespecificationtemplates/bulk',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_filespecificationtemplate(
        self,
        *,
        file_specification_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FileSpecificationTemplate:
        """Get File Specification Template

        GET /api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:fileSpecificationTemplate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-filespecificationtemplates--fileSpecificationTemplateId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}',
            path_params={'fileSpecificationTemplateId': file_specification_template_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_filespecificationtemplate(
        self,
        *,
        file_specification_template_id: str,
        body: _schemas.FileSpecificationTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FileSpecificationTemplate:
        """Update File Specification Template

        PUT /api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:fileSpecificationTemplate:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-filespecificationtemplates--fileSpecificationTemplateId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}',
            path_params={'fileSpecificationTemplateId': file_specification_template_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_filespecificationtemplate(
        self,
        *,
        file_specification_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete File Specification Template

        DELETE /api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:fileSpecificationTemplate:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-filespecificationtemplates--fileSpecificationTemplateId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/filespecificationtemplates/{fileSpecificationTemplateId}',
            path_params={'fileSpecificationTemplateId': file_specification_template_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_importtemplates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportTemplateEntityListing:
        """Query Import Templates

        GET /api/v2/outbound/importtemplates
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:importTemplate:view
        Query params: includeImportStatus, pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder, contactListTemplateId
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-importtemplates
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/importtemplates',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_importtemplates(
        self,
        *,
        body: _schemas.ImportTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportTemplate:
        """Create Import Template

        POST /api/v2/outbound/importtemplates
        OAuth Scopes: outbound
        Permissions (ANY): outbound:importTemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-importtemplates
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/importtemplates',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_importtemplates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete multiple import templates.

        DELETE /api/v2/outbound/importtemplates
        OAuth Scopes: outbound
        Permissions (ANY): outbound:importTemplate:delete
        Query params: id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-importtemplates
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/importtemplates',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_importtemplates_bulk_add(
        self,
        *,
        body: list[_schemas.ImportTemplate] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportTemplateEntityListing:
        """Add multiple import templates

        POST /api/v2/outbound/importtemplates/bulk/add
        OAuth Scopes: outbound
        Permissions (ANY): outbound:importTemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-importtemplates-bulk-add
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/importtemplates/bulk/add',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_importtemplate(
        self,
        *,
        import_template_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportTemplate:
        """Get Import Template

        GET /api/v2/outbound/importtemplates/{importTemplateId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:importTemplate:view
        Query params: includeImportStatus
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-importtemplates--importTemplateId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/importtemplates/{importTemplateId}',
            path_params={'importTemplateId': import_template_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_importtemplate(
        self,
        *,
        import_template_id: str,
        body: _schemas.ImportTemplate | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportTemplate:
        """Update Import Template

        PUT /api/v2/outbound/importtemplates/{importTemplateId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:importTemplate:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-importtemplates--importTemplateId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/importtemplates/{importTemplateId}',
            path_params={'importTemplateId': import_template_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_importtemplate(
        self,
        *,
        import_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete Import Template

        DELETE /api/v2/outbound/importtemplates/{importTemplateId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:importTemplate:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-importtemplates--importTemplateId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/importtemplates/{importTemplateId}',
            path_params={'importTemplateId': import_template_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_importtemplate_importstatus(
        self,
        *,
        import_template_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ImportStatus:
        """Get the import status for an import template.

        GET /api/v2/outbound/importtemplates/{importTemplateId}/importstatus
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:importTemplate:view
        Query params: listNamePrefix
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-importtemplates--importTemplateId--importstatus
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/importtemplates/{importTemplateId}/importstatus',
            path_params={'importTemplateId': import_template_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_messagingcampaigns(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignEntityListing:
        """Query a list of Messaging Campaigns

        GET /api/v2/outbound/messagingcampaigns
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
        Query params: pageSize, pageNumber, sortBy, sortOrder, name, contactListId, divisionId, type, senderSmsPhoneNumber, id, contentTemplateId, campaignStatus, ruleSetIds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/messagingcampaigns',
            query=query,
            query_collection_formats={'divisionId': 'multi', 'id': 'multi', 'ruleSetIds': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_messagingcampaigns(
        self,
        *,
        body: _schemas.MessagingCampaign | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaign:
        """Create a Messaging Campaign

        POST /api/v2/outbound/messagingcampaigns
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:add, outbound:messagingCampaign:add, outbound:whatsAppCampaign:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-messagingcampaigns
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/messagingcampaigns',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_messagingcampaigns_divisionviews(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignDivisionViewEntityListing:
        """Query a list of basic Messaging Campaign information objects

        GET /api/v2/outbound/messagingcampaigns/divisionviews
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:search, outbound:messagingCampaign:search, outbound:whatsAppCampaign:search
        Query params: pageSize, pageNumber, sortOrder, name, type, id, senderSmsPhoneNumber, contentTemplateId, campaignStatus
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns-divisionviews
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/messagingcampaigns/divisionviews',
            query=query,
            query_collection_formats={'id': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_messagingcampaigns_divisionview(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignDivisionView:
        """Get a basic Messaging Campaign information object

        GET /api/v2/outbound/messagingcampaigns/divisionviews/{messagingCampaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:search, outbound:messagingCampaign:search, outbound:whatsAppCampaign:search
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns-divisionviews--messagingCampaignId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/messagingcampaigns/divisionviews/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_messagingcampaigns_progress(
        self,
        *,
        body: list[str] | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.CampaignProgress]:
        """Get progress for a list of messaging campaigns

        POST /api/v2/outbound/messagingcampaigns/progress
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-messagingcampaigns-progress
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/messagingcampaigns/progress',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_messagingcampaign(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaign:
        """Get an Outbound Messaging Campaign

        GET /api/v2/outbound/messagingcampaigns/{messagingCampaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns--messagingCampaignId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_messagingcampaign(
        self,
        *,
        messaging_campaign_id: str,
        body: _schemas.MessagingCampaign | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaign:
        """Update an Outbound Messaging Campaign

        PUT /api/v2/outbound/messagingcampaigns/{messagingCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:edit, outbound:messagingCampaign:edit, outbound:whatsAppCampaign:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-messagingcampaigns--messagingCampaignId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_messagingcampaign(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaign | None:
        """Delete an Outbound Messaging Campaign

        DELETE /api/v2/outbound/messagingcampaigns/{messagingCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:delete, outbound:messagingCampaign:delete, outbound:whatsAppCampaign:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-messagingcampaigns--messagingCampaignId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_messagingcampaign_diagnostics(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignDiagnostics:
        """Get messaging campaign diagnostics

        GET /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/diagnostics
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns--messagingCampaignId--diagnostics
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/diagnostics',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_messagingcampaign_progress(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignProgress:
        """Get messaging campaign's progress

        GET /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/progress
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:view, outbound:messagingCampaign:view, outbound:whatsAppCampaign:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-messagingcampaigns--messagingCampaignId--progress
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/progress',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_messagingcampaign_progress(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Reset messaging campaign progress and recycle the messaging campaign

        DELETE /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/progress
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:edit, outbound:emailCampaign:recycle, outbound:messagingCampaign:edit, outbound:messagingCampaign:recycle, outbound:whatsAppCampaign:edit, outbound:whatsAppCampaign:recycle
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-messagingcampaigns--messagingCampaignId--progress
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/progress',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_messagingcampaign_start(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Start the campaign

        POST /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/start
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:start, outbound:messagingCampaign:start, outbound:whatsAppCampaign:start
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-messagingcampaigns--messagingCampaignId--start
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/start',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_messagingcampaign_stop(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Stop the campaign

        POST /api/v2/outbound/messagingcampaigns/{messagingCampaignId}/stop
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:stop, outbound:messagingCampaign:stop, outbound:whatsAppCampaign:stop
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-messagingcampaigns--messagingCampaignId--stop
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/messagingcampaigns/{messagingCampaignId}/stop',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_rulesets(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RuleSetEntityListing:
        """Query a list of Rule Sets.

        GET /api/v2/outbound/rulesets
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:ruleSet:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-rulesets
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/rulesets',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_rulesets(
        self,
        *,
        body: _schemas.RuleSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RuleSet:
        """Create a Rule Set.

        POST /api/v2/outbound/rulesets
        OAuth Scopes: outbound
        Permissions (ANY): outbound:ruleSet:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-rulesets
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/rulesets',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_ruleset(
        self,
        *,
        rule_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RuleSet:
        """Get a Rule Set by ID.

        GET /api/v2/outbound/rulesets/{ruleSetId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:ruleSet:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-rulesets--ruleSetId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/rulesets/{ruleSetId}',
            path_params={'ruleSetId': rule_set_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_ruleset(
        self,
        *,
        rule_set_id: str,
        body: _schemas.RuleSet | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.RuleSet:
        """Update a Rule Set.

        PUT /api/v2/outbound/rulesets/{ruleSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:ruleSet:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-rulesets--ruleSetId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/rulesets/{ruleSetId}',
            path_params={'ruleSetId': rule_set_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_ruleset(
        self,
        *,
        rule_set_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Rule Set.

        DELETE /api/v2/outbound/rulesets/{ruleSetId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:ruleSet:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-rulesets--ruleSetId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/rulesets/{ruleSetId}',
            path_params={'ruleSetId': rule_set_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_schedules_campaigns(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.CampaignSchedule]:
        """Query for a list of dialer campaign schedules.

        GET /api/v2/outbound/schedules/campaigns
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:viewSchedule, outbound:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-campaigns
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/campaigns',
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_schedules_campaign(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignSchedule:
        """Get a dialer campaign schedule.

        GET /api/v2/outbound/schedules/campaigns/{campaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaign:viewSchedule, outbound:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-campaigns--campaignId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_schedules_campaign(
        self,
        *,
        campaign_id: str,
        body: _schemas.CampaignSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignSchedule:
        """Update a new campaign schedule.

        PUT /api/v2/outbound/schedules/campaigns/{campaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:editSchedule, outbound:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-campaigns--campaignId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/schedules/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_schedules_campaign(
        self,
        *,
        campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a dialer campaign schedule.

        DELETE /api/v2/outbound/schedules/campaigns/{campaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaign:deleteSchedule, outbound:schedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-campaigns--campaignId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/schedules/campaigns/{campaignId}',
            path_params={'campaignId': campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_schedules_emailcampaigns(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailCampaignScheduleEntityListing:
        """Query for a list of email campaign schedules.

        GET /api/v2/outbound/schedules/emailcampaigns
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:viewSchedule, outbound:emailCampaignSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-emailcampaigns
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/emailcampaigns',
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_schedules_emailcampaign(
        self,
        *,
        email_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailCampaignSchedule:
        """Get an email campaign schedule.

        GET /api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:emailCampaign:viewSchedule, outbound:emailCampaignSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-emailcampaigns--emailCampaignId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}',
            path_params={'emailCampaignId': email_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_schedules_emailcampaign(
        self,
        *,
        email_campaign_id: str,
        body: _schemas.EmailCampaignSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EmailCampaignSchedule:
        """Update an email campaign schedule.

        PUT /api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:editSchedule, outbound:emailCampaignSchedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-emailcampaigns--emailCampaignId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}',
            path_params={'emailCampaignId': email_campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_schedules_emailcampaign(
        self,
        *,
        email_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an email campaign schedule.

        DELETE /api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:emailCampaign:deleteSchedule, outbound:emailCampaignSchedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-emailcampaigns--emailCampaignId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/schedules/emailcampaigns/{emailCampaignId}',
            path_params={'emailCampaignId': email_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_schedules_messagingcampaigns(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignScheduleEntityListing:
        """Query for a list of messaging campaign schedules.

        GET /api/v2/outbound/schedules/messagingcampaigns
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:messagingCampaign:viewSchedule, outbound:messagingCampaignSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-messagingcampaigns
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/messagingcampaigns',
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_schedules_messagingcampaign(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignSchedule:
        """Get a messaging campaign schedule.

        GET /api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:messagingCampaign:viewSchedule, outbound:messagingCampaignSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-messagingcampaigns--messagingCampaignId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_schedules_messagingcampaign(
        self,
        *,
        messaging_campaign_id: str,
        body: _schemas.MessagingCampaignSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.MessagingCampaignSchedule:
        """Update a new messaging campaign schedule.

        PUT /api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:messagingCampaign:editSchedule, outbound:messagingCampaignSchedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-messagingcampaigns--messagingCampaignId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_schedules_messagingcampaign(
        self,
        *,
        messaging_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a messaging campaign schedule.

        DELETE /api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:messagingCampaign:deleteSchedule, outbound:messagingCampaignSchedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-messagingcampaigns--messagingCampaignId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/schedules/messagingcampaigns/{messagingCampaignId}',
            path_params={'messagingCampaignId': messaging_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_schedules_sequences(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> list[_schemas.SequenceSchedule]:
        """Query for a list of dialer sequence schedules.

        GET /api/v2/outbound/schedules/sequences
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignSequenceSchedule:view, outbound:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-sequences
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/sequences',
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_schedules_sequence(
        self,
        *,
        sequence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SequenceSchedule:
        """Get a dialer sequence schedule.

        GET /api/v2/outbound/schedules/sequences/{sequenceId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignSequenceSchedule:view, outbound:schedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-sequences--sequenceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/sequences/{sequenceId}',
            path_params={'sequenceId': sequence_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_schedules_sequence(
        self,
        *,
        sequence_id: str,
        body: _schemas.SequenceSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SequenceSchedule:
        """Update a new sequence schedule.

        PUT /api/v2/outbound/schedules/sequences/{sequenceId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignSequenceSchedule:edit, outbound:schedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-sequences--sequenceId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/schedules/sequences/{sequenceId}',
            path_params={'sequenceId': sequence_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_schedules_sequence(
        self,
        *,
        sequence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a dialer sequence schedule.

        DELETE /api/v2/outbound/schedules/sequences/{sequenceId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignSequenceSchedule:delete, outbound:schedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-sequences--sequenceId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/schedules/sequences/{sequenceId}',
            path_params={'sequenceId': sequence_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_schedules_whatsappcampaigns(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppCampaignScheduleEntityListing:
        """Query for a list of WhatsApp campaign schedules.

        GET /api/v2/outbound/schedules/whatsappcampaigns
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:whatsAppCampaign:viewSchedule, outbound:whatsAppCampaignSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-whatsappcampaigns
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/whatsappcampaigns',
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_schedules_whatsappcampaign(
        self,
        *,
        whats_app_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppCampaignSchedule:
        """Get a WhatsApp campaign schedule.

        GET /api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:whatsAppCampaign:viewSchedule, outbound:whatsAppCampaignSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-schedules-whatsappcampaigns--whatsAppCampaignId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}',
            path_params={'whatsAppCampaignId': whats_app_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_schedules_whatsappcampaign(
        self,
        *,
        whats_app_campaign_id: str,
        body: _schemas.WhatsAppCampaignSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WhatsAppCampaignSchedule:
        """Update a WhatsApp campaign schedule.

        PUT /api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:whatsAppCampaign:editSchedule, outbound:whatsAppCampaignSchedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-schedules-whatsappcampaigns--whatsAppCampaignId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}',
            path_params={'whatsAppCampaignId': whats_app_campaign_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_schedules_whatsappcampaign(
        self,
        *,
        whats_app_campaign_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a WhatsApp campaign schedule.

        DELETE /api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:whatsAppCampaign:deleteSchedule, outbound:whatsAppCampaignSchedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-schedules-whatsappcampaigns--whatsAppCampaignId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/schedules/whatsappcampaigns/{whatsAppCampaignId}',
            path_params={'whatsAppCampaignId': whats_app_campaign_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_sequences(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignSequenceEntityListing:
        """Query a list of dialer campaign sequences.

        GET /api/v2/outbound/sequences
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignSequence:view
        Query params: pageSize, pageNumber, allowEmptyResult, filterType, name, sortBy, sortOrder
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-sequences
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/sequences',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_outbound_sequences(
        self,
        *,
        body: _schemas.CampaignSequence | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignSequence:
        """Create a new campaign sequence.

        POST /api/v2/outbound/sequences
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignSequence:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-outbound-sequences
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/outbound/sequences',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_sequence(
        self,
        *,
        sequence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignSequence:
        """Get a dialer campaign sequence.

        GET /api/v2/outbound/sequences/{sequenceId}
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:campaignSequence:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-sequences--sequenceId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/sequences/{sequenceId}',
            path_params={'sequenceId': sequence_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_sequence(
        self,
        *,
        sequence_id: str,
        body: _schemas.CampaignSequence | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CampaignSequence:
        """Update a new campaign sequence.

        PUT /api/v2/outbound/sequences/{sequenceId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignSequence:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-sequences--sequenceId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/sequences/{sequenceId}',
            path_params={'sequenceId': sequence_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_outbound_sequence(
        self,
        *,
        sequence_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a dialer campaign sequence.

        DELETE /api/v2/outbound/sequences/{sequenceId}
        OAuth Scopes: outbound
        Permissions (ANY): outbound:campaignSequence:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-outbound-sequences--sequenceId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/outbound/sequences/{sequenceId}',
            path_params={'sequenceId': sequence_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_settings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutboundSettings:
        """Get the outbound settings for this organization

        GET /api/v2/outbound/settings
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:settings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-settings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/settings',
            headers=headers,
            timeout=timeout,
        )

    async def patch_outbound_settings(
        self,
        *,
        body: _schemas.OutboundSettings | _t.Mapping[str, _t.Any],
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Update the outbound settings for this organization

        PATCH /api/v2/outbound/settings
        OAuth Scopes: outbound
        Permissions (ANY): outbound:settings:edit
        Query params: useMaxCallsPerAgentDecimal
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-outbound-settings
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/outbound/settings',
            query=query,
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_outbound_wrapupcodemappings(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapUpCodeMapping:
        """Get the Dialer wrap up code mapping.

        GET /api/v2/outbound/wrapupcodemappings
        OAuth Scopes: outbound, outbound:readonly
        Permissions (ANY): outbound:wrapUpCodeMapping:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-outbound-wrapupcodemappings
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/outbound/wrapupcodemappings',
            headers=headers,
            timeout=timeout,
        )

    async def put_outbound_wrapupcodemappings(
        self,
        *,
        body: _schemas.WrapUpCodeMapping | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WrapUpCodeMapping:
        """Update the Dialer wrap up code mapping.

        PUT /api/v2/outbound/wrapupcodemappings
        OAuth Scopes: outbound
        Permissions (ANY): outbound:wrapUpCodeMapping:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-outbound-wrapupcodemappings
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/outbound/wrapupcodemappings',
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['OutboundApi', 'AsyncOutboundApi']
