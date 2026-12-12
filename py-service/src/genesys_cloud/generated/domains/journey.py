"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Journey (journey) — 87 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class JourneyApi:
    """Synchronous Journey API (87 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def post_analytics_journeys_aggregates_jobs(
        self,
        *,
        body: _schemas.JourneyAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for journey aggregates asynchronously

        POST /api/v2/analytics/journeys/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-journeys-aggregates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/journeys/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_journeys_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for journey aggregates

        GET /api/v2/analytics/journeys/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-journeys-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/journeys/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_analytics_journeys_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for journey aggregates

        DELETE /api/v2/analytics/journeys/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-journeys-aggregates-jobs--jobId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/analytics/journeys/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_analytics_journeys_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/journeys/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-journeys-aggregates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/analytics/journeys/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_analytics_journeys_aggregates_query(
        self,
        *,
        body: _schemas.JourneyAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyAggregateQueryResponse:
        """Query for journey aggregates

        POST /api/v2/analytics/journeys/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-journeys-aggregates-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/analytics/journeys/aggregates/query',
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

    def get_journey_actionmaps(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionMapListing:
        """Retrieve all action maps.

        GET /api/v2/journey/actionmaps
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:actionmap:view
        Query params: pageNumber, pageSize, sortBy, filterField, filterValue, actionMapIds, queryFields, queryValue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actionmaps
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/actionmaps',
            query=query,
            query_collection_formats={'actionMapIds': 'multi', 'queryFields': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_journey_actionmaps(
        self,
        *,
        body: _schemas.ActionMap | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionMap:
        """Create an action map.

        POST /api/v2/journey/actionmaps
        OAuth Scopes: journey
        Permissions (ANY): journey:actionmap:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-actionmaps
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/actionmaps',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_journey_actionmaps_estimates_jobs(
        self,
        *,
        body: _schemas.ActionMapEstimateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EstimateJobAsyncResponse:
        """Deprecated. Query for estimates

        POST /api/v2/journey/actionmaps/estimates/jobs
        OAuth Scopes: journey
        Permissions (ANY): journey:actionmapEstimateJob:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-actionmaps-estimates-jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/actionmaps/estimates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_actionmaps_estimates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['Cancelled', 'Failed', 'Queued', 'Running', 'Succeeded']:
        """Deprecated. Get status of job.

        GET /api/v2/journey/actionmaps/estimates/jobs/{jobId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:actionmapEstimateJob:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actionmaps-estimates-jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/actionmaps/estimates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_actionmaps_estimates_job_results(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionMapEstimateResult:
        """Deprecated. Get estimates from completed job.

        GET /api/v2/journey/actionmaps/estimates/jobs/{jobId}/results
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:actionmapEstimate:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actionmaps-estimates-jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/actionmaps/estimates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_actionmap(
        self,
        *,
        action_map_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionMap:
        """Retrieve a single action map.

        GET /api/v2/journey/actionmaps/{actionMapId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:actionmap:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actionmaps--actionMapId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/actionmaps/{actionMapId}',
            path_params={'actionMapId': action_map_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_journey_actionmap(
        self,
        *,
        action_map_id: str,
        body: _schemas.PatchActionMap | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionMap:
        """Update single action map.

        PATCH /api/v2/journey/actionmaps/{actionMapId}
        OAuth Scopes: journey
        Permissions (ANY): journey:actionmap:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-actionmaps--actionMapId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/journey/actionmaps/{actionMapId}',
            path_params={'actionMapId': action_map_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_journey_actionmap(
        self,
        *,
        action_map_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete single action map.

        DELETE /api/v2/journey/actionmaps/{actionMapId}
        OAuth Scopes: journey
        Permissions (ANY): journey:actionmap:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-actionmaps--actionMapId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/journey/actionmaps/{actionMapId}',
            path_params={'actionMapId': action_map_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_actiontargets(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionTargetListing:
        """Deprecated. Retrieve all action targets.

        GET /api/v2/journey/actiontargets
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:actiontarget:view
        Query params: pageNumber, pageSize
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actiontargets
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/actiontargets',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_actiontarget(
        self,
        *,
        action_target_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionTarget:
        """Deprecated. Retrieve a single action target.

        GET /api/v2/journey/actiontargets/{actionTargetId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:actiontarget:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actiontargets--actionTargetId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/actiontargets/{actionTargetId}',
            path_params={'actionTargetId': action_target_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_actiontemplates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionTemplateListing:
        """Retrieve all action templates.

        GET /api/v2/journey/actiontemplates
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:actiontemplate:view
        Query params: pageNumber, pageSize, sortBy, mediaType, state, queryFields, queryValue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actiontemplates
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/actiontemplates',
            query=query,
            query_collection_formats={'queryFields': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_journey_actiontemplates(
        self,
        *,
        body: _schemas.ActionTemplate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionTemplate:
        """Create a single action template.

        POST /api/v2/journey/actiontemplates
        OAuth Scopes: journey
        Permissions (ANY): journey:actiontemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-actiontemplates
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/actiontemplates',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_actiontemplate(
        self,
        *,
        action_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionTemplate:
        """Retrieve a single action template.

        GET /api/v2/journey/actiontemplates/{actionTemplateId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:actiontemplate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actiontemplates--actionTemplateId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/actiontemplates/{actionTemplateId}',
            path_params={'actionTemplateId': action_template_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_journey_actiontemplate(
        self,
        *,
        action_template_id: str,
        body: _schemas.PatchActionTemplate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionTemplate:
        """Update a single action template.

        PATCH /api/v2/journey/actiontemplates/{actionTemplateId}
        OAuth Scopes: journey
        Permissions (ANY): journey:actiontemplate:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-actiontemplates--actionTemplateId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/journey/actiontemplates/{actionTemplateId}',
            path_params={'actionTemplateId': action_template_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_journey_actiontemplate(
        self,
        *,
        action_template_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a single action template.

        DELETE /api/v2/journey/actiontemplates/{actionTemplateId}
        OAuth Scopes: journey
        Permissions (ANY): journey:actiontemplate:delete
        Query params: hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-actiontemplates--actionTemplateId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/journey/actiontemplates/{actionTemplateId}',
            path_params={'actionTemplateId': action_template_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_journey_deployment_actionevent(
        self,
        *,
        deployment_id: str,
        body: _schemas.ActionEventRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Sends an action event, which is used for changing the state of actions that have been offered to the user.

        POST /api/v2/journey/deployments/{deploymentId}/actionevent
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-deployments--deploymentId--actionevent
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/deployments/{deploymentId}/actionevent',
            path_params={'deploymentId': deployment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_journey_deployment_appevents(
        self,
        *,
        deployment_id: str,
        body: _schemas.AppEventRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppEventResponse:
        """Send a journey app event, used for tracking customer activity on an application.

        POST /api/v2/journey/deployments/{deploymentId}/appevents
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-deployments--deploymentId--appevents
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/deployments/{deploymentId}/appevents',
            path_params={'deploymentId': deployment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_deployment_customer_ping(
        self,
        *,
        deployment_id: str,
        customer_cookie_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DeploymentPing:
        """Send a ping.

        GET /api/v2/journey/deployments/{deploymentId}/customers/{customerCookieId}/ping
        Query params: dl, dt, appNamespace, sessionId, sinceLastBeaconMilliseconds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-deployments--deploymentId--customers--customerCookieId--ping
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/deployments/{deploymentId}/customers/{customerCookieId}/ping',
            path_params={'deploymentId': deployment_id, 'customerCookieId': customer_cookie_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_journey_deployment_webevents(
        self,
        *,
        deployment_id: str,
        body: _schemas.WebEventRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebEventResponse:
        """Send a journey web event, used for tracking customer activity on a website.

        POST /api/v2/journey/deployments/{deploymentId}/webevents
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-deployments--deploymentId--webevents
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/deployments/{deploymentId}/webevents',
            path_params={'deploymentId': deployment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_externalevents_configurations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalEventsConfigurationListing:
        """Get all external event configurations.

        GET /api/v2/journey/externalevents/configurations
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsConfiguration:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-configurations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/configurations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_journey_externalevents_configurations(
        self,
        *,
        body: _schemas.CreateExternalEventsConfigurationRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalEventsConfiguration:
        """Create an external events configuration.

        POST /api/v2/journey/externalevents/configurations
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsConfiguration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-externalevents-configurations
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/externalevents/configurations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_externalevents_configuration(
        self,
        *,
        config_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalEventsConfiguration:
        """Get an external events configuration

        GET /api/v2/journey/externalevents/configurations/{configId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsConfiguration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-configurations--configId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/configurations/{configId}',
            path_params={'configId': config_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_journey_externalevents_configuration(
        self,
        *,
        config_id: str,
        body: _schemas.UpdateExternalEventsConfigurationRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalEventsConfiguration:
        """Update an external events configuration.

        PATCH /api/v2/journey/externalevents/configurations/{configId}
        OAuth Scopes: journey
        Permissions (ANY): journey:externalEventsConfiguration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-externalevents-configurations--configId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/journey/externalevents/configurations/{configId}',
            path_params={'configId': config_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_journey_externalevents_configuration(
        self,
        *,
        config_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an external events configuration.

        DELETE /api/v2/journey/externalevents/configurations/{configId}
        OAuth Scopes: journey
        Permissions (ANY): journey:externalEventsConfiguration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-externalevents-configurations--configId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/journey/externalevents/configurations/{configId}',
            path_params={'configId': config_id},
            headers=headers,
            timeout=timeout,
        )

    def post_journey_externalevents_configuration_events(
        self,
        *,
        configuration_id: str,
        body: _schemas.ExternalEventsRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalEventsResponse:
        """Create external events

        POST /api/v2/journey/externalevents/configurations/{configurationId}/events
        OAuth Scopes: journey
        Permissions (ANY): journey:externalEventsEvent:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-externalevents-configurations--configurationId--events
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/externalevents/configurations/{configurationId}/events',
            path_params={'configurationId': configuration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_externalevents_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyExternalEventsSchemaListing:
        """Get a list of schemas.

        GET /api/v2/journey/externalevents/schemas
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas',
            headers=headers,
            timeout=timeout,
        )

    def post_journey_externalevents_schemas(
        self,
        *,
        body: _schemas.JourneyJsonSchemaRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyExternalEventsSchema:
        """Create a schema

        POST /api/v2/journey/externalevents/schemas
        OAuth Scopes: journey
        Permissions (ANY): journey:externalEventsSchema:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-externalevents-schemas
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/externalevents/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_externalevents_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the list of core types enabled for a specific namespace.

        GET /api/v2/journey/externalevents/schemas/coretypes
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas-coretypes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    def get_journey_externalevents_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get a core type from which all schemas are built

        GET /api/v2/journey/externalevents/schemas/coretypes/{coreTypeName}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas-coretypes--coreTypeName-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_externalevents_schemas_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/journey/externalevents/schemas/limits
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas-limits
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas/limits',
            headers=headers,
            timeout=timeout,
        )

    def get_journey_externalevents_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyExternalEventsSchema:
        """Get a schema

        GET /api/v2/journey/externalevents/schemas/{schemaId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas--schemaId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def put_journey_externalevents_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.JourneySchemaUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyExternalEventsSchema:
        """Update a schema

        PUT /api/v2/journey/externalevents/schemas/{schemaId}
        OAuth Scopes: journey
        Permissions (ANY): journey:externalEventsSchema:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-externalevents-schemas--schemaId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/journey/externalevents/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_journey_externalevents_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schema

        DELETE /api/v2/journey/externalevents/schemas/{schemaId}
        OAuth Scopes: journey
        Permissions (ANY): journey:externalEventsSchema:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-externalevents-schemas--schemaId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/journey/externalevents/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_externalevents_schema_versions(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyExternalEventsSchemaListing:
        """Get all versions of a External Events schema

        GET /api/v2/journey/externalevents/schemas/{schemaId}/versions
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas--schemaId--versions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_externalevents_schema_version(
        self,
        *,
        schema_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyExternalEventsSchema:
        """Get a specific version of a schema

        GET /api/v2/journey/externalevents/schemas/{schemaId}/versions/{versionId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas--schemaId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas/{schemaId}/versions/{versionId}',
            path_params={'schemaId': schema_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def post_journey_flows_paths_query(
        self,
        *,
        body: _schemas.FlowPathsQuery | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowPaths:
        """Query for flow paths.

        POST /api/v2/journey/flows/paths/query
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:flowpaths:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-flows-paths-query
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/flows/paths/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_outcomes_predictors(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutcomePredictorListing:
        """Deprecated. Retrieve all outcome predictors.

        GET /api/v2/journey/outcomes/predictors
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:outcomepredictor:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-outcomes-predictors
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/outcomes/predictors',
            headers=headers,
            timeout=timeout,
        )

    def post_journey_outcomes_predictors(
        self,
        *,
        body: _schemas.OutcomePredictorRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutcomePredictor:
        """Deprecated. Create an outcome predictor.

        POST /api/v2/journey/outcomes/predictors
        OAuth Scopes: journey
        Permissions (ANY): journey:outcomepredictor:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-outcomes-predictors
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/outcomes/predictors',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_outcomes_predictor(
        self,
        *,
        predictor_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutcomePredictor:
        """Deprecated. Retrieve a single outcome predictor.

        GET /api/v2/journey/outcomes/predictors/{predictorId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:outcomepredictor:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-outcomes-predictors--predictorId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/outcomes/predictors/{predictorId}',
            path_params={'predictorId': predictor_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_journey_outcomes_predictor(
        self,
        *,
        predictor_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deprecated. Delete an outcome predictor.

        DELETE /api/v2/journey/outcomes/predictors/{predictorId}
        OAuth Scopes: journey
        Permissions (ANY): journey:outcomepredictor:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-outcomes-predictors--predictorId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/journey/outcomes/predictors/{predictorId}',
            path_params={'predictorId': predictor_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_segments(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SegmentListing:
        """Retrieve all segments.

        GET /api/v2/journey/segments
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:segment:view
        Query params: sortBy, pageSize, pageNumber, isActive, segmentIds, queryFields, queryValue, displayNames
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-segments
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/segments',
            query=query,
            query_collection_formats={'segmentIds': 'multi', 'queryFields': 'multi', 'displayNames': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    def post_journey_segments(
        self,
        *,
        body: _schemas.JourneySegmentRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneySegment:
        """Create a segment.

        POST /api/v2/journey/segments
        OAuth Scopes: journey
        Permissions (ANY): journey:segment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-segments
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/segments',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_segment(
        self,
        *,
        segment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneySegment:
        """Retrieve a single segment.

        GET /api/v2/journey/segments/{segmentId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:segment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-segments--segmentId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/segments/{segmentId}',
            path_params={'segmentId': segment_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_journey_segment(
        self,
        *,
        segment_id: str,
        body: _schemas.PatchSegment | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneySegment:
        """Update a segment.

        PATCH /api/v2/journey/segments/{segmentId}
        OAuth Scopes: journey
        Permissions (ANY): journey:segment:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-segments--segmentId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/journey/segments/{segmentId}',
            path_params={'segmentId': segment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_journey_segment(
        self,
        *,
        segment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a segment.

        DELETE /api/v2/journey/segments/{segmentId}
        OAuth Scopes: journey
        Permissions (ANY): journey:segment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-segments--segmentId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/journey/segments/{segmentId}',
            path_params={'segmentId': segment_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_session(
        self,
        *,
        session_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Session:
        """Retrieve a single session.

        GET /api/v2/journey/sessions/{sessionId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): externalContacts:session:view, journey:session:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-sessions--sessionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/sessions/{sessionId}',
            path_params={'sessionId': session_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_session_events(
        self,
        *,
        session_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EventListing:
        """Retrieve all events for a given session.

        GET /api/v2/journey/sessions/{sessionId}/events
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:event:view
        Query params: pageSize, after, eventType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-sessions--sessionId--events
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/sessions/{sessionId}/events',
            path_params={'sessionId': session_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_session_outcomescores(
        self,
        *,
        session_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutcomeScoresResult:
        """Deprecated. Retrieve latest outcome score associated with a session for all outcomes.

        GET /api/v2/journey/sessions/{sessionId}/outcomescores
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:outcomescores:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-sessions--sessionId--outcomescores
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/sessions/{sessionId}/outcomescores',
            path_params={'sessionId': session_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_views(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewListing:
        """Get a list of Journey Views

        GET /api/v2/journey/views
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:views:view
        Query params: pageNumber, pageSize, nameOrCreatedBy, expand, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_journey_views(
        self,
        *,
        body: _schemas.JourneyView | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyView:
        """Create a new Journey View

        POST /api/v2/journey/views
        OAuth Scopes: journey
        Permissions (ALL): journey:views:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/views',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_views_data_details(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataRange:
        """Get details about the data available for journey queries including oldest and newest event dates

        GET /api/v2/journey/views/data/details
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:dataDetails:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-data-details
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/data/details',
            headers=headers,
            timeout=timeout,
        )

    def get_journey_views_effort_scores(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EffortScoreResponse:
        """Get effort score data

        GET /api/v2/journey/views/effort/scores
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsEffort:view
        Query params: days, band
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-effort-scores
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/effort/scores',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_journey_views_encodings_validate(
        self,
        *,
        body: list[_schemas.Label] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EntityListing:
        """Validate whether an encoding exist for a label/value combination.

        POST /api/v2/journey/views/encodings/validate
        OAuth Scopes: journey
        Permissions (ALL): journey:viewsEncodings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views-encodings-validate
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/views/encodings/validate',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_views_eventdefinitions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyEventDefinitionListing:
        """Get a list of Event Definitions

        GET /api/v2/journey/views/eventdefinitions
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:eventDefinition:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-eventdefinitions
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/eventdefinitions',
            headers=headers,
            timeout=timeout,
        )

    def get_journey_views_eventdefinitions_external(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetExternalEventsResponse:
        """Get external events for journey views

        GET /api/v2/journey/views/eventdefinitions/external
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:externalEvents:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-eventdefinitions-external
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/eventdefinitions/external',
            headers=headers,
            timeout=timeout,
        )

    def get_journey_views_eventdefinitions_external_changes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalEventChangesResponse:
        """Get changes in external event definitions

        GET /api/v2/journey/views/eventdefinitions/external/changes
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:externalEvents:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-eventdefinitions-external-changes
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/eventdefinitions/external/changes',
            headers=headers,
            timeout=timeout,
        )

    def get_journey_views_eventdefinition(
        self,
        *,
        event_definition_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyEventDefinition:
        """Get an Event Definition

        GET /api/v2/journey/views/eventdefinitions/{eventDefinitionId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:eventDefinition:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-eventdefinitions--eventDefinitionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/eventdefinitions/{eventDefinitionId}',
            path_params={'eventDefinitionId': event_definition_id},
            headers=headers,
            timeout=timeout,
        )

    def put_journey_views_eventdefinition(
        self,
        *,
        event_definition_id: str,
        body: _schemas.UpdateExternalEventRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdateExternalEventResponse:
        """Update external event for journey views

        PUT /api/v2/journey/views/eventdefinitions/{eventDefinitionId}
        OAuth Scopes: journey
        Permissions (ALL): journey:externalEvents:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-views-eventdefinitions--eventDefinitionId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/journey/views/eventdefinitions/{eventDefinitionId}',
            path_params={'eventDefinitionId': event_definition_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_journey_views_eventdefinition_activate(
        self,
        *,
        event_definition_id: str,
        body: _schemas.ActivateExternalEventRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivateExternalEventResponse:
        """Activate external event for journey views

        PUT /api/v2/journey/views/eventdefinitions/{eventDefinitionId}/activate
        OAuth Scopes: journey
        Permissions (ALL): journey:externalEvents:activate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-views-eventdefinitions--eventDefinitionId--activate
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/journey/views/eventdefinitions/{eventDefinitionId}/activate',
            path_params={'eventDefinitionId': event_definition_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_views_jobs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewJobListing:
        """Get the jobs for an organization.

        GET /api/v2/journey/views/jobs
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsJobs:view
        Query params: pageNumber, pageSize, interval, statuses
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-jobs
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/jobs',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_views_jobs_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewJobListing:
        """Get my jobs

        GET /api/v2/journey/views/jobs/me
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsJobs:view
        Query params: pageNumber, pageSize, interval, statuses
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-jobs-me
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/jobs/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_views_schedules(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewScheduleListing:
        """Get the journey schedules for an organization.

        GET /api/v2/journey/views/schedules
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsSchedule:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-schedules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/schedules',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_view(
        self,
        *,
        view_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyView:
        """Get a Journey View by ID

        GET /api/v2/journey/views/{viewId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:views:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}',
            path_params={'viewId': view_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_journey_view(
        self,
        *,
        view_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Journey View by ID

        DELETE /api/v2/journey/views/{viewId}
        OAuth Scopes: journey
        Permissions (ALL): journey:views:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-views--viewId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/journey/views/{viewId}',
            path_params={'viewId': view_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_view_schedules(
        self,
        *,
        view_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewSchedule:
        """Get the Schedule for a JourneyView

        GET /api/v2/journey/views/{viewId}/schedules
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--schedules
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/schedules',
            path_params={'viewId': view_id},
            headers=headers,
            timeout=timeout,
        )

    def post_journey_view_schedules(
        self,
        *,
        view_id: str,
        body: _schemas.JourneyViewSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewSchedule:
        """Add a new Schedule to a JourneyView

        POST /api/v2/journey/views/{viewId}/schedules
        OAuth Scopes: journey
        Permissions (ALL): journey:viewsSchedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views--viewId--schedules
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/views/{viewId}/schedules',
            path_params={'viewId': view_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def put_journey_view_schedules(
        self,
        *,
        view_id: str,
        body: _schemas.JourneyViewSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewSchedule:
        """Update the Schedule for a JourneyView

        PUT /api/v2/journey/views/{viewId}/schedules
        OAuth Scopes: journey
        Permissions (ALL): journey:viewsSchedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-views--viewId--schedules
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/journey/views/{viewId}/schedules',
            path_params={'viewId': view_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def delete_journey_view_schedules(
        self,
        *,
        view_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewSchedule | None:
        """Delete the Schedule of a JourneyView

        DELETE /api/v2/journey/views/{viewId}/schedules
        OAuth Scopes: journey
        Permissions (ALL): journey:viewsSchedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-views--viewId--schedules
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/journey/views/{viewId}/schedules',
            path_params={'viewId': view_id},
            headers=headers,
            timeout=timeout,
        )

    def post_journey_view_versions(
        self,
        *,
        view_id: str,
        body: _schemas.JourneyView | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyView:
        """Update a Journey View by ID

        POST /api/v2/journey/views/{viewId}/versions
        OAuth Scopes: journey
        Permissions (ALL): journey:views:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views--viewId--versions
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/views/{viewId}/versions',
            path_params={'viewId': view_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def post_journey_view_version_jobs(
        self,
        *,
        view_id: str,
        journey_version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewJob:
        """Submit a job request for a journey view version.

        POST /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs
        OAuth Scopes: journey
        Permissions (ALL): journey:viewsJobs:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views--viewId--versions--journeyVersionId--jobs
        """
        return self._http.request(
            method='POST',
            path='/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs',
            path_params={'viewId': view_id, 'journeyVersionId': journey_version_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_view_version_jobs_latest(
        self,
        *,
        view_id: str,
        journey_version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewJob:
        """Get the latest job of a journey view version.

        GET /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/latest
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsJobs:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyVersionId--jobs-latest
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/latest',
            path_params={'viewId': view_id, 'journeyVersionId': journey_version_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_view_version_job(
        self,
        *,
        view_id: str,
        journey_version_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewJob:
        """Get the job for a journey view version.

        GET /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsJobs:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyVersionId--jobs--jobId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}',
            path_params={'viewId': view_id, 'journeyVersionId': journey_version_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def patch_journey_view_version_job(
        self,
        *,
        view_id: str,
        journey_version_id: str,
        job_id: str,
        body: _schemas.JourneyViewJob | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewJob:
        """Update the job for a journey view version. Only the status can be changed and only to Cancelled

        PATCH /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}
        OAuth Scopes: journey
        Permissions (ALL): journey:viewsJobs:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-views--viewId--versions--journeyVersionId--jobs--jobId-
        """
        return self._http.request(
            method='PATCH',
            path='/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}',
            path_params={'viewId': view_id, 'journeyVersionId': journey_version_id, 'jobId': job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_journey_view_version_job_results_chart(
        self,
        *,
        view_id: str,
        journey_version_id: str,
        job_id: str,
        chart_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewChartResult:
        """Get the chart result associated with a journey view job.

        GET /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}/results/charts/{chartId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsResults:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyVersionId--jobs--jobId--results-charts--chartId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}/results/charts/{chartId}',
            path_params={'viewId': view_id, 'journeyVersionId': journey_version_id, 'jobId': job_id, 'chartId': chart_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_view_version_chart(
        self,
        *,
        view_id: str,
        journey_view_version: str,
        chart_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewChart:
        """Get a Chart by ID

        GET /api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/charts/{chartId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:views:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyViewVersion--charts--chartId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/charts/{chartId}',
            path_params={'viewId': view_id, 'journeyViewVersion': journey_view_version, 'chartId': chart_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_view_version_chart_version(
        self,
        *,
        view_id: str,
        journey_view_version: str,
        chart_id: str,
        chart_version: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewChart:
        """Get a Chart by ID and version

        GET /api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/charts/{chartId}/versions/{chartVersion}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:views:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyViewVersion--charts--chartId--versions--chartVersion-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/charts/{chartId}/versions/{chartVersion}',
            path_params={'viewId': view_id, 'journeyViewVersion': journey_view_version, 'chartId': chart_id, 'chartVersion': chart_version},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_view_version_job_results(
        self,
        *,
        view_id: str,
        journey_view_version: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewResult:
        """Get the result of a job for a journey view version.

        GET /api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/jobs/{jobId}/results
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsResults:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyViewVersion--jobs--jobId--results
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/jobs/{jobId}/results',
            path_params={'viewId': view_id, 'journeyViewVersion': journey_view_version, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    def get_journey_view_version(
        self,
        *,
        view_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyView:
        """Get a Journey View by ID and version

        GET /api/v2/journey/views/{viewId}/versions/{versionId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:views:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--versionId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{versionId}',
            path_params={'viewId': view_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    def put_journey_view_version(
        self,
        *,
        view_id: str,
        version_id: str,
        body: _schemas.JourneyView | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyView:
        """Update a Journey View by ID and version

        PUT /api/v2/journey/views/{viewId}/versions/{versionId}
        OAuth Scopes: journey
        Permissions (ALL): journey:views:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-views--viewId--versions--versionId-
        """
        return self._http.request(
            method='PUT',
            path='/api/v2/journey/views/{viewId}/versions/{versionId}',
            path_params={'viewId': view_id, 'versionId': version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

class AsyncJourneyApi:
    """Asynchronous Journey API (87 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def post_analytics_journeys_aggregates_jobs(
        self,
        *,
        body: _schemas.JourneyAsyncAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryResponse:
        """Query for journey aggregates asynchronously

        POST /api/v2/analytics/journeys/aggregates/jobs
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-journeys-aggregates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/journeys/aggregates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_journeys_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AsyncQueryStatus:
        """Get status for async query for journey aggregates

        GET /api/v2/analytics/journeys/aggregates/jobs/{jobId}
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-journeys-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/journeys/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_analytics_journeys_aggregates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete/cancel an async request for journey aggregates

        DELETE /api/v2/analytics/journeys/aggregates/jobs/{jobId}
        OAuth Scopes: analytics
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-analytics-journeys-aggregates-jobs--jobId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/analytics/journeys/aggregates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_analytics_journeys_aggregates_job_results(
        self,
        *,
        job_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyAsyncAggregateQueryResponse:
        """Fetch a page of results for an async aggregates query

        GET /api/v2/analytics/journeys/aggregates/jobs/{jobId}/results
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Query params: cursor
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-analytics-journeys-aggregates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/analytics/journeys/aggregates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_analytics_journeys_aggregates_query(
        self,
        *,
        body: _schemas.JourneyAggregationQuery | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyAggregateQueryResponse:
        """Query for journey aggregates

        POST /api/v2/analytics/journeys/aggregates/query
        OAuth Scopes: analytics, analytics:readonly
        Permissions (ANY): analytics:journeyAggregate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-analytics-journeys-aggregates-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/analytics/journeys/aggregates/query',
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

    async def get_journey_actionmaps(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionMapListing:
        """Retrieve all action maps.

        GET /api/v2/journey/actionmaps
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:actionmap:view
        Query params: pageNumber, pageSize, sortBy, filterField, filterValue, actionMapIds, queryFields, queryValue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actionmaps
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/actionmaps',
            query=query,
            query_collection_formats={'actionMapIds': 'multi', 'queryFields': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_actionmaps(
        self,
        *,
        body: _schemas.ActionMap | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionMap:
        """Create an action map.

        POST /api/v2/journey/actionmaps
        OAuth Scopes: journey
        Permissions (ANY): journey:actionmap:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-actionmaps
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/actionmaps',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_actionmaps_estimates_jobs(
        self,
        *,
        body: _schemas.ActionMapEstimateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EstimateJobAsyncResponse:
        """Deprecated. Query for estimates

        POST /api/v2/journey/actionmaps/estimates/jobs
        OAuth Scopes: journey
        Permissions (ANY): journey:actionmapEstimateJob:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-actionmaps-estimates-jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/actionmaps/estimates/jobs',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_actionmaps_estimates_job(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Literal['Cancelled', 'Failed', 'Queued', 'Running', 'Succeeded']:
        """Deprecated. Get status of job.

        GET /api/v2/journey/actionmaps/estimates/jobs/{jobId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:actionmapEstimateJob:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actionmaps-estimates-jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/actionmaps/estimates/jobs/{jobId}',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_actionmaps_estimates_job_results(
        self,
        *,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionMapEstimateResult:
        """Deprecated. Get estimates from completed job.

        GET /api/v2/journey/actionmaps/estimates/jobs/{jobId}/results
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:actionmapEstimate:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actionmaps-estimates-jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/actionmaps/estimates/jobs/{jobId}/results',
            path_params={'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_actionmap(
        self,
        *,
        action_map_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionMap:
        """Retrieve a single action map.

        GET /api/v2/journey/actionmaps/{actionMapId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:actionmap:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actionmaps--actionMapId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/actionmaps/{actionMapId}',
            path_params={'actionMapId': action_map_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_journey_actionmap(
        self,
        *,
        action_map_id: str,
        body: _schemas.PatchActionMap | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionMap:
        """Update single action map.

        PATCH /api/v2/journey/actionmaps/{actionMapId}
        OAuth Scopes: journey
        Permissions (ANY): journey:actionmap:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-actionmaps--actionMapId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/journey/actionmaps/{actionMapId}',
            path_params={'actionMapId': action_map_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_journey_actionmap(
        self,
        *,
        action_map_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete single action map.

        DELETE /api/v2/journey/actionmaps/{actionMapId}
        OAuth Scopes: journey
        Permissions (ANY): journey:actionmap:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-actionmaps--actionMapId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/journey/actionmaps/{actionMapId}',
            path_params={'actionMapId': action_map_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_actiontargets(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionTargetListing:
        """Deprecated. Retrieve all action targets.

        GET /api/v2/journey/actiontargets
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:actiontarget:view
        Query params: pageNumber, pageSize
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actiontargets
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/actiontargets',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_actiontarget(
        self,
        *,
        action_target_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionTarget:
        """Deprecated. Retrieve a single action target.

        GET /api/v2/journey/actiontargets/{actionTargetId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:actiontarget:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actiontargets--actionTargetId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/actiontargets/{actionTargetId}',
            path_params={'actionTargetId': action_target_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_actiontemplates(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionTemplateListing:
        """Retrieve all action templates.

        GET /api/v2/journey/actiontemplates
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:actiontemplate:view
        Query params: pageNumber, pageSize, sortBy, mediaType, state, queryFields, queryValue
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actiontemplates
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/actiontemplates',
            query=query,
            query_collection_formats={'queryFields': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_actiontemplates(
        self,
        *,
        body: _schemas.ActionTemplate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionTemplate:
        """Create a single action template.

        POST /api/v2/journey/actiontemplates
        OAuth Scopes: journey
        Permissions (ANY): journey:actiontemplate:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-actiontemplates
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/actiontemplates',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_actiontemplate(
        self,
        *,
        action_template_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionTemplate:
        """Retrieve a single action template.

        GET /api/v2/journey/actiontemplates/{actionTemplateId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:actiontemplate:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-actiontemplates--actionTemplateId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/actiontemplates/{actionTemplateId}',
            path_params={'actionTemplateId': action_template_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_journey_actiontemplate(
        self,
        *,
        action_template_id: str,
        body: _schemas.PatchActionTemplate | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActionTemplate:
        """Update a single action template.

        PATCH /api/v2/journey/actiontemplates/{actionTemplateId}
        OAuth Scopes: journey
        Permissions (ANY): journey:actiontemplate:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-actiontemplates--actionTemplateId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/journey/actiontemplates/{actionTemplateId}',
            path_params={'actionTemplateId': action_template_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_journey_actiontemplate(
        self,
        *,
        action_template_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a single action template.

        DELETE /api/v2/journey/actiontemplates/{actionTemplateId}
        OAuth Scopes: journey
        Permissions (ANY): journey:actiontemplate:delete
        Query params: hardDelete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-actiontemplates--actionTemplateId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/journey/actiontemplates/{actionTemplateId}',
            path_params={'actionTemplateId': action_template_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_deployment_actionevent(
        self,
        *,
        deployment_id: str,
        body: _schemas.ActionEventRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Sends an action event, which is used for changing the state of actions that have been offered to the user.

        POST /api/v2/journey/deployments/{deploymentId}/actionevent
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-deployments--deploymentId--actionevent
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/deployments/{deploymentId}/actionevent',
            path_params={'deploymentId': deployment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_deployment_appevents(
        self,
        *,
        deployment_id: str,
        body: _schemas.AppEventRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AppEventResponse:
        """Send a journey app event, used for tracking customer activity on an application.

        POST /api/v2/journey/deployments/{deploymentId}/appevents
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-deployments--deploymentId--appevents
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/deployments/{deploymentId}/appevents',
            path_params={'deploymentId': deployment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_deployment_customer_ping(
        self,
        *,
        deployment_id: str,
        customer_cookie_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DeploymentPing:
        """Send a ping.

        GET /api/v2/journey/deployments/{deploymentId}/customers/{customerCookieId}/ping
        Query params: dl, dt, appNamespace, sessionId, sinceLastBeaconMilliseconds
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-deployments--deploymentId--customers--customerCookieId--ping
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/deployments/{deploymentId}/customers/{customerCookieId}/ping',
            path_params={'deploymentId': deployment_id, 'customerCookieId': customer_cookie_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_deployment_webevents(
        self,
        *,
        deployment_id: str,
        body: _schemas.WebEventRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.WebEventResponse:
        """Send a journey web event, used for tracking customer activity on a website.

        POST /api/v2/journey/deployments/{deploymentId}/webevents
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-deployments--deploymentId--webevents
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/deployments/{deploymentId}/webevents',
            path_params={'deploymentId': deployment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_externalevents_configurations(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalEventsConfigurationListing:
        """Get all external event configurations.

        GET /api/v2/journey/externalevents/configurations
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsConfiguration:view
        Query params: pageSize, pageNumber
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-configurations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/configurations',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_externalevents_configurations(
        self,
        *,
        body: _schemas.CreateExternalEventsConfigurationRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalEventsConfiguration:
        """Create an external events configuration.

        POST /api/v2/journey/externalevents/configurations
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsConfiguration:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-externalevents-configurations
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/externalevents/configurations',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_externalevents_configuration(
        self,
        *,
        config_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalEventsConfiguration:
        """Get an external events configuration

        GET /api/v2/journey/externalevents/configurations/{configId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsConfiguration:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-configurations--configId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/configurations/{configId}',
            path_params={'configId': config_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_journey_externalevents_configuration(
        self,
        *,
        config_id: str,
        body: _schemas.UpdateExternalEventsConfigurationRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalEventsConfiguration:
        """Update an external events configuration.

        PATCH /api/v2/journey/externalevents/configurations/{configId}
        OAuth Scopes: journey
        Permissions (ANY): journey:externalEventsConfiguration:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-externalevents-configurations--configId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/journey/externalevents/configurations/{configId}',
            path_params={'configId': config_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_journey_externalevents_configuration(
        self,
        *,
        config_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete an external events configuration.

        DELETE /api/v2/journey/externalevents/configurations/{configId}
        OAuth Scopes: journey
        Permissions (ANY): journey:externalEventsConfiguration:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-externalevents-configurations--configId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/journey/externalevents/configurations/{configId}',
            path_params={'configId': config_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_externalevents_configuration_events(
        self,
        *,
        configuration_id: str,
        body: _schemas.ExternalEventsRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalEventsResponse:
        """Create external events

        POST /api/v2/journey/externalevents/configurations/{configurationId}/events
        OAuth Scopes: journey
        Permissions (ANY): journey:externalEventsEvent:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-externalevents-configurations--configurationId--events
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/externalevents/configurations/{configurationId}/events',
            path_params={'configurationId': configuration_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_externalevents_schemas(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyExternalEventsSchemaListing:
        """Get a list of schemas.

        GET /api/v2/journey/externalevents/schemas
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas',
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_externalevents_schemas(
        self,
        *,
        body: _schemas.JourneyJsonSchemaRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyExternalEventsSchema:
        """Create a schema

        POST /api/v2/journey/externalevents/schemas
        OAuth Scopes: journey
        Permissions (ANY): journey:externalEventsSchema:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-externalevents-schemas
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/externalevents/schemas',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_externalevents_schemas_coretypes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.CoretypeListing:
        """Get the list of core types enabled for a specific namespace.

        GET /api/v2/journey/externalevents/schemas/coretypes
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas-coretypes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas/coretypes',
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_externalevents_schemas_coretype(
        self,
        *,
        core_type_name: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Coretype:
        """Get a core type from which all schemas are built

        GET /api/v2/journey/externalevents/schemas/coretypes/{coreTypeName}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas-coretypes--coreTypeName-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas/coretypes/{coreTypeName}',
            path_params={'coreTypeName': core_type_name},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_externalevents_schemas_limits(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SchemaQuantityLimits:
        """Get quantitative limits on schemas

        GET /api/v2/journey/externalevents/schemas/limits
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas-limits
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas/limits',
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_externalevents_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyExternalEventsSchema:
        """Get a schema

        GET /api/v2/journey/externalevents/schemas/{schemaId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas--schemaId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_journey_externalevents_schema(
        self,
        *,
        schema_id: str,
        body: _schemas.JourneySchemaUpdateRequest | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyExternalEventsSchema:
        """Update a schema

        PUT /api/v2/journey/externalevents/schemas/{schemaId}
        OAuth Scopes: journey
        Permissions (ANY): journey:externalEventsSchema:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-externalevents-schemas--schemaId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/journey/externalevents/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_journey_externalevents_schema(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a schema

        DELETE /api/v2/journey/externalevents/schemas/{schemaId}
        OAuth Scopes: journey
        Permissions (ANY): journey:externalEventsSchema:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-externalevents-schemas--schemaId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/journey/externalevents/schemas/{schemaId}',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_externalevents_schema_versions(
        self,
        *,
        schema_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyExternalEventsSchemaListing:
        """Get all versions of a External Events schema

        GET /api/v2/journey/externalevents/schemas/{schemaId}/versions
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas--schemaId--versions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas/{schemaId}/versions',
            path_params={'schemaId': schema_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_externalevents_schema_version(
        self,
        *,
        schema_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyExternalEventsSchema:
        """Get a specific version of a schema

        GET /api/v2/journey/externalevents/schemas/{schemaId}/versions/{versionId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:externalEventsSchema:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-externalevents-schemas--schemaId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/externalevents/schemas/{schemaId}/versions/{versionId}',
            path_params={'schemaId': schema_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_flows_paths_query(
        self,
        *,
        body: _schemas.FlowPathsQuery | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.FlowPaths:
        """Query for flow paths.

        POST /api/v2/journey/flows/paths/query
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:flowpaths:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-flows-paths-query
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/flows/paths/query',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_outcomes_predictors(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutcomePredictorListing:
        """Deprecated. Retrieve all outcome predictors.

        GET /api/v2/journey/outcomes/predictors
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:outcomepredictor:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-outcomes-predictors
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/outcomes/predictors',
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_outcomes_predictors(
        self,
        *,
        body: _schemas.OutcomePredictorRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutcomePredictor:
        """Deprecated. Create an outcome predictor.

        POST /api/v2/journey/outcomes/predictors
        OAuth Scopes: journey
        Permissions (ANY): journey:outcomepredictor:add
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-outcomes-predictors
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/outcomes/predictors',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_outcomes_predictor(
        self,
        *,
        predictor_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutcomePredictor:
        """Deprecated. Retrieve a single outcome predictor.

        GET /api/v2/journey/outcomes/predictors/{predictorId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:outcomepredictor:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-outcomes-predictors--predictorId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/outcomes/predictors/{predictorId}',
            path_params={'predictorId': predictor_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_journey_outcomes_predictor(
        self,
        *,
        predictor_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Deprecated. Delete an outcome predictor.

        DELETE /api/v2/journey/outcomes/predictors/{predictorId}
        OAuth Scopes: journey
        Permissions (ANY): journey:outcomepredictor:delete
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-outcomes-predictors--predictorId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/journey/outcomes/predictors/{predictorId}',
            path_params={'predictorId': predictor_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_segments(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.SegmentListing:
        """Retrieve all segments.

        GET /api/v2/journey/segments
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:segment:view
        Query params: sortBy, pageSize, pageNumber, isActive, segmentIds, queryFields, queryValue, displayNames
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-segments
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/segments',
            query=query,
            query_collection_formats={'segmentIds': 'multi', 'queryFields': 'multi', 'displayNames': 'multi'},
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_segments(
        self,
        *,
        body: _schemas.JourneySegmentRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneySegment:
        """Create a segment.

        POST /api/v2/journey/segments
        OAuth Scopes: journey
        Permissions (ANY): journey:segment:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-segments
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/segments',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_segment(
        self,
        *,
        segment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneySegment:
        """Retrieve a single segment.

        GET /api/v2/journey/segments/{segmentId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:segment:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-segments--segmentId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/segments/{segmentId}',
            path_params={'segmentId': segment_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_journey_segment(
        self,
        *,
        segment_id: str,
        body: _schemas.PatchSegment | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneySegment:
        """Update a segment.

        PATCH /api/v2/journey/segments/{segmentId}
        OAuth Scopes: journey
        Permissions (ANY): journey:segment:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-segments--segmentId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/journey/segments/{segmentId}',
            path_params={'segmentId': segment_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_journey_segment(
        self,
        *,
        segment_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a segment.

        DELETE /api/v2/journey/segments/{segmentId}
        OAuth Scopes: journey
        Permissions (ANY): journey:segment:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-segments--segmentId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/journey/segments/{segmentId}',
            path_params={'segmentId': segment_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_session(
        self,
        *,
        session_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Session:
        """Retrieve a single session.

        GET /api/v2/journey/sessions/{sessionId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): externalContacts:session:view, journey:session:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-sessions--sessionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/sessions/{sessionId}',
            path_params={'sessionId': session_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_session_events(
        self,
        *,
        session_id: str,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EventListing:
        """Retrieve all events for a given session.

        GET /api/v2/journey/sessions/{sessionId}/events
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:event:view
        Query params: pageSize, after, eventType
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-sessions--sessionId--events
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/sessions/{sessionId}/events',
            path_params={'sessionId': session_id},
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_session_outcomescores(
        self,
        *,
        session_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.OutcomeScoresResult:
        """Deprecated. Retrieve latest outcome score associated with a session for all outcomes.

        GET /api/v2/journey/sessions/{sessionId}/outcomescores
        OAuth Scopes: journey, journey:readonly
        Permissions (ANY): journey:outcomescores:view
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-sessions--sessionId--outcomescores
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/sessions/{sessionId}/outcomescores',
            path_params={'sessionId': session_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_views(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewListing:
        """Get a list of Journey Views

        GET /api/v2/journey/views
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:views:view
        Query params: pageNumber, pageSize, nameOrCreatedBy, expand, id
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_views(
        self,
        *,
        body: _schemas.JourneyView | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyView:
        """Create a new Journey View

        POST /api/v2/journey/views
        OAuth Scopes: journey
        Permissions (ALL): journey:views:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/views',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_views_data_details(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.DataRange:
        """Get details about the data available for journey queries including oldest and newest event dates

        GET /api/v2/journey/views/data/details
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:dataDetails:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-data-details
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/data/details',
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_views_effort_scores(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EffortScoreResponse:
        """Get effort score data

        GET /api/v2/journey/views/effort/scores
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsEffort:view
        Query params: days, band
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-effort-scores
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/effort/scores',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_views_encodings_validate(
        self,
        *,
        body: list[_schemas.Label] | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.EntityListing:
        """Validate whether an encoding exist for a label/value combination.

        POST /api/v2/journey/views/encodings/validate
        OAuth Scopes: journey
        Permissions (ALL): journey:viewsEncodings:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views-encodings-validate
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/views/encodings/validate',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_views_eventdefinitions(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyEventDefinitionListing:
        """Get a list of Event Definitions

        GET /api/v2/journey/views/eventdefinitions
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:eventDefinition:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-eventdefinitions
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/eventdefinitions',
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_views_eventdefinitions_external(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.GetExternalEventsResponse:
        """Get external events for journey views

        GET /api/v2/journey/views/eventdefinitions/external
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:externalEvents:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-eventdefinitions-external
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/eventdefinitions/external',
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_views_eventdefinitions_external_changes(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ExternalEventChangesResponse:
        """Get changes in external event definitions

        GET /api/v2/journey/views/eventdefinitions/external/changes
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:externalEvents:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-eventdefinitions-external-changes
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/eventdefinitions/external/changes',
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_views_eventdefinition(
        self,
        *,
        event_definition_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyEventDefinition:
        """Get an Event Definition

        GET /api/v2/journey/views/eventdefinitions/{eventDefinitionId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:eventDefinition:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-eventdefinitions--eventDefinitionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/eventdefinitions/{eventDefinitionId}',
            path_params={'eventDefinitionId': event_definition_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_journey_views_eventdefinition(
        self,
        *,
        event_definition_id: str,
        body: _schemas.UpdateExternalEventRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.UpdateExternalEventResponse:
        """Update external event for journey views

        PUT /api/v2/journey/views/eventdefinitions/{eventDefinitionId}
        OAuth Scopes: journey
        Permissions (ALL): journey:externalEvents:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-views-eventdefinitions--eventDefinitionId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/journey/views/eventdefinitions/{eventDefinitionId}',
            path_params={'eventDefinitionId': event_definition_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_journey_views_eventdefinition_activate(
        self,
        *,
        event_definition_id: str,
        body: _schemas.ActivateExternalEventRequest | _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.ActivateExternalEventResponse:
        """Activate external event for journey views

        PUT /api/v2/journey/views/eventdefinitions/{eventDefinitionId}/activate
        OAuth Scopes: journey
        Permissions (ALL): journey:externalEvents:activate
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-views-eventdefinitions--eventDefinitionId--activate
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/journey/views/eventdefinitions/{eventDefinitionId}/activate',
            path_params={'eventDefinitionId': event_definition_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_views_jobs(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewJobListing:
        """Get the jobs for an organization.

        GET /api/v2/journey/views/jobs
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsJobs:view
        Query params: pageNumber, pageSize, interval, statuses
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-jobs
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/jobs',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_views_jobs_me(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewJobListing:
        """Get my jobs

        GET /api/v2/journey/views/jobs/me
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsJobs:view
        Query params: pageNumber, pageSize, interval, statuses
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-jobs-me
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/jobs/me',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_views_schedules(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewScheduleListing:
        """Get the journey schedules for an organization.

        GET /api/v2/journey/views/schedules
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsSchedule:view
        Query params: pageNumber, pageSize
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views-schedules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/schedules',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_view(
        self,
        *,
        view_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyView:
        """Get a Journey View by ID

        GET /api/v2/journey/views/{viewId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:views:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}',
            path_params={'viewId': view_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_journey_view(
        self,
        *,
        view_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> None:
        """Delete a Journey View by ID

        DELETE /api/v2/journey/views/{viewId}
        OAuth Scopes: journey
        Permissions (ALL): journey:views:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-views--viewId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/journey/views/{viewId}',
            path_params={'viewId': view_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_view_schedules(
        self,
        *,
        view_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewSchedule:
        """Get the Schedule for a JourneyView

        GET /api/v2/journey/views/{viewId}/schedules
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsSchedule:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--schedules
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/schedules',
            path_params={'viewId': view_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_view_schedules(
        self,
        *,
        view_id: str,
        body: _schemas.JourneyViewSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewSchedule:
        """Add a new Schedule to a JourneyView

        POST /api/v2/journey/views/{viewId}/schedules
        OAuth Scopes: journey
        Permissions (ALL): journey:viewsSchedule:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views--viewId--schedules
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/views/{viewId}/schedules',
            path_params={'viewId': view_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def put_journey_view_schedules(
        self,
        *,
        view_id: str,
        body: _schemas.JourneyViewSchedule | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewSchedule:
        """Update the Schedule for a JourneyView

        PUT /api/v2/journey/views/{viewId}/schedules
        OAuth Scopes: journey
        Permissions (ALL): journey:viewsSchedule:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-views--viewId--schedules
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/journey/views/{viewId}/schedules',
            path_params={'viewId': view_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def delete_journey_view_schedules(
        self,
        *,
        view_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewSchedule | None:
        """Delete the Schedule of a JourneyView

        DELETE /api/v2/journey/views/{viewId}/schedules
        OAuth Scopes: journey
        Permissions (ALL): journey:viewsSchedule:delete
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-journey-views--viewId--schedules
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/journey/views/{viewId}/schedules',
            path_params={'viewId': view_id},
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_view_versions(
        self,
        *,
        view_id: str,
        body: _schemas.JourneyView | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyView:
        """Update a Journey View by ID

        POST /api/v2/journey/views/{viewId}/versions
        OAuth Scopes: journey
        Permissions (ALL): journey:views:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views--viewId--versions
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/views/{viewId}/versions',
            path_params={'viewId': view_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def post_journey_view_version_jobs(
        self,
        *,
        view_id: str,
        journey_version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewJob:
        """Submit a job request for a journey view version.

        POST /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs
        OAuth Scopes: journey
        Permissions (ALL): journey:viewsJobs:add
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-journey-views--viewId--versions--journeyVersionId--jobs
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs',
            path_params={'viewId': view_id, 'journeyVersionId': journey_version_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_view_version_jobs_latest(
        self,
        *,
        view_id: str,
        journey_version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewJob:
        """Get the latest job of a journey view version.

        GET /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/latest
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsJobs:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyVersionId--jobs-latest
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/latest',
            path_params={'viewId': view_id, 'journeyVersionId': journey_version_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_view_version_job(
        self,
        *,
        view_id: str,
        journey_version_id: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewJob:
        """Get the job for a journey view version.

        GET /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsJobs:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyVersionId--jobs--jobId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}',
            path_params={'viewId': view_id, 'journeyVersionId': journey_version_id, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def patch_journey_view_version_job(
        self,
        *,
        view_id: str,
        journey_version_id: str,
        job_id: str,
        body: _schemas.JourneyViewJob | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewJob:
        """Update the job for a journey view version. Only the status can be changed and only to Cancelled

        PATCH /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}
        OAuth Scopes: journey
        Permissions (ALL): journey:viewsJobs:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#patch-api-v2-journey-views--viewId--versions--journeyVersionId--jobs--jobId-
        """
        return await self._http.request(
            method='PATCH',
            path='/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}',
            path_params={'viewId': view_id, 'journeyVersionId': journey_version_id, 'jobId': job_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_view_version_job_results_chart(
        self,
        *,
        view_id: str,
        journey_version_id: str,
        job_id: str,
        chart_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewChartResult:
        """Get the chart result associated with a journey view job.

        GET /api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}/results/charts/{chartId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsResults:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyVersionId--jobs--jobId--results-charts--chartId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{journeyVersionId}/jobs/{jobId}/results/charts/{chartId}',
            path_params={'viewId': view_id, 'journeyVersionId': journey_version_id, 'jobId': job_id, 'chartId': chart_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_view_version_chart(
        self,
        *,
        view_id: str,
        journey_view_version: str,
        chart_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewChart:
        """Get a Chart by ID

        GET /api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/charts/{chartId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:views:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyViewVersion--charts--chartId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/charts/{chartId}',
            path_params={'viewId': view_id, 'journeyViewVersion': journey_view_version, 'chartId': chart_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_view_version_chart_version(
        self,
        *,
        view_id: str,
        journey_view_version: str,
        chart_id: str,
        chart_version: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewChart:
        """Get a Chart by ID and version

        GET /api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/charts/{chartId}/versions/{chartVersion}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:views:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyViewVersion--charts--chartId--versions--chartVersion-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/charts/{chartId}/versions/{chartVersion}',
            path_params={'viewId': view_id, 'journeyViewVersion': journey_view_version, 'chartId': chart_id, 'chartVersion': chart_version},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_view_version_job_results(
        self,
        *,
        view_id: str,
        journey_view_version: str,
        job_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyViewResult:
        """Get the result of a job for a journey view version.

        GET /api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/jobs/{jobId}/results
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:viewsResults:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--journeyViewVersion--jobs--jobId--results
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{journeyViewVersion}/jobs/{jobId}/results',
            path_params={'viewId': view_id, 'journeyViewVersion': journey_view_version, 'jobId': job_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_journey_view_version(
        self,
        *,
        view_id: str,
        version_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyView:
        """Get a Journey View by ID and version

        GET /api/v2/journey/views/{viewId}/versions/{versionId}
        OAuth Scopes: journey, journey:readonly
        Permissions (ALL): journey:views:view
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-journey-views--viewId--versions--versionId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/journey/views/{viewId}/versions/{versionId}',
            path_params={'viewId': view_id, 'versionId': version_id},
            headers=headers,
            timeout=timeout,
        )

    async def put_journey_view_version(
        self,
        *,
        view_id: str,
        version_id: str,
        body: _schemas.JourneyView | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.JourneyView:
        """Update a Journey View by ID and version

        PUT /api/v2/journey/views/{viewId}/versions/{versionId}
        OAuth Scopes: journey
        Permissions (ALL): journey:views:edit
        Docs: https://developer.genesys.cloud/devapps/api-explorer#put-api-v2-journey-views--viewId--versions--versionId-
        """
        return await self._http.request(
            method='PUT',
            path='/api/v2/journey/views/{viewId}/versions/{versionId}',
            path_params={'viewId': view_id, 'versionId': version_id},
            body=body,
            headers=headers,
            timeout=timeout,
        )

__all__ = ['JourneyApi', 'AsyncJourneyApi']
